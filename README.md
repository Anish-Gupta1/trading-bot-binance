# Binance Futures Testnet Trading Bot

A Python-based Binance Futures Testnet Trading Bot that supports multiple order types, interactive CLI-based trading, logging, validation, and error handling.

## Features

### Core Features

* Place **Market Orders**
* Place **Limit Orders**
* Place **Stop-Limit Orders**
* Support for both:

  * BUY
  * SELL
* Interactive CLI Menu
* Input Validation
* Structured Logging
* Error Handling
* View Account Balances
* View Open Orders
* View Open Positions
* View Order History

### Bonus Features Implemented

* Stop-Limit Orders
* TWAP (Time Weighted Average Price) Orders
* Enhanced Interactive CLI
* Rich Tables for Better Terminal UI
* Symbol Selection Menu
* Custom Symbol Validation

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repository-url>
cd trading_bot
```

## 2. Create Virtual Environment

```bash
python3 -m venv venv
```

Activate:

### Linux / macOS

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create Binance Futures Testnet Account

Visit:

https://testnet.binancefuture.com

Generate:

* API Key
* Secret Key

---

## 5. Configure Environment Variables

Create a `.env` file:

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_SECRET_KEY
```

---

## 6. Verify Connection

```bash
python test_connection.py
```

Expected:

```text
Connected Successfully
Can Trade: True
```

---

# Running the Application

Launch the interactive terminal:

```bash
python cli.py
```

Example menu:

```text
? Choose Action

> Market Order
  Limit Order
  Stop Limit Order
  TWAP Order
  View Balance
  View Open Orders
  View Positions
  View Order History
  Exit
```

---

# Supported Order Types

## Market Order

Executes immediately at the best available market price.

### Example

```text
Choose Action -> Market Order

Symbol: BTCUSDT
Side: BUY
Quantity: 0.01
```

---

## Limit Order

Places an order that executes only when the specified price is reached.

### Example

```text
Choose Action -> Limit Order

Symbol: BTCUSDT
Side: BUY
Quantity: 0.10
Price: 75000
```

---

## Stop-Limit Order

Places a limit order only after a trigger price is reached.

### Example

```text
Choose Action -> Stop Limit Order

Symbol: BTCUSDT
Side: BUY
Quantity: 0.10

Stop Price: 72000
Limit Price: 72100
```

---

## TWAP Order

TWAP (Time Weighted Average Price) splits a large order into smaller market orders executed at fixed intervals.

### Example

```text
Choose Action -> TWAP Order

Symbol: BTCUSDT
Side: BUY

Quantity: 0.10
Slices: 5
Interval: 3
```

This will create:

```text
Order 1
wait 3 seconds

Order 2
wait 3 seconds

Order 3
wait 3 seconds

Order 4
wait 3 seconds

Order 5
```

---

# Logging

All API requests, responses, and errors are logged.

Log file:

```text
logs/
```

Reviewers can inspect the log file for complete execution history.

---

# Validation

The application validates:

* Supported order types
* BUY / SELL side
* Quantity > 0
* Price > 0
* Stop Price > 0
* Valid Binance Symbols

Invalid inputs are rejected before any API request is sent.

---

# Error Handling

The bot handles:

### Validation Errors

```text
Quantity must be greater than 0
```

### Binance API Errors

```text
Margin is insufficient
```

### Network Errors

```text
Connection timeout
```

### Unexpected Errors

Unhandled exceptions are caught and displayed gracefully.

---
---


# Proof of Executed Trades

## Market Order Execution

A Market Buy order was successfully executed on Binance Futures Testnet.

Evidence includes:

* Order Type: Market
* Side: Buy
* Executed immediately at market price
* Trade details visible in Binance Futures Testnet order history

Screenshot Provided:

* Market Trade Proof

![Market Order](screenshots/market.png)
![Market Order](screenshots/market_l.png)

---

## Limit Order Execution

A Limit Buy order was successfully placed and executed.

Evidence includes:

* Order Type: Limit
* Side: Buy
* User-defined price
* Execution recorded in Binance Futures Testnet order history

Screenshot Provided:

* Limit Trade Proof

![Limit Order](screenshots/limit.png)
![Limit Order](screenshots/limit_l.png)

---

## TWAP Order Execution

A TWAP order was successfully executed.

Configuration:

```text
Slices: 5
Interval: 3 seconds
```

Result:

The total order quantity was split into five smaller market orders.

Execution timestamps from Binance Testnet:

```text
01:58:34
01:58:37
01:58:41
01:58:44
01:58:48
```

This demonstrates approximately 3-second spacing between executions, matching the configured TWAP interval.

Screenshot Provided:

* TWAP Trade Proof

![TWAP Order](screenshots/twap.png)
![TWAP Order](screenshots/twap_l.png)


---

## Order Histroy

![Order History ](screenshots/his.png)



# Technologies Used

* Python 3.x
* python-binance
* Rich
* Questionary
* dotenv
* Binance Futures Testnet API

---

