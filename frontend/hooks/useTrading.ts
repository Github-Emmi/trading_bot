/**
 * Custom React hooks for trading operations
 */

import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { tradingApi } from '@/services/api';
import { Order, Account, Position, CreateOrderRequest } from '@/types/trading';

// Account queries
export function useAccount() {
  return useQuery({
    queryKey: ['account'],
    queryFn: () => tradingApi.getAccount(),
    refetchInterval: 5000, // Refetch every 5 seconds
  });
}

export function usePositions(symbol?: string) {
  return useQuery({
    queryKey: ['positions', symbol],
    queryFn: () => tradingApi.getPositions(symbol),
    refetchInterval: 5000,
  });
}

// Order queries
export function useOpenOrders(symbol?: string) {
  return useQuery({
    queryKey: ['openOrders', symbol],
    queryFn: () => tradingApi.getOpenOrders(symbol),
    refetchInterval: 3000, // Refetch every 3 seconds
  });
}

export function useOrderHistory(symbol: string, limit: number = 100) {
  return useQuery({
    queryKey: ['orderHistory', symbol, limit],
    queryFn: () => tradingApi.getOrderHistory(symbol, limit),
  });
}

export function useOrder(symbol: string, orderId: number) {
  return useQuery({
    queryKey: ['order', symbol, orderId],
    queryFn: () => tradingApi.getOrder(symbol, orderId),
  });
}

// Order mutations
export function useCreateOrder() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (request: CreateOrderRequest) => tradingApi.createOrder(request),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['openOrders'] });
      queryClient.invalidateQueries({ queryKey: ['account'] });
    },
  });
}

export function useCancelOrder() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ symbol, orderId }: { symbol: string; orderId: number }) =>
      tradingApi.cancelOrder(symbol, orderId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['openOrders'] });
      queryClient.invalidateQueries({ queryKey: ['account'] });
    },
  });
}

// Health checks
export function useHealthCheck() {
  return useQuery({
    queryKey: ['health'],
    queryFn: () => tradingApi.healthCheck(),
    refetchInterval: 30000, // Refetch every 30 seconds
  });
}

export function useHealthCheckBinance() {
  return useQuery({
    queryKey: ['healthBinance'],
    queryFn: () => tradingApi.healthCheckBinance(),
    refetchInterval: 30000,
  });
}
