/**
 * Account summary component
 */

'use client';

import React from 'react';
import { useAccount } from '@/hooks/useTrading';

export default function AccountSummary() {
  const { data: account, isLoading } = useAccount();

  if (isLoading) {
    return <div className="spinner" />;
  }

  if (!account) {
    return <p className="text-gray-500">Unable to load account data</p>;
  }

  const stats = [
    {
      label: 'Wallet Balance',
      value: `$${account.total_wallet_balance.toFixed(2)}`,
      color: 'text-blue-600',
    },
    {
      label: 'Unrealized P&L',
      value: `$${account.total_unrealized_profit.toFixed(2)}`,
      color:
        account.total_unrealized_profit >= 0
          ? 'text-green-600'
          : 'text-red-600',
    },
    {
      label: 'Margin Balance',
      value: `$${account.total_margin_balance.toFixed(2)}`,
      color: 'text-purple-600',
    },
    {
      label: 'Available Balance',
      value: `$${account.available_balance.toFixed(2)}`,
      color: 'text-indigo-600',
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
      {stats.map((stat) => (
        <div key={stat.label} className="card">
          <p className="text-sm text-gray-600 mb-2">{stat.label}</p>
          <p className={`text-2xl font-bold ${stat.color}`}>{stat.value}</p>
        </div>
      ))}
    </div>
  );
}
