import { defineConfig } from 'astro/config';
import tailwind from '@tailwindcss/vite';

// https://astro.build/config
export default defineConfig({
  site: 'https://arielmell0.github.io',
  base: '/ariel-landing',
  prefetch: {
    defaultStrategy: 'hover',
  },
  vite: {
    plugins: [tailwind()],
    server: {
      allowedHosts: true,
    },
    preview: {
      allowedHosts: true,
    },
  },
});
