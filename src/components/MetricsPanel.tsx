import React from 'react';
import { TrendingUp, TrendingDown } from 'lucide-react';
import type { StockQuote } from '../types/finance';

interface MetricsPanelProps {
  stock: StockQuote;
}

const MetricsPanel: React.FC<MetricsPanelProps> = ({ stock }) => {
  const formatNumber = (num: number | null): string => {
    if (num === null) return 'N/A';
    return num.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  };

  const formatMarketCap = (num: number): string => {
    if (num >= 1e12) return `$${(num / 1e12).toFixed(2)}T`;
    if (num >= 1e9) return `$${(num / 1e9).toFixed(2)}B`;
    if (num >= 1e6) return `$${(num / 1e6).toFixed(2)}M`;
    return `$${num.toLocaleString()}`;
  };

  const formatVolume = (num: number): string => {
    if (num >= 1e9) return `${(num / 1e9).toFixed(2)}B`;
    if (num >= 1e6) return `${(num / 1e6).toFixed(2)}M`;
    if (num >= 1e3) return `${(num / 1e3).toFixed(2)}K`;
    return num.toString();
  };

  const isPositive = stock.change >= 0;

  return (
    <div className="w-full">
      {/* Header */}
      <div className="mb-6">
        <div className="flex items-start justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{stock.symbol}</h1>
            <p className="text-lg text-gray-600 mt-1">{stock.name}</p>
          </div>
          <div className="text-right">
            <div className="text-4xl font-bold text-gray-900">
              ${stock.price.toFixed(2)}
            </div>
            <div className={`flex items-center justify-end mt-1 text-lg font-semibold ${
              isPositive ? 'text-green-600' : 'text-red-600'
            }`}>
              {isPositive ? <TrendingUp className="w-5 h-5 mr-1" /> : <TrendingDown className="w-5 h-5 mr-1" />}
              {isPositive ? '+' : ''}{stock.change.toFixed(2)} ({isPositive ? '+' : ''}{stock.changePercent.toFixed(2)}%)
            </div>
          </div>
        </div>
      </div>

      {/* Key Metrics Grid */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
        <div className="card">
          <div className="metric-label">Market Cap</div>
          <div className="metric-value text-lg">{formatMarketCap(stock.marketCap)}</div>
        </div>

        <div className="card">
          <div className="metric-label">P/E Ratio</div>
          <div className="metric-value text-lg">
            {stock.peRatio !== null ? stock.peRatio.toFixed(2) : 'N/A'}
          </div>
        </div>

        <div className="card">
          <div className="metric-label">EPS</div>
          <div className="metric-value text-lg">
            ${stock.eps !== null ? stock.eps.toFixed(2) : 'N/A'}
          </div>
        </div>

        <div className="card">
          <div className="metric-label">Dividend Yield</div>
          <div className="metric-value text-lg">
            {stock.dividendYield !== null ? `${stock.dividendYield.toFixed(2)}%` : 'N/A'}
          </div>
        </div>
      </div>

      {/* Trading Details */}
      <div className="card">
        <h3 className="text-lg font-bold text-gray-900 mb-4">Trading Details</h3>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
          <div>
            <div className="metric-label">Open</div>
            <div className="text-lg font-semibold text-gray-900">
              ${formatNumber(stock.open)}
            </div>
          </div>

          <div>
            <div className="metric-label">Previous Close</div>
            <div className="text-lg font-semibold text-gray-900">
              ${formatNumber(stock.previousClose)}
            </div>
          </div>

          <div>
            <div className="metric-label">Volume</div>
            <div className="text-lg font-semibold text-gray-900">
              {formatVolume(stock.volume)}
            </div>
          </div>

          <div>
            <div className="metric-label">Day Range</div>
            <div className="text-lg font-semibold text-gray-900">
              ${formatNumber(stock.low)} - ${formatNumber(stock.high)}
            </div>
          </div>

          <div>
            <div className="metric-label">52 Week High</div>
            <div className="text-lg font-semibold text-gray-900">
              ${formatNumber(stock.fiftyTwoWeekHigh)}
            </div>
          </div>

          <div>
            <div className="metric-label">52 Week Low</div>
            <div className="text-lg font-semibold text-gray-900">
              ${formatNumber(stock.fiftyTwoWeekLow)}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default MetricsPanel;
