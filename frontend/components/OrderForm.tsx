/**
 * Order creation form component
 */

'use client';

import React, { useState } from 'react';
import { useCreateOrder } from '@/hooks/useTrading';
import { CreateOrderRequest } from '@/types/trading';

export default function OrderForm() {
  const [formData, setFormData] = useState<CreateOrderRequest>({
    symbol: 'BTCUSDT',
    side: 'BUY',
    order_type: 'LIMIT',
    quantity: 0.001,
    price: 45000,
  });

  const { mutate: createOrder, isPending, error } = useCreateOrder();

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]:
        name === 'quantity' || name === 'price'
          ? parseFloat(value) || ''
          : value,
    }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    createOrder(formData);
  };

  return (
    <div className="card">
      <h2 className="text-2xl font-bold mb-6">Create Order</h2>

      {error && (
        <div className="alert alert-danger mb-4">
          Error creating order. Please check your input.
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        {/* Symbol */}
        <div>
          <label className="block text-sm font-medium mb-2">Symbol</label>
          <input
            type="text"
            name="symbol"
            value={formData.symbol}
            onChange={handleChange}
            placeholder="e.g., BTCUSDT"
            className="w-full px-3 py-2 border border-gray-300 rounded-lg"
            disabled={isPending}
          />
        </div>

        {/* Side */}
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium mb-2">Side</label>
            <select
              name="side"
              value={formData.side}
              onChange={handleChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg"
              disabled={isPending}
            >
              <option value="BUY">BUY</option>
              <option value="SELL">SELL</option>
            </select>
          </div>

          {/* Order Type */}
          <div>
            <label className="block text-sm font-medium mb-2">
              Order Type
            </label>
            <select
              name="order_type"
              value={formData.order_type}
              onChange={handleChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg"
              disabled={isPending}
            >
              <option value="MARKET">MARKET</option>
              <option value="LIMIT">LIMIT</option>
            </select>
          </div>
        </div>

        {/* Quantity */}
        <div>
          <label className="block text-sm font-medium mb-2">Quantity</label>
          <input
            type="number"
            name="quantity"
            value={formData.quantity}
            onChange={handleChange}
            step="0.0001"
            min="0"
            className="w-full px-3 py-2 border border-gray-300 rounded-lg"
            disabled={isPending}
          />
        </div>

        {/* Price (for LIMIT orders) */}
        {formData.order_type === 'LIMIT' && (
          <div>
            <label className="block text-sm font-medium mb-2">Price</label>
            <input
              type="number"
              name="price"
              value={formData.price || ''}
              onChange={handleChange}
              step="0.01"
              min="0"
              className="w-full px-3 py-2 border border-gray-300 rounded-lg"
              disabled={isPending}
            />
          </div>
        )}

        {/* Submit Button */}
        <button
          type="submit"
          disabled={isPending}
          className={`w-full py-2 px-4 rounded-lg font-medium transition ${
            formData.side === 'BUY'
              ? 'bg-green-500 hover:bg-green-600 text-white'
              : 'bg-red-500 hover:bg-red-600 text-white'
          } disabled:opacity-50 disabled:cursor-not-allowed`}
        >
          {isPending ? 'Creating Order...' : `${formData.side} ${formData.symbol}`}
        </button>
      </form>
    </div>
  );
}
