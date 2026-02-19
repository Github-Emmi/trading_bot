/**
 * Open orders list component
 */

'use client';

import React from 'react';
import { useOpenOrders, useCancelOrder } from '@/hooks/useTrading';
import { Order } from '@/types/trading';
import { formatDistanceToNow } from 'date-fns';

export default function OpenOrdersList() {
  const { data: orders = [], isLoading } = useOpenOrders();
  const { mutate: cancelOrder, isPending } = useCancelOrder();

  if (isLoading) {
    return <div className="spinner" />;
  }

  return (
    <div className="card">
      <h2 className="text-2xl font-bold mb-6">Open Orders</h2>

      {orders.length === 0 ? (
        <p className="text-center text-gray-500 py-8">No open orders</p>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b">
                <th className="text-left py-3 px-4 font-semibold">Symbol</th>
                <th className="text-left py-3 px-4 font-semibold">Side</th>
                <th className="text-left py-3 px-4 font-semibold">Type</th>
                <th className="text-right py-3 px-4 font-semibold">Quantity</th>
                <th className="text-right py-3 px-4 font-semibold">Price</th>
                <th className="text-left py-3 px-4 font-semibold">Status</th>
                <th className="text-center py-3 px-4 font-semibold">Action</th>
              </tr>
            </thead>
            <tbody>
              {orders.map((order: Order) => (
                <tr
                  key={order.order_id}
                  className="border-b hover:bg-gray-50 transition"
                >
                  <td className="py-3 px-4 font-medium">{order.symbol}</td>
                  <td className="py-3 px-4">
                    <span
                      className={`px-3 py-1 rounded text-sm font-medium ${
                        order.side === 'BUY'
                          ? 'bg-green-100 text-green-800'
                          : 'bg-red-100 text-red-800'
                      }`}
                    >
                      {order.side}
                    </span>
                  </td>
                  <td className="py-3 px-4">{order.order_type}</td>
                  <td className="py-3 px-4 text-right">{order.quantity}</td>
                  <td className="py-3 px-4 text-right">
                    {order.price ? `$${order.price.toFixed(2)}` : 'Market'}
                  </td>
                  <td className="py-3 px-4">
                    <span className="px-2 py-1 rounded text-xs bg-blue-100 text-blue-800">
                      {order.status}
                    </span>
                  </td>
                  <td className="py-3 px-4 text-center">
                    <button
                      onClick={() =>
                        cancelOrder({
                          symbol: order.symbol,
                          orderId: order.order_id,
                        })
                      }
                      disabled={isPending}
                      className="text-red-600 hover:text-red-800 font-medium text-sm disabled:opacity-50"
                    >
                      Cancel
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
