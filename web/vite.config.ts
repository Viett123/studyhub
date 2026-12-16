import { defineConfig } from 'vite'; import react from '@vitejs/plugin-react';
import { readFileSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';

// One id per build. On GitHub Actions it is the commit; locally it is the build time.
const BUILD = (process.env.GITHUB_SHA || '').slice(0, 8) || Date.now().toString(36);
const logPath = resolve(__dirname, '../content/changelog.json');
const LOG: { n: number; v?: string }[] = existsSync(logPath) ? JSON.parse(readFileSync(logPath, 'utf8')) : [];
const LATEST = LOG.reduce((m, e) => Math.max(m, e.n), 0);
const VERSION = LOG.find(e => e.n === LATEST)?.v || '1.0.0';

// Writes dist/version.json: the running site polls it to learn that a newer build is online.
const versionFile = () => ({
  name: 'version-file',
  generateBundle(this: any) {
    this.emitFile({ type: 'asset', fileName: 'version.json', source: JSON.stringify({ build: BUILD, version: VERSION, latest: LATEST, entries: LOG }) });
  }
});

export default defineConfig({
  plugins: [react(), versionFile()], base: './',
  define: { __BUILD__: JSON.stringify(BUILD), __LATEST__: JSON.stringify(LATEST), __VERSION__: JSON.stringify(VERSION), __CHANGELOG__: JSON.stringify(LOG) },
  server: { proxy: { '/api': 'http://127.0.0.1:4317', '/content': 'http://127.0.0.1:4317', '/legacy': 'http://127.0.0.1:4317' } },
  build: { outDir: 'dist', chunkSizeWarningLimit: 2000 }
});
