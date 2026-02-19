/**
 * Layout component
 */

'use client';

import React from 'react';
import Link from 'next/link';
import { useHealthCheck, useHealthCheckBinance } from '@/hooks/useTrading';

interface LayoutProps {
  children: React.ReactNode;
}

export default function Layout({ children }: LayoutProps) {
  const { data: health } = useHealthCheck();
  const { data: binanceHealth } = useHealthCheckBinance();

  return (
    <html lang="en">
      <head>
        <meta charSet="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>Trading Bot - Binance Futures</title>
      </head>
      <body>
        <div className="flex h-screen">
          {/* Sidebar */}
          <aside className="w-64 bg-gray-900 text-white shadow-lg">
            <div className="p-6">
              <h1 className="text-2xl font-bold">Trading Bot</h1>
              <p className="text-sm text-gray-400 mt-2">Binance Futures</p>
            </div>

            <nav className="mt-6">
              <Link
                href="/"
                className="block px-6 py-3 hover:bg-gray-800 transition"
              >
                Dashboard
              </Link>
              <Link
                href="/orders"
                className="block px-6 py-3 hover:bg-gray-800 transition"
              >
                Orders
              </Link>
              <Link
                href="/positions"
                className="block px-6 py-3 hover:bg-gray-800 transition"
              >
                Positions
              </Link>
              <Link
                href="/account"
                className="block px-6 py-3 hover:bg-gray-800 transition"
              >
                Account
              </Link>
            </nav>

            {/* Status Indicators */}
            <div className="absolute bottom-6 left-6 right-6 space-y-2">
              <div className="text-xs">
                <div className="flex items-center">
                  <div
                    className={`w-2 h-2 rounded-full mr-2 ${
                      health?.status === 'healthy' ? 'bg-green-500' : 'bg-red-500'
                    }`}
                  />
                  <span>API: {health?.status || 'checking'}</span>
                </div>
              </div>
              <div className="text-xs">
                <div className="flex items-center">
                  <div
                    className={`w-2 h-2 rounded-full mr-2 ${
                      binanceHealth?.status === 'healthy'
                        ? 'bg-green-500'
                        : 'bg-red-500'
                    }`}
                  />
                  <span>Binance: {binanceHealth?.binance || 'checking'}</span>
                </div>
              </div>
            </div>
          </aside>

          {/* Main Content */}
          <main className="flex-1 overflow-auto bg-gray-50">
            <div className="container mx-auto p-6">{children}</div>
          </main>
        </div>
      </body>
    </html>
  );
}
