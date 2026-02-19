/**
 * Frontend home page
 */

'use client';

import AccountSummary from '@/components/AccountSummary';
import OrderForm from '@/components/OrderForm';
import OpenOrdersList from '@/components/OpenOrdersList';

export default function Home() {
  return (
    <div className="space-y-6">
      <h1 className="text-4xl font-bold">Trading Dashboard</h1>

      {/* Account Summary */}
      <AccountSummary />

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Order Form */}
        <div className="lg:col-span-1">
          <OrderForm />
        </div>

        {/* Open Orders */}
        <div className="lg:col-span-2">
          <OpenOrdersList />
        </div>
      </div>
    </div>
  );
}
