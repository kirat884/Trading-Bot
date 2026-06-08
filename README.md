# Binance Futures Testnet Trading Bot

A Python-based CLI trading bot for placing MARKET and LIMIT orders on Binance Futures Testnet (USDT-M). Built with clean architecture, structured logging, and error handling.

## Project Structure

```
trading_bot/
├── bot/
│   ├── client.py         # Binance API client wrapper
│   ├── orders.py         # Order placement logic
│   ├── validators.py     # Input validation
│   └── logging_config.py
├── cli.py                # CLI entry point
├── .env.example
├── requirements.txt
└── README.md
```

## Features

- Place MARKET and LIMIT orders on Binance Futures Testnet
- Supports BUY and SELL sides
- CLI interface via argparse with input validation
- Prints order request summary and full response details
- Logs all API requests, responses, and errors to a log file
- Handles API errors, invalid input, and network failures

## Setup

1. Clone the repository:
```
git clone https://github.com/kirat884/Trading-Bot.git
cd Trading-Bot
```

2. Create and activate virtual environment:
```
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux
```

3. Install dependencies:
```
pip install -r requirements.txt
```

4. Set up API credentials:
```
cp .env.example .env
```
Then open `.env` and add your Binance Futures Testnet keys:
```
API_KEY=your_key_here
API_SECRET=your_secret_here
```
Get keys from: https://testnet.binancefuture.com

## How to Run

MARKET BUY order:
```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

MARKET SELL order:
```
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

LIMIT BUY order:
```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

LIMIT SELL order:
```
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3000
```

## Sample Output

```
========== ORDER REQUEST SUMMARY ==========
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001
Price    : Not required for MARKET

========== ORDER RESPONSE ==========
Order ID          : 3951672964
Status            : FILLED
Executed Quantity : 0.001
Average Price     : 43250.50

SUCCESS: Order placed successfully.
```

## Assumptions

- All orders use Binance Futures Testnet only. No real funds involved.
- Testnet base URL: https://testnet.binancefuture.com
- Mainnet API keys will NOT work — must use testnet keys.
- `--price` is only required for LIMIT orders, ignored for MARKET.
- Quantity must follow Binance lot size rules (e.g. 0.001 for BTC).

## Error Handling

- Invalid input: missing fields, wrong BUY/SELL or MARKET/LIMIT values
- API errors: Binance error codes with messages
- Network failures: timeouts and connection errors
- Missing price for LIMIT: caught before hitting the API
