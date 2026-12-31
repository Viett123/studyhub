#!/bin/sh
# Answers must never be refused for the way they are typed. Run after every change to content or to web/src/answer, lib/typed.ts, components/WordBox.tsx.
# Needs web/node_modules (npm install in web). Optional: the content folder as first argument.
cd "$(dirname "$0")/.." || exit 1; T=$(mktemp -d); E="web/node_modules/.bin/esbuild"
$E tools/test_typed.ts --bundle --platform=node --log-level=error --outfile="$T/a.cjs" && node "$T/a.cjs" || exit 1
$E tools/test_answers.ts --bundle --platform=node --log-level=error --outfile="$T/b.cjs" && node "$T/b.cjs" "${1:-content}"
