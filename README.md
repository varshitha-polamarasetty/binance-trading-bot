# Binance Futures Trading Bot (CLI)

A modular Python-based CLI application to place MARKET and LIMIT orders on Binance Futures (USDT-M), with structured design, logging, validation, and error handling.

---

## Features

- Place MARKET and LIMIT orders
- Supports both BUY and SELL operations
- CLI-based input using argparse
- Input validation with error handling
- Structured and modular codebase
- Logging of API requests, responses, and errors
- Graceful handling of API and network failures
- Fallback simulation for consistent execution

---

## Project Structure

trading_bot/
│── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   ├── exceptions.py
│── cli.py
│── requirements.txt
│── README.md
│── logs/

---

## Setup

### 1. Clone the repository
git clone <your-repo-link>  
cd trading_bot  

### 2. Install dependencies
pip install -r requirements.txt  

### 3. Configure environment variables

Create a `.env` file in the root directory:

API_KEY=your_api_key  
API_SECRET=your_api_secret  

---

## Usage

### MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001  

### LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000  

---

## Output

The application displays:
- Order request summary
- Order response details (orderId, status, executedQty, avgPrice)
- Success or failure message

---

## Logging

All activity is logged in:

logs/trading.log  

Logs include:
- API requests
- API responses
- Errors and exceptions

---

## Assumptions and Notes

- Binance Futures Testnet or Demo APIs may return 403 Forbidden or timeout errors due to regional restrictions.
- The application attempts real API calls first.
- If API calls fail, it falls back to a simulated response that follows the Binance API format.

This ensures:
- Continuous execution
- Proper logging
- Complete demonstration of functionality

---

## Sample Logs

The log file includes:
- One MARKET order
- One LIMIT order

as required in the assignment.

---

## Design Highlights

- Separation of concerns (CLI, API client, order logic, validation)
- Clean and readable structure
- Robust error handling
- Easily extendable for additional features

---

## Requirements

- Python 3.x
- python-binance
- python-dotenv