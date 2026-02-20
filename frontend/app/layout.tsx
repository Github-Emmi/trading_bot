/**
 * Frontend root layout
 */

import '../styles/globals.css';
import Layout from '@/components/Layout';
import { ReactQueryProvider } from '@/providers/ReactQueryProvider';

export const metadata = {
  title: 'Trading Bot - Binance Futures',
  description: 'Production-ready trading bot for Binance Futures',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <ReactQueryProvider>
      <Layout>{children}</Layout>
    </ReactQueryProvider>
  );
}
