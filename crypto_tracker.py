from datetime import datetime
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
import pandas as pd
options = Options()
options.add_argument("--headless")
options = Options()
options.add_argument("--headless")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)
driver.get("https://coinmarketcap.com/")
time.sleep(10)

coins = driver.find_elements(By.XPATH, "//tbody/tr")[:10]

print("Top 10 Cryptocurrencies:")
data = []
for coin in coins:
    columns = coin.text.split("\n")

    if len(columns) > 5:
        change_24h = columns[5]
    else:
        change_24h = "N/A"

    if len(columns) > 4:
        name = columns[1]
        symbol = columns[2]
        price = columns[4]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data.append([timestamp, name, symbol, price, change_24h])
        print(name, symbol, price, change_24h)

df = pd.DataFrame(
    data,
    columns=["Timestamp", "Coin Name", "Symbol", "Price", "24h Change"]
)

df.to_csv("crypto_data.csv", index=False)

print("CSV File Created Successfully")
driver.quit()