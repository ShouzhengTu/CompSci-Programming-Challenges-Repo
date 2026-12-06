
from concurrent.futures import ThreadPoolExecutor
import time
import yfinance as yf
import pandas
import urllib.request
from utilities import alert

#behavior functions

def instant_sybl(sybl):
    return yf.Ticker(sybl)

def stock_search():
    alert("Search")
    query = input()
    results = yf.Search(query)
    data = results.quotes
    try: 
        return data[0]['symbol']
    except IndexError:
        print("Oops...Invlid Results Check Spelling of Company Name")
        return IndexError

def grep_stock_from_object(f,r=None):
    prices = f.history(period="1mo")
    alert(f.info['longName'])
    print(prices.tail())
    if r is not None:
        alert(str(r))


def init_stock_explorer():
    sybl = stock_search()
    if sybl == IndexError:
        return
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


def boolean_buy(rsi, firm):
    if rsi < 30:
        return (firm,rsi)


def get_sp500():
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    requests = urllib.request.Request(
        url,
        headers={"User-Agent": "MyBot/1.0 (tushouzheng@gmail.com"}
    )

    html = urllib.request.urlopen(requests)
    return pandas.read_html(html)[0]["Symbol"].tolist()

def stockpicker_explorer(sybls):
    starttime = time.time()
    sybls = map(lambda s: s.replace(".", "-"), sybls)

    with ThreadPoolExecutor(max_workers=30) as exe:
        
        firms = [*exe.map(instant_sybl, sybls)]
        rsi = [*exe.map(calc_rsi, firms)]
        exe.shutdown(wait=True)

    filter_firms = list(map(boolean_buy, *(rsi, firms)))
    filter_firms = filter(None, filter_firms)

    for filter_firm in filter_firms:
        f,r = filter_firm
        grep_stock_from_object(f,r)

    alert(f"final result in {time.time()-starttime}")

def stockpicker():
    sybls = get_sp500()
    stockpicker_explorer(sybls)
