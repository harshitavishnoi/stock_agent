import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        // StockAI brand palette
        brand: {
          50: "#eef9ff",
          100: "#d9f1ff",
          200: "#bbe5ff",
          300: "#8cd5ff",
          400: "#55bbff",
          500: "#2e9cff",
          600: "#1a7ff0",
          700: "#1668d4",
          800: "#1656ab",
          900: "#184a87",
        },
        bull: {
          DEFAULT: "#16a34a",
          soft: "#dcfce7",
        },
        bear: {
          DEFAULT: "#dc2626",
          soft: "#fee2e2",
        },
      },
      fontFamily: {
        sans: ["var(--font-sans)", "system-ui", "sans-serif"],
        mono: ["var(--font-mono)", "ui-monospace", "monospace"],
      },
    },
  },
  plugins: [],
};

export default config;
