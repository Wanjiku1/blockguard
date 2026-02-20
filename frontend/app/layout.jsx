import "./globals.css";

export const metadata = {
  title: "BlockGuard — Smart Contract Security",
  description: "Secure smart contracts before deployment",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
