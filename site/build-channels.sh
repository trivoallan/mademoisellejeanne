#!/bin/sh
# Builds the site into site/_site: the released pages at the root, those of main
# under next/ (local ADR-0013). Each channel builds from its own checkout.
# Usage: build-channels.sh [<tag of the latest release>]
set -eu
cd "$(git rev-parse --show-toplevel)"
base=/mademoisellejeanne/
out="$PWD/site/_site"
work="$(mktemp -d)"
trap 'git worktree remove --force "$work/release" 2>/dev/null || true; rm -rf "$work"' EXIT
rm -rf "$out"

# build <checkout> <base path> <ref the links to GitHub name> <released site, or nothing>
build() {
  (cd "$1/site" && npm ci --ignore-scripts && SITE_BASE="$2" SITE_REF="$3" SITE_RELEASED="$4" npm run build)
}

tag="${1:-}"
# A release older than the site has no pages to show: main takes the root.
if [ -n "$tag" ] && git cat-file -e "$tag:site/package.json" 2>/dev/null; then
  git worktree add --detach "$work/release" "$tag"
  # v0.13.0 was tagged while this page still named 0.12.0. Later releases name no
  # version there: remove this line once one is out.
  sed -i.bak "s/^Version 0\.12\.0\./Version ${tag#v}./" "$work/release/docs/reference/donnees.md"
  build "$work/release" "$base" "$tag" ""
  cp -R "$work/release/site/dist" "$out"
  build . "${base}next/" main "$base"
  cp -R site/dist "$out/next"
else
  build . "$base" main ""
  cp -R site/dist "$out"
fi
