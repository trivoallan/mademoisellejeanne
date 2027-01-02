#!/bin/sh
# Builds the site into site/_site: the released pages at the root, those of main
# under next/ (local ADR-0013). Each channel builds from its own checkout.
# Usage: build-channels.sh [<tag of the latest release>]
set -eu
cd "$(git rev-parse --show-toplevel)"
base=/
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
  # Up to v0.17.0, a release names the site's old address. Remove after the next one.
  sed -i.bak 's#https://trivoallan\.github\.io#https://mademoiselle.incongru.org#' "$work/release/site/astro.config.mjs"
  build "$work/release" "$base" "$tag" ""
  cp -R "$work/release/site/dist" "$out"
  build . "${base}next/" main "$base"
  cp -R site/dist "$out/next"
else
  build . "$base" main ""
  cp -R site/dist "$out"
fi
