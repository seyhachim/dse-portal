import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "DSE Portal",
  description: "Academic-core educational portal for DSE programs.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
