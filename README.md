#  Binance Futures Trading Bot (CLI)

A simple Python-based trading bot that allows users to place MARKET and LIMIT orders on Binance Futures Testnet using a command-line interface.



##  Features

- Place MARKET orders (BUY/SELL)
- Place LIMIT orders (BUY/SELL)
- Input validation
- Logging system
- Secure API key management using `.env`



## Tech Stack

- Python
- python-binance
- dotenv



##  Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── .env
├── requirements.txt
├── README.md



## Setup Instructions

1. Clone repository

bash:
git clone <repo_link>
cd trading_bot