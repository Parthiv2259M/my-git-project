import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "FogRail Guard | Winter Rail Connection Protector",
  description: "Stochastic winter fog delay risk engine and recovery planner for rail transfers.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
