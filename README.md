# Binance Futures Testnet Trading Bot (Python)

A simplified yet production-style trading bot built using the **Binance Futures Testnet** and the official **python-binance** library.  
This project was developed as part of an **internship application assignment** and demonstrates API integration, order execution, error handling, and strategy implementation.

---

## 🚀 Features

### ✅ Core Features

- Connects to **Binance USDT-M Futures Testnet**
- Supports **BUY** and **SELL** orders
- Places orders using official Binance Futures API
- Command-line interface (CLI) for user interaction
- Proper logging of API requests, responses, and errors
- Input validation and minimum notional checks
- Clean and reusable code structure

### 📊 Supported Order Types

1. **Market Order**
2. **Limit Order**
3. **Stop-Limit Order**
4. **TWAP Order (Bonus)**
   - Splits a large order into smaller market orders
   - Executes them at fixed time intervals
   - Includes per-slice minimum notional validation

---

## 🛠 Tech Stack

- **Language:** Python 3
- **API:** Binance Futures Testnet
- **Library:** `python-binance`
- **Interface:** Command Line Interface (CLI)

---

## 📂 Project Structure

trading_bot/
│
├── bot.py # Core trading logic
├── cli.py # CLI interface & input handling
├── config.py # API keys & configuration
├── logger.py # Logging setup
├── requirements.txt # Dependencies
└── README.md # Project documentation

---

## 🔑 Binance Testnet Setup

1. Visit: https://testnet.binancefuture.com
2. Log in using Binance or GitHub account
3. Go to **API Management**
4. Generate **API Key** and **Secret**
5. Add test USDT using the **Faucet**

⚠️ **Important:**  
This bot uses the **testnet only**. No real funds are involved.

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone <repository-url>
cd trading_bot
```
