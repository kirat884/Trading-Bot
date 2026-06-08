# Binance Futures Testnet Trading Bot

A Python-based CLI trading bot for placing MARKET and LIMIT orders on Binance Futures Testnet (USDT-M). Built with clean, layered architecture, structured logging, and robust error handling.

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py         # Binance API client (REST + HMAC signing)
│   ├── orders.py         # Order placement logic
│   ├── validators.py     # Input validation
│   └── logging_config.py # Logging setup
├── cli.py                # CLI entry point (argparse)
├── main.py               # Alternative entry point
├── logs/
│   └── trading_bot.log   # Sample log file (MARKET + LIMIT orders)
├── .env.example
├── requirements.txt
└── README.md
```

## Features

- Place **MARKET** and **LIMIT** orders on Binance Futures Testnet (USDT-M)
- Supports **BUY** and **SELL** sides
- CLI interface via `argparse` with full input validation
- Prints clear order request summary and full API response details
- Logs all API requests, responses, and errors to `logs/trading_bot.log`
- Handles API errors, invalid input, and network failures gracefully

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/kirat884/Trading-Bot.git
cd Trading-Bot
```

### 2. Create and activate a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API credentials
```bash
cp .env.example .env
```
Open `.env` and fill in your Binance Futures Testnet API keys:
```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
BINANCE_BASE_URL=https://testnet.binancefuture.com
```
> Get your testnet API keys from: https://testnet.binancefuture.com

## How to Run

**MARKET BUY order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**MARKET SELL order:**
```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

**LIMIT BUY order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000
```

**LIMIT SELL order:**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 110000
```

## Sample Output

```
========== ORDER REQUEST SUMMARY ==========
Symbol: BTCUSDT
Side: BUY
Order Type: MARKET
Quantity: 0.001
Price: Not required for MARKET

========== ORDER RESPONSE ==========
Order ID: 14498223537
Status: FILLED
Executed Quantity: 0.001
Average Price: N/A

SUCCESS: Order placed successfully.
```

## Log Files

Sample log files from real testnet executions are included in `logs/trading_bot.log`:
- Multiple successful **MARKET BUY** orders (status: `FILLED`)
- Successful **LIMIT SELL** orders (status: `NEW`, awaiting fill at target price)
- API error examples (invalid key format, price out of range)

## Error Handling

| Scenario | Handling |
|---|---|
| Missing `--price` for LIMIT | Caught before API call with clear message |
| Invalid `--side` or `--type` value | `ValueError` raised with expected values |
| Quantity ≤ 0 | Validated and rejected before API call |
| API error (4xx/5xx) | Logged + printed with Binance error code & message |
| Network timeout / connection error | `requests.exceptions.RequestException` caught |
| Missing API credentials in `.env` | Raised at startup with setup instructions |

## Assumptions

- All orders target Binance Futures **Testnet** only — no real funds involved.
- Testnet base URL: `https://testnet.binancefuture.com`
- Mainnet API keys will **not** work — must use testnet-specific keys.
- `--price` is required only for LIMIT orders; ignored for MARKET.
- Quantities must follow Binance lot size rules (e.g. min `0.001` BTC).
