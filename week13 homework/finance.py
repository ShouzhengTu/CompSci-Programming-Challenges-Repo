import yfinance as yf
import pandas
import urllib.request
from utilities import alert
import time 

def instant_sybl(sybl):
    return yf.Ticker(sybl)

def stock_search():
    alert("Search")
    query = input()
    results = yf.Search(query)
    data = results.quotes
    return data[0]['symbol']

def grep_stock_from_object(firm):
    prices = firm.history(period = "1mo")
    alert(firm.info['longName'])
    print(prices.tail())

def init_stock_explorer():
    sybl = stock_search()
    firm = instant_sybl(sybl)
    grep_stock_from_object(firm)

def calc_rsi(firm):
    closes = firm.history(period="6mo")["Close"]
    delta = closes.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    period = 14
    avg_gain = gain.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    rsi = 100 - (100 / (1 + avg_gain / avg_loss))
    return rsi.iloc[-1]

def boolean_buy(rsi,firm):
    if rsi < 30:
        alert("Buy Now")
        alert(f"RSI:{rsi}")
        grep_stock_from_object(firm)

def get_sp500():
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    requests = urllib.request.Request(
        url,
        headers={"User-Agent": "MyBot/1.0 (tushouzheng@gmail.com)"}
    )

    html = urllib.request.urlopen(requests)
    return pandas.read_html(html)[0]["Symbol"].tolist()

def stockpicker_explorer(sybls):
    for sybl in sybls:
        sybl = sybl.replace(".", "-")
        firm = instant_sybl(sybl)
        rsi = calc_rsi(firm)
        boolean_buy(rsi,firm)
    alert("Filter Completed")

def stockpicker():
    starttime = time.time()
    sybls = get_sp500()
    stockpicker_explorer(sybls)
    print(f"fianl result in {time.time()-starttime}")

stockpicker()



