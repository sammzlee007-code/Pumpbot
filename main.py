!pip install ccxt

import ccxt
import time
import random

exchange = ccxt.binance({
    'apiKey': 'YOUR_API_KEY',
    'secret': 'YOUR_SECRET',
    'enableRateLimit': True,
})

symbol = 'SHIB/USDT'

for _ in range(10000):
    amount = random.uniform(0.0001, 0.001)
    exchange.fetch_ticker(symbol)
    exchange.create_market_buy_order(symbol, amount)
    time.sleep(random.uniform(0.1, 0.5))
    exchange.create_market_sell_order(symbol, amount)
