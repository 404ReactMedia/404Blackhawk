import React, { useState, useEffect } from 'react';
import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';
import type { TimeFrame, HistoricalDataPoint } from '../types/finance';
import { getHistoricalData } from '../services/financeApi';

interface StockChartProps {
  symbol: string;
}

const timeFrames: TimeFrame[] = ['1D', '5D', '1M', '3M', '1Y', '3Y', '5Y', 'MAX'];

const StockChart: React.FC<StockChartProps> = ({ symbol }) => {
  const [selectedTimeFrame, setSelectedTimeFrame] = useState<TimeFrame>('1M');
  const [chartData, setChartData] = useState<HistoricalDataPoint[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadChartData = async () => {
      setIsLoading(true);
      setError(null);
      try {
        const data = await getHistoricalData(symbol, selectedTimeFrame);
        setChartData(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load chart data');
      } finally {
        setIsLoading(false);
      }
    };

    loadChartData();
  }, [symbol, selectedTimeFrame]);

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    if (selectedTimeFrame === '1D') {
      return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
    } else if (selectedTimeFrame === '5D' || selectedTimeFrame === '1M') {
      return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    } else {
      return date.toLocaleDateString('en-US', { month: 'short', year: '2-digit' });
    }
  };

  const formatPrice = (value: number) => {
    return `$${value.toFixed(2)}`;
  };

  const isPositive = chartData.length > 0 &&
    chartData[chartData.length - 1].close >= chartData[0].close;

  return (
    <div className="card w-full">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-6 gap-4">
        <h2 className="text-2xl font-bold text-gray-900">Price Chart</h2>

        <div className="flex flex-wrap gap-2">
          {timeFrames.map((tf) => (
            <button
              key={tf}
              onClick={() => setSelectedTimeFrame(tf)}
              className={`px-3 py-1.5 rounded-md font-medium transition-colors ${
                selectedTimeFrame === tf
                  ? 'bg-primary-600 text-white'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
            >
              {tf}
            </button>
          ))}
        </div>
      </div>

      {isLoading ? (
        <div className="flex items-center justify-center h-96">
          <div className="text-gray-500">Loading chart data...</div>
        </div>
      ) : error ? (
        <div className="flex items-center justify-center h-96">
          <div className="text-red-600">{error}</div>
        </div>
      ) : (
        <ResponsiveContainer width="100%" height={400}>
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="colorPrice" x1="0" y1="0" x2="0" y2="1">
                <stop
                  offset="5%"
                  stopColor={isPositive ? '#10b981' : '#ef4444'}
                  stopOpacity={0.3}
                />
                <stop
                  offset="95%"
                  stopColor={isPositive ? '#10b981' : '#ef4444'}
                  stopOpacity={0}
                />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
            <XAxis
              dataKey="date"
              tickFormatter={formatDate}
              stroke="#6b7280"
              style={{ fontSize: '12px' }}
            />
            <YAxis
              tickFormatter={formatPrice}
              stroke="#6b7280"
              style={{ fontSize: '12px' }}
              domain={['auto', 'auto']}
            />
            <Tooltip
              contentStyle={{
                backgroundColor: 'white',
                border: '1px solid #e5e7eb',
                borderRadius: '8px',
                padding: '12px',
              }}
              labelFormatter={formatDate}
              formatter={(value: number) => [formatPrice(value), 'Price']}
            />
            <Area
              type="monotone"
              dataKey="close"
              stroke={isPositive ? '#10b981' : '#ef4444'}
              strokeWidth={2}
              fill="url(#colorPrice)"
            />
          </AreaChart>
        </ResponsiveContainer>
      )}

      {!isLoading && !error && chartData.length > 0 && (
        <div className="mt-4 grid grid-cols-2 sm:grid-cols-4 gap-4 pt-4 border-t border-gray-200">
          <div>
            <div className="text-xs text-gray-600">High</div>
            <div className="font-semibold text-gray-900">
              ${Math.max(...chartData.map((d) => d.high)).toFixed(2)}
            </div>
          </div>
          <div>
            <div className="text-xs text-gray-600">Low</div>
            <div className="font-semibold text-gray-900">
              ${Math.min(...chartData.map((d) => d.low)).toFixed(2)}
            </div>
          </div>
          <div>
            <div className="text-xs text-gray-600">Avg Volume</div>
            <div className="font-semibold text-gray-900">
              {(
                chartData.reduce((sum, d) => sum + d.volume, 0) / chartData.length / 1e6
              ).toFixed(2)}M
            </div>
          </div>
          <div>
            <div className="text-xs text-gray-600">Return</div>
            <div
              className={`font-semibold ${
                isPositive ? 'text-green-600' : 'text-red-600'
              }`}
            >
              {isPositive ? '+' : ''}
              {(
                ((chartData[chartData.length - 1].close - chartData[0].close) /
                  chartData[0].close) *
                100
              ).toFixed(2)}%
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default StockChart;
