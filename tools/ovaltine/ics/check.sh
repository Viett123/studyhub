#!/bin/sh
# Builds the Intro CS deck and checks every answer. Needs `npm install` in web/ once.
cd "$(dirname "$0")/../../.." && python3 tools/ovaltine/ics/build.py && cd web && NODE_PATH=node_modules npx esbuild ../tools/ovaltine/ics/check.ts --bundle --platform=node --log-level=error --outfile=/tmp/ics-check.cjs && node /tmp/ics-check.cjs ../content/ovaltine/ics.json
