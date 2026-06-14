import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });

export const metadata: Metadata = {
  title: "AutoForge AI — Autonomous AI Software Factory",
  description:
    "Submit your software idea and let our AI agents analyze, architect, plan, and propose a complete solution — powered by local LLMs.",
  keywords: ["AI", "software factory", "CrewAI", "autonomous agents", "software development"],
  openGraph: {
    title: "AutoForge AI",
    description: "Your autonomous AI software company",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={inter.variable}>
      <body className="antialiased">{children}</body>
    </html>
  );
}
