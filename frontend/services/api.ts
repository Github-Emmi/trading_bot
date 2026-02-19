/**
 * API service for trading bot backend
 */

import axios, { AxiosInstance, AxiosError } from 'axios';
import {
  Order,
  Account,
  Position,
  CreateOrderRequest,
  ApiResponse,
  ApiError,
} from '@/types/trading';

class TradingBotAPI {
  private client: AxiosInstance;
  private baseURL: string;

  constructor() {
    this.baseURL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    this.client = axios.create({
      baseURL: this.baseURL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  }

  // Health Check
  async healthCheck(): Promise<{ status: string }> {
    const response = await this.client.get('/health');
    return response.data;
  }

  async healthCheckBinance(): Promise<{
    status: string;
    binance: string;
    environment: string;
  }> {
    const response = await this.client.get('/health/binance');
    return response.data;
  }

  // Order Management
  async createOrder(request: CreateOrderRequest): Promise<Order> {
    const response = await this.client.post<Order>('/api/orders/create', request);
    return response.data;
  }

  async cancelOrder(
    symbol: string,
    orderId: number
  ): Promise<Order> {
    const response = await this.client.delete<Order>('/api/orders/cancel', {
      data: { symbol, order_id: orderId },
    });
    return response.data;
  }

  async getOrder(symbol: string, orderId: number): Promise<Order> {
    const response = await this.client.get<Order>(
      `/api/orders/${symbol}/${orderId}`
    );
    return response.data;
  }

  async getOpenOrders(symbol?: string): Promise<Order[]> {
    const params = symbol ? { symbol } : {};
    const response = await this.client.get<Order[]>('/api/orders/open', {
      params,
    });
    return response.data;
  }

  async getOrderHistory(
    symbol: string,
    limit: number = 100,
    offset: number = 0
  ): Promise<{ symbol: string; orders: Order[]; total_count: number }> {
    const response = await this.client.get(
      `/api/orders/history/${symbol}`,
      {
        params: { limit, offset },
      }
    );
    return response.data;
  }

  // Account Management
  async getAccount(): Promise<Account> {
    const response = await this.client.get<Account>('/api/account');
    return response.data;
  }

  async getPositions(symbol?: string): Promise<Position[]> {
    const params = symbol ? { symbol } : {};
    const response = await this.client.get<Position[]>('/api/account/positions', {
      params,
    });
    return response.data;
  }

  // Error handling
  handleError(error: AxiosError<ApiError>): ApiError {
    if (error.response?.data) {
      return error.response.data;
    }
    return {
      error: 'Network Error',
      message: error.message,
      status: 'failed',
    };
  }
}

export const tradingApi = new TradingBotAPI();
