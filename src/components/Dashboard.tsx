import React, { useState, useEffect } from 'react';
import { Activity } from 'lucide-react';
import StockSearch from './StockSearch';
import MetricsPanel from './MetricsPanel';
import StockChart from './StockChart';
import type { StockQuote } from '../types/finance';
import { getStockQuote } from '../services/financeApi';

const Dashboard: React.FC = () => {
  const [selectedSymbol, setSelectedSymbol] = useState<string>('AAPL');
  const [stockData, setStockData] = useState<StockQuote | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadStockData = async () => {
      setIsLoading(true);
      setError(null);
      try {
        const data = await getStockQuote(selectedSymbol);
        setStockData(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load stock data');
        setStockData(null);
      } finally {
        setIsLoading(false);
      }
    };

    if (selectedSymbol) {
      loadStockData();
    }
  }, [selectedSymbol]);

  const handleSelectStock = (symbol: string) => {
    setSelectedSymbol(symbol);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-3">
              <Activity className="w-8 h-8 text-primary-600" />
              <h1 className="text-2xl font-bold text-gray-900">Financial Dashboard</h1>
            </div>
          </div>
          <StockSearch onSelectStock={handleSelectStock} />
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {isLoading ? (
          <div className="flex items-center justify-center h-96">
            <div className="text-center">
              <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
              <p className="mt-4 text-gray-600">Loading stock data...</p>
            </div>
          </div>
        ) : error ? (
          <div className="card text-center">
            <div className="text-red-600 text-lg">{error}</div>
            <p className="text-gray-600 mt-2">
              Try searching for: AAPL, MSFT, GOOGL, TSLA, SPY, or VOO
            </p>
          </div>
        ) : stockData ? (
          <div className="space-y-6">
            {/* Metrics Panel */}
            <MetricsPanel stock={stockData} />

            {/* Chart */}
            <StockChart symbol={selectedSymbol} />

            {/* Info Panel */}
            <div className="card bg-blue-50 border-blue-200">
              <h3 className="text-lg font-bold text-blue-900 mb-2">Demo Mode</h3>
              <p className="text-blue-800">
                This dashboard is running in demo mode with sample data. Available tickers:
                <span className="font-mono font-semibold"> AAPL, MSFT, GOOGL, TSLA, SPY, VOO</span>
              </p>
              <p className="text-blue-800 mt-2">
                To use real-time data, integrate with a financial API service like Alpha Vantage,
                Finnhub, or IEX Cloud in <code className="bg-blue-100 px-1 rounded">src/services/financeApi.ts</code>
              </p>
            </div>
          </div>
        ) : (
          <div className="card text-center">
            <Activity className="w-16 h-16 text-gray-400 mx-auto mb-4" />
            <h2 className="text-2xl font-bold text-gray-900 mb-2">Welcome to Financial Dashboard</h2>
            <p className="text-gray-600 mb-4">
              Search for a stock ticker, ETF, or mutual fund to get started
            </p>
            <p className="text-sm text-gray-500">
              Try: AAPL, MSFT, GOOGL, TSLA, SPY, or VOO
            </p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <p className="text-center text-gray-600 text-sm">
            Built with React, TypeScript, Tailwind CSS, and Recharts
          </p>
        </div>
      </footer>
    </div>
  );
};

export default Dashboard;
