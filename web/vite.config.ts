import { defineConfig } from 'vite'; import react from '@vitejs/plugin-react';
export default defineConfig({ plugins:[react()], base:'./', server:{ proxy:{ '/api':'http://127.0.0.1:4317', '/content':'http://127.0.0.1:4317', '/legacy':'http://127.0.0.1:4317' } }, build:{ outDir:'dist', chunkSizeWarningLimit:2000 } });
