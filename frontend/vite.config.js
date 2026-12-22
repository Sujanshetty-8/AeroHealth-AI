
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    host: true,
    proxy: {
      '/chat': 'http://localhost:8000',
      '/transcribe': 'http://localhost:8000',
      '/tts': 'http://localhost:8000',
      '/request-callback': 'http://localhost:8000',
    },
  },
});
