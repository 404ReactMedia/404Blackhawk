import type { StockQuote, HistoricalDataPoint, TimeFrame, CompanyProfile } from '../types/finance';

// For demo purposes, we'll use mock data. In production, replace with real API calls
// Popular free APIs: Alpha Vantage, Finnhub, IEX Cloud, Yahoo Finance

const DEMO_STOCKS: { [key: string]: StockQuote } = {
  'AAPL': {
    symbol: 'AAPL',
    name: 'Apple Inc.',
    price: 178.72,
    change: 2.45,
    changePercent: 1.39,
    volume: 52789000,
    marketCap: 2780000000000,
    peRatio: 29.45,
    eps: 6.07,
    dividendYield: 0.52,
    high: 179.23,
    low: 176.45,
    open: 177.12,
    previousClose: 176.27,
    fiftyTwoWeekHigh: 199.62,
    fiftyTwoWeekLow: 164.08,
  },
  'MSFT': {
    symbol: 'MSFT',
    name: 'Microsoft Corporation',
    price: 378.91,
    change: -1.23,
    changePercent: -0.32,
    volume: 21456000,
    marketCap: 2820000000000,
    peRatio: 35.12,
    eps: 10.79,
    dividendYield: 0.78,
    high: 381.45,
    low: 377.89,
    open: 380.12,
    previousClose: 380.14,
    fiftyTwoWeekHigh: 420.82,
    fiftyTwoWeekLow: 309.45,
  },
  'GOOGL': {
    symbol: 'GOOGL',
    name: 'Alphabet Inc.',
    price: 141.80,
    change: 3.67,
    changePercent: 2.66,
    volume: 28934000,
    marketCap: 1780000000000,
    peRatio: 26.89,
    eps: 5.27,
    dividendYield: 0.00,
    high: 142.34,
    low: 139.56,
    open: 140.23,
    previousClose: 138.13,
    fiftyTwoWeekHigh: 155.27,
    fiftyTwoWeekLow: 121.46,
  },
  'TSLA': {
    symbol: 'TSLA',
    name: 'Tesla, Inc.',
    price: 242.84,
    change: 8.45,
    changePercent: 3.60,
    volume: 112567000,
    marketCap: 771000000000,
    peRatio: 77.32,
    eps: 3.14,
    dividendYield: 0.00,
    high: 245.67,
    low: 238.92,
    open: 239.45,
    previousClose: 234.39,
    fiftyTwoWeekHigh: 299.29,
    fiftyTwoWeekLow: 138.80,
  },
  'SPY': {
    symbol: 'SPY',
    name: 'SPDR S&P 500 ETF Trust',
    price: 448.59,
    change: 1.23,
    changePercent: 0.27,
    volume: 45678000,
    marketCap: 412000000000,
    peRatio: null,
    eps: null,
    dividendYield: 1.32,
    high: 449.12,
    low: 446.78,
    open: 447.34,
    previousClose: 447.36,
    fiftyTwoWeekHigh: 476.23,
    fiftyTwoWeekLow: 408.67,
  },
  'VOO': {
    symbol: 'VOO',
    name: 'Vanguard S&P 500 ETF',
    price: 412.45,
    change: 0.89,
    changePercent: 0.22,
    volume: 3456000,
    marketCap: 398000000000,
    peRatio: null,
    eps: null,
    dividendYield: 1.28,
    high: 413.23,
    low: 411.12,
    open: 411.78,
    previousClose: 411.56,
    fiftyTwoWeekHigh: 437.89,
    fiftyTwoWeekLow: 375.34,
  },
};

// Generate mock historical data
const generateHistoricalData = (
  _symbol: string,
  days: number,
  basePrice: number
): HistoricalDataPoint[] => {
  const data: HistoricalDataPoint[] = [];
  const now = new Date();

  for (let i = days - 1; i >= 0; i--) {
    const date = new Date(now);
    date.setDate(date.getDate() - i);

    // Generate realistic price movements
    const volatility = 0.02;
    const trend = (Math.random() - 0.48) * volatility;
    const dayVolatility = 0.01;

    const close = basePrice * (1 + trend * (days - i) / days);
    const open = close * (1 + (Math.random() - 0.5) * dayVolatility);
    const high = Math.max(open, close) * (1 + Math.random() * dayVolatility);
    const low = Math.min(open, close) * (1 - Math.random() * dayVolatility);
    const volume = Math.floor(Math.random() * 50000000 + 20000000);

    data.push({
      date: date.toISOString().split('T')[0],
      open: parseFloat(open.toFixed(2)),
      high: parseFloat(high.toFixed(2)),
      low: parseFloat(low.toFixed(2)),
      close: parseFloat(close.toFixed(2)),
      volume,
    });
  }

  return data;
};

export const getStockQuote = async (symbol: string): Promise<StockQuote> => {
  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 500));

  const upperSymbol = symbol.toUpperCase();

  if (DEMO_STOCKS[upperSymbol]) {
    return DEMO_STOCKS[upperSymbol];
  }

  throw new Error(`Stock symbol "${symbol}" not found. Try: AAPL, MSFT, GOOGL, TSLA, SPY, VOO`);
};

export const getHistoricalData = async (
  symbol: string,
  timeFrame: TimeFrame
): Promise<HistoricalDataPoint[]> => {
  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 500));

  const upperSymbol = symbol.toUpperCase();
  const stock = DEMO_STOCKS[upperSymbol];

  if (!stock) {
    throw new Error(`Stock symbol "${symbol}" not found`);
  }

  const daysMap: { [key in TimeFrame]: number } = {
    '1D': 1,
    '5D': 5,
    '1M': 30,
    '3M': 90,
    '1Y': 365,
    '3Y': 1095,
    '5Y': 1825,
    'MAX': 3650,
  };

  const days = daysMap[timeFrame];
  return generateHistoricalData(upperSymbol, days, stock.price);
};

export const searchStocks = async (query: string): Promise<StockQuote[]> => {
  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 300));

  const upperQuery = query.toUpperCase();

  return Object.values(DEMO_STOCKS).filter(
    stock =>
      stock.symbol.includes(upperQuery) ||
      stock.name.toUpperCase().includes(upperQuery)
  );
};

export const getCompanyProfile = async (symbol: string): Promise<CompanyProfile> => {
  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 500));

  const profiles: { [key: string]: CompanyProfile } = {
    'AAPL': {
      symbol: 'AAPL',
      name: 'Apple Inc.',
      exchange: 'NASDAQ',
      industry: 'Consumer Electronics',
      sector: 'Technology',
      description: 'Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories worldwide.',
      website: 'https://www.apple.com',
      ceo: 'Tim Cook',
      employees: 164000,
    },
    'MSFT': {
      symbol: 'MSFT',
      name: 'Microsoft Corporation',
      exchange: 'NASDAQ',
      industry: 'Software',
      sector: 'Technology',
      description: 'Microsoft Corporation develops, licenses, and supports software, services, devices, and solutions worldwide.',
      website: 'https://www.microsoft.com',
      ceo: 'Satya Nadella',
      employees: 221000,
    },
  };

  return profiles[symbol.toUpperCase()] || {
    symbol: symbol.toUpperCase(),
    name: DEMO_STOCKS[symbol.toUpperCase()]?.name || 'Unknown',
    exchange: 'NASDAQ',
    industry: 'N/A',
    sector: 'N/A',
    description: 'Information not available',
    website: '',
    ceo: 'N/A',
    employees: 0,
  };
};
