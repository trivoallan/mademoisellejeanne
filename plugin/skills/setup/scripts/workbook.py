"""Write a spreadsheet whose every cell is text: a file, or requests for Google Sheets.

Google Sheets reads a typed value as a number, a date or a formula. A file with
text cells is imported as it is, and its columns keep later entries as text.
"""

import json
import re
import zipfile
from xml.sax.saxutils import escape, quoteattr

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
RELS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE = "http://schemas.openxmlformats.org/package/2006"
HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
# What XML cannot carry.
UNREADABLE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]")
# Number format 49 is text. The third style is the header's.
STYLES = (f'<styleSheet xmlns="{MAIN}"><fonts count="2"><font/><font><b/></font></fonts>'
          '<fills count="1"><fill/></fills><borders count="1"><border/></borders>'
          '<cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3"><xf/>'
          '<xf numFmtId="49" applyNumberFormat="1"/><xf numFmtId="49" fontId="1" applyNumberFormat="1" applyFont="1"/>'
          '</cellXfs></styleSheet>')


def _sheet(rows):
    """The XML of one tab, and the targets of its links."""
    body, links = [], []
    for r, row in enumerate(rows, 1):
        line = []
        for c, cell in enumerate(row):
            text, url = cell if isinstance(cell, tuple) else (cell, None)
            place = f"{chr(ord('A') + c)}{r}"
            line.append(f'<c r="{place}" s="{2 if r == 1 else 1}" t="inlineStr"><is>'
                        f'<t xml:space="preserve">{escape(UNREADABLE.sub("", str(text)))}</t></is></c>')
            if url:
                links.append((place, url))
        body.append(f'<row r="{r}">{"".join(line)}</row>')
    anchors = "".join(f'<hyperlink ref="{place}" r:id="rId{i}"/>' for i, (place, _) in enumerate(links, 1))
    xml = (f'<worksheet xmlns="{MAIN}" xmlns:r="{RELS}"><sheetViews><sheetView workbookViewId="0">'
           '<pane ySplit="1" topLeftCell="A2" state="frozen"/></sheetView></sheetViews>'
           f'<cols><col min="1" max="{max(map(len, rows))}" width="32" style="1" customWidth="1"/></cols>'
           f'<sheetData>{"".join(body)}</sheetData>{f"<hyperlinks>{anchors}</hyperlinks>" if anchors else ""}</worksheet>')
    return xml, [url for _, url in links]


def requests(tabs):
    """What fills an empty spreadsheet. Its only tab has the identifier 0, and becomes the first one."""
    found = []
    for i, (title, rows) in enumerate(tabs.items()):
        grid = {"frozenRowCount": 1}
        found.append({"addSheet": {"properties": {"sheetId": i, "title": title, "index": i, "gridProperties": {
            "rowCount": 1000, "columnCount": 26, **grid}}}} if i else {"updateSheetProperties": {
                "properties": {"sheetId": 0, "title": title, "gridProperties": grid},
                "fields": "title,gridProperties.frozenRowCount"}})
        found.append({"repeatCell": {"range": {"sheetId": i}, "fields": "userEnteredFormat.numberFormat",
                                     "cell": {"userEnteredFormat": {"numberFormat": {"type": "TEXT"}}}}})
        lines = []
        for r, row in enumerate(rows):
            line = []
            for cell in row:
                text, url = cell if isinstance(cell, tuple) else (cell, None)
                look = {**({"bold": True} if r == 0 else {}), **({"link": {"uri": url}} if url else {})}
                line.append({"userEnteredValue": {"stringValue": UNREADABLE.sub("", str(text))},
                             **({"userEnteredFormat": {"textFormat": look}} if look else {})})
            lines.append({"values": line})
        found.append({"updateCells": {"start": {"sheetId": i, "rowIndex": 0, "columnIndex": 0}, "rows": lines,
                                      "fields": "userEnteredValue,userEnteredFormat.textFormat"}})
    return {"requests": found}


def _relations(targets):
    lines = "".join(f'<Relationship Id="rId{i}" Type="{RELS}/{kind}" Target={quoteattr(target)}{extra}/>'
                    for i, (kind, target, extra) in enumerate(targets, 1))
    return f'<Relationships xmlns="{PACKAGE}/relationships">{lines}</Relationships>'


def write(path, tabs):
    """`tabs` maps each title to its rows. A cell is a text, or a text and a link."""
    if str(path).endswith(".json"):
        with open(path, "w", encoding="utf-8") as file:
            json.dump(requests(tabs), file, ensure_ascii=False)
        return
    parts = {"xl/styles.xml": STYLES, "_rels/.rels": _relations([("officeDocument", "xl/workbook.xml", "")])}
    kinds = [("/xl/workbook.xml", "sheet.main"), ("/xl/styles.xml", "styles")]
    for i, rows in enumerate(tabs.values(), 1):
        parts[f"xl/worksheets/sheet{i}.xml"], links = _sheet(rows)
        kinds.append((f"/xl/worksheets/sheet{i}.xml", "worksheet"))
        if links:
            parts[f"xl/worksheets/_rels/sheet{i}.xml.rels"] = _relations(
                [("hyperlink", url, ' TargetMode="External"') for url in links])
    titles = "".join(f'<sheet name={quoteattr(title)} sheetId="{i}" r:id="rId{i}"/>' for i, title in enumerate(tabs, 1))
    parts["xl/workbook.xml"] = f'<workbook xmlns="{MAIN}" xmlns:r="{RELS}"><sheets>{titles}</sheets></workbook>'
    parts["xl/_rels/workbook.xml.rels"] = _relations(
        [("worksheet", f"worksheets/sheet{i}.xml", "") for i in range(1, len(tabs) + 1)] + [("styles", "styles.xml", "")])
    parts["[Content_Types].xml"] = (
        f'<Types xmlns="{PACKAGE}/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        + "".join(f'<Override PartName="{name}" ContentType="application/vnd.openxmlformats-officedocument.'
                  f'spreadsheetml.{kind}+xml"/>' for name, kind in kinds) + "</Types>")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as file:
        for name, xml in parts.items():
            file.writestr(name, HEAD + xml)
