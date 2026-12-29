#!/bin/sh
cd "$(dirname "$0")/../../.." && NODE_PATH=web/node_modules web/node_modules/.bin/esbuild tools/ovaltine/calc/check.ts --bundle --platform=node --log-level=error --outfile=/tmp/calc-check.cjs && node /tmp/calc-check.cjs
