/**
 * TypeScript type definitions for the trading bot frontend
 */

export interface Order {
  symbol: string;
  order_id: number;
  client_order_id: string;
  side: 'BUY' | 'SELL';
  order_type: 'MARKET' | 'LIMIT';
  quantity: number;
  price: number | null;
  executed_qty: number;
  avg_price: number | null;
  status: OrderStatus;
  timestamp: number;
}

export type OrderStatus =
  | 'NEW'
  | 'PARTIALLY_FILLED'
  | 'FILLED'
  | 'CANCELED'
  | 'REJECTED'
  | 'EXPIRED';

export interface Position {
  symbol: string;
  position_amt: number;
  entry_price: number;
  mark_price: number;
  liquidation_price: number | null;
  leverage: number;
  max_notional: number;
  unrealized_profit: number;
  unrealized_profit_pct: number;
}

export interface Account {
  total_wallet_balance: number;
  total_unrealized_profit: number;
  total_margin_balance: number;
  available_balance: number;
  positions: Position[];
}

export interface CreateOrderRequest {
  symbol: string;
  side: 'BUY' | 'SELL';
  order_type: 'MARKET' | 'LIMIT';
  quantity: number;
  price?: number;
}

export interface ApiResponse<T> {
  data: T;
  status: string;
  message?: string;
}

export interface ApiError {
  error: string;
  message: string;
  status: string;
}
