# Binance Futures Trading Bot (Testnet)

## Overview

This project is a Python-based trading bot developed for the Binance Futures Testnet (USDT-M). It allows users to place Market and Limit orders through a Command Line Interface (CLI) with input validation, logging, and exception handling.

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Input validation
- Order request summary
- Order response details
- Logging of API requests, responses, and errors
- Exception handling
- Binance Futures Testnet support

---

## Project Structure

```
trading_bot/
│
├── Trading_bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── requirements.txt
├── README.md
└── .env
```

---

## Installation

### Clone the repository

```bash
git clone <repository_url>
cd trading_bot
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the project root.

```
BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key
```

---

## Running the Application

```bash
python cli.py
```

---

## Example

```
==================================================
      BINANCE FUTURES TRADING BOT
==================================================
1. Place Order
2. View Open Orders
3. View Positions
4. Exit
==================================================

Enter your choice: 1

Enter Symbol: BTCUSDT
Enter Side (BUY/SELL): BUY
Enter Order Type (MARKET/LIMIT): MARKET
Enter Quantity: 0.001
```

### Output

```
Order Request Summary
---------------------
Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.001

Order Placed Successfully

Order ID       : 123456789
Status         : FILLED
Executed Qty   : 0.001
Average Price  : 117820.50
```

---

## Logging

All API requests, responses, and errors are stored in:

```
logs/trading.log
```

Example:

```
INFO | Market Order Request | Symbol=BTCUSDT | Side=BUY | Quantity=0.001

INFO | Market Order Response | OrderId=123456789 | Status=FILLED

ERROR | Failed to place order: APIError(...)
```

---

## Assumptions

- Binance Futures Testnet account is active.
- Testnet API credentials are valid.
- Sufficient testnet balance is available.
- Internet connection is available.

---

## Technologies Used

- Python 3.x
- python-binance
- python-dotenv
- Binance Futures Testnet