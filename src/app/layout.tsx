import './globals.css';
import type { Metadata } from 'next';
import { Inter } from 'next/font/google';

function Providers({ children }: { children: React.ReactNode }) {
  return <>{children}</>;
}

const inter = Inter({ subsets: ['latin'] });

export const metadata: Metadata = {
  title: 'RAG Multimodal System',
  description: 'Parallel RAG with multiple LLM models and multimodal document support',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
