import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "StockAI — AI-powered Stock Market Predictions",
  description:
    "Real-time market data, ML-driven predictions, and financial analytics powered by AI.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen antialiased">{children}</body>
    </html>
  );
}
