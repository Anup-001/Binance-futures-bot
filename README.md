# Binance Futures Testnet Bot

This is a basic trading bot for Binance Futures testnet built with Python.

## Features

- Place MARKET and LIMIT orders
- Uses Binance Futures Testnet
- Python-binance wrapper
- Logs order actions to console

## Setup

1. Clone the repo
2. Create `.env` file:
    ```
    API_KEY=your_testnet_api_key
    API_SECRET=your_testnet_api_secret
    ```
3. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
4. Run the bot:
    ```
    trading-bot.py
    ```
Note: On Binance Futures Testnet, orders may not get filled (i.e., executedQty = 0) due to lack of matching liquidity. This behavior is expected and does not indicate a problem in the bot logic.

## Warning

**For educational use only. Do not use with real funds.**
  