// The table of rules against its JSON Schema. Ajv comes with commitlint.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import Ajv from "ajv";

const read = (name) => JSON.parse(readFileSync(new URL(`../plugin/scripts/${name}`, import.meta.url), "utf8"));
const valid = new Ajv({ strict: false }).compile(read("rules.schema.json"));

test("the table of rules follows its schema", () => {
  assert.ok(valid(read("rules.json")), JSON.stringify(valid.errors, null, 2));
});

test("the schema refuses a rule that would do nothing", () => {
  const wrong = [
    { connector: "Gmail", refuse: "sends" },
    { connector: "Gmail", refused: "sending" },
    { connector: "Gmail", block: true },
    { connector: "Gmail", refused: "sends", never: { to: "sends" } },
    { connector: "Gmail", values: { labelIds: { reason: "deletes" } } },
    { refused: "sends" },
  ];
  for (const rule of wrong) {
    const rules = read("rules.json");
    rules.tools.a_tool = rule;
    assert.equal(valid(rules), false, JSON.stringify(rule));
  }
});
