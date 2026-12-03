#Run "pip install yfinance" in a terminal

import yfinance as yf

stock = yf.Ticker("GOOGL")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("GOOGL Current Price:", current_price)





tickers = ["AME", "BA", "ANT", "NUCL", "STDN", "RHM.DE", "LMT.BA", "BAYN.DE", "BLK", "MITK",]

for i in range (0,10):

    stock = yf.Ticker(tickers[i])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print( tickers[i] + " Current Price:", current_price)

uinput = input("What stock would you like to view? ")

stock = yf.Ticker(uinput)
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print( uinput + " Current Price:", current_price)
