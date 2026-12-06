// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// The canonical domain is an owner decision (see docs/website/00_REPOSITORY_AUDIT.md).
// Sitemap generation activates only when a real SITE_URL is supplied at build time.
const site = process.env.SITE_URL;

export default defineConfig({
  output: 'static',
  devToolbar: { enabled: false },
  ...(site ? { site } : {}),
  integrations: site ? [sitemap()] : [],
  build: {
    inlineStylesheets: 'auto',
  },
  vite: {
    build: {
      // Three.js is the one intentionally heavy, lazy-loaded chunk.
      chunkSizeWarningLimit: 700,
    },
  },
});
