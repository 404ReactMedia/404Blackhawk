# Financial Dashboard

A comprehensive financial dashboard for analyzing stocks, ETFs, mutual funds, and index funds. Built with React, TypeScript, Tailwind CSS, and Recharts.

![Financial Dashboard](https://img.shields.io/badge/React-18-blue)
![TypeScript](https://img.shields.io/badge/TypeScript-5-blue)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-3-cyan)

## Features

### Core Functionality
- **Real-time Stock Search**: Search and select from multiple stock tickers, ETFs, and mutual funds
- **Interactive Price Charts**: Visualize price movements across multiple timeframes
- **Comprehensive Metrics**: View key financial indicators at a glance
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices

### Key Metrics Displayed
- **Valuation Metrics**
  - P/E Ratio (Price-to-Earnings)
  - EPS (Earnings Per Share)
  - Market Capitalization
  - Dividend Yield

- **Trading Data**
  - Current Price
  - Day's Open & Close
  - Day Range (Low-High)
  - Previous Close
  - 52-Week High & Low
  - Trading Volume

### Timeframe Analysis
View price performance across multiple periods:
- 1 Day (1D)
- 5 Days (5D)
- 1 Month (1M)
- 3 Months (3M)
- 1 Year (1Y)
- 3 Years (3Y)
- 5 Years (5Y)
- Maximum (MAX)

## Demo Tickers

The application currently runs in demo mode with the following sample tickers:
- **AAPL** - Apple Inc.
- **MSFT** - Microsoft Corporation
- **GOOGL** - Alphabet Inc.
- **TSLA** - Tesla, Inc.
- **SPY** - SPDR S&P 500 ETF Trust
- **VOO** - Vanguard S&P 500 ETF

## Getting Started

### Prerequisites
- Node.js 18+
- npm or yarn

### Installation

1. Clone the repository:
```bash
git clone https://github.com/404Blackhawk/404Blackhawk.git
cd 404Blackhawk
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

4. Open your browser and navigate to `http://localhost:5173`

### Building for Production

```bash
npm run build
```

The built files will be in the `dist/` directory.

### Preview Production Build

```bash
npm run preview
```

## Project Structure

```
├── src/
│   ├── components/
│   │   ├── Dashboard.tsx         # Main dashboard container
│   │   ├── StockSearch.tsx       # Stock search component
│   │   ├── MetricsPanel.tsx      # Financial metrics display
│   │   └── StockChart.tsx        # Interactive price chart
│   ├── services/
│   │   └── financeApi.ts         # API service layer
│   ├── types/
│   │   └── finance.ts            # TypeScript type definitions
│   ├── App.tsx                   # Root component
│   ├── index.css                 # Global styles with Tailwind
│   └── main.tsx                  # Application entry point
├── public/                       # Static assets
├── index.html                    # HTML template
├── tailwind.config.js            # Tailwind CSS configuration
├── postcss.config.js             # PostCSS configuration
├── vite.config.ts                # Vite configuration
└── package.json                  # Project dependencies
```

## Integrating Real Financial Data

The dashboard currently uses mock data for demonstration purposes. To integrate real-time financial data:

1. Choose a financial data provider:
   - [Alpha Vantage](https://www.alphavantage.co/) - Free tier available
   - [Finnhub](https://finnhub.io/) - Free tier available
   - [IEX Cloud](https://iexcloud.io/) - Free tier available
   - [Yahoo Finance API](https://www.yahoofinanceapi.com/)

2. Sign up for an API key

3. Update `src/services/financeApi.ts` to use the real API:

```typescript
// Example with Alpha Vantage
const API_KEY = 'your_api_key';
const BASE_URL = 'https://www.alphavantage.co/query';

export const getStockQuote = async (symbol: string): Promise<StockQuote> => {
  const response = await fetch(
    `${BASE_URL}?function=GLOBAL_QUOTE&symbol=${symbol}&apikey=${API_KEY}`
  );
  const data = await response.json();
  // Transform API response to StockQuote type
  return transformData(data);
};
```

4. Consider implementing:
   - Caching to reduce API calls
   - Error handling for rate limits
   - Loading states
   - Data refresh intervals

## Technology Stack

- **React 18** - UI library
- **TypeScript** - Type-safe JavaScript
- **Vite** - Fast build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **Recharts** - React charting library
- **Lucide React** - Beautiful icon set
- **Axios** - HTTP client (ready for API integration)

## Features Roadmap

- [ ] Real-time data integration
- [ ] Watchlist functionality
- [ ] Portfolio tracking
- [ ] News feed integration
- [ ] Advanced charting (candlestick, volume)
- [ ] Technical indicators (RSI, MACD, Bollinger Bands)
- [ ] Comparison tool (compare multiple stocks)
- [ ] Dark mode
- [ ] Export data to CSV/PDF
- [ ] User authentication and saved preferences

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

**Andre Houseway**
- Email: ahouseway@gmail.com
- GitHub: [@404Blackhawk](https://github.com/404Blackhawk)
- Interests: Blockchain Technology, Web3, React, Node.js, Python

## Acknowledgments

- Inspired by financial dashboards from Yahoo Finance, MSN Money, and Perplexity Finance
- Built as a learning project to explore React, TypeScript, and financial data visualization
