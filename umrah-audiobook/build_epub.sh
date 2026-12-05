#!/usr/bin/env bash
# Build an EPUB of all the track scripts, for reading or for a phone's own
# text-to-speech. Needs pandoc.
#
#   ./build_epub.sh [OUT_FILE]
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="${1:-$here/labbayk-an-umrah-companion.epub}"
scripts="${SCRIPT_DIR:-$here/script}"
title="${EPUB_TITLE:-Labbayk: An Umrah Companion}"

pandoc \
  --metadata title="$title" \
  --metadata subtitle="The places, the rites and their meaning, from the miqat to Medina" \
  --metadata lang=en-GB \
  --toc --toc-depth=1 \
  --split-level=1 \
  -o "$out" \
  "$scripts"/[0-9][0-9]-*.md

echo "Wrote $out"
