import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf
import requests as rq
from bs4 import BeautifulSoup as bs 

# graphing function to plot the graphs of the respective stocks
def make_graph(stock_data, revenue_data, stock):
    stock_data_specific = stock_data[stock_data.Date <= '2021-06-14']
    revenue_data_specific = revenue_data[revenue_data.Date <= '2021-04-30']

    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    # Stock price
    axes[0].plot(pd.to_datetime(stock_data_specific.Date), stock_data_specific.Close.astype("float"), label="Share Price", color="blue")
    axes[0].set_ylabel("Price ($US)")
    axes[0].set_title(f"{stock} - Historical Share Price")

    # Revenue
    axes[1].plot(pd.to_datetime(revenue_data_specific.Date), revenue_data_specific.Revenue.astype("float"), label="Revenue", color="green")
    axes[1].set_ylabel("Revenue ($US Millions)")
    axes[1].set_xlabel("Date")
    axes[1].set_title(f"{stock} - Historical Revenue")

    plt.tight_layout()
    plt.show()

#getting ticker data for TSLA stocks via Yfinance
tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)

#extracting/scrapping data for TSLA stocks via beautifulsoup
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
html_data=rq.get(url).text
soup = bs(html_data, "html.parser")
tesla_revenue = soup.find_all("tbody")[1]
data = []

for row in tesla_revenue.find_all("tr"):
    cols = row.find_all("td")

    date = cols[0].text.strip()
    revenue = cols[1].text.strip()

    # Clean revenue column
    revenue = (
        revenue.replace("$", "").replace(",", "")
        if revenue else None
    )

    data.append([date, revenue])

tesla_revenue = pd.DataFrame(data, columns=["Date", "Revenue"])

tesla_revenue["Date"] = pd.to_datetime(tesla_revenue["Date"])
tesla_revenue["Revenue"] = pd.to_numeric(tesla_revenue["Revenue"], errors="coerce")

tesla_revenue.dropna(inplace=True)

tesla_revenue = tesla_revenue[tesla_revenue['Revenue'] != ""]

print(tesla_revenue.tail(5)) #printing last 5 values of Tesla's revenue table.

#getting ticker data for GME via Yfinance

gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)

#extracting/scrapping GME data using BeautifulSoup

url2="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
html2=rq.get(url2).text
soup2=bs(html2,"html.parser")
gme_revenue = soup.find_all("tbody")[1]

data = []

for row in gme_revenue.find_all("tr"):
    cols = row.find_all("td")

    date = cols[0].text.strip()
    revenue = cols[1].text.strip()

    # Clean revenue column
    revenue = (
        revenue.replace("$", "").replace(",", "")
        if revenue else None
    )

    data.append([date, revenue])

gme_revenue = pd.DataFrame(data, columns=["Date", "Revenue"])

gme_revenue["Date"] = pd.to_datetime(gme_revenue["Date"])
gme_revenue["Revenue"] = pd.to_numeric(gme_revenue["Revenue"], errors="coerce")

gme_revenue.dropna(inplace=True)

gme_revenue = gme_revenue[gme_revenue['Revenue'] != ""]

print(gme_revenue.tail(5)) #printing last 5 entries of the GME revenue table.



# Plotting Tsla graph

make_graph(tesla_data, tesla_revenue, 'tesla')

# Plotting gme graph

make_graph(gme_data, gme_revenue, 'gme')