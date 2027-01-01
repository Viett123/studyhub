#!/bin/sh
# Builds the Law deck and checks every answer. Needs `npm install` in web/ once.
cd "$(dirname "$0")/../../.." && python3 tools/ovaltine/law/build.py && cd web && NODE_PATH=node_modules npx esbuild ../tools/ovaltine/law/check.ts --bundle --platform=node --log-level=error --outfile=/tmp/law-check.cjs && node /tmp/law-check.cjs ../content/ovaltine/law.json
