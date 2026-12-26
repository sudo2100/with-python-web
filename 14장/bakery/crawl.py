import requests
from bs4 import BeautifulSoup

url = "http://127.0.0.1:5000/"            # 13.2~13.4에서 만든 내 서버
res = requests.get(url, timeout=10)
print(res.status_code)

soup = BeautifulSoup(res.text, "html.parser")
print(soup.title.text)

for li in soup.select("li.menu"):
    name = li.select_one(".name").text
    price = int(li.select_one(".price").text.replace("원", ""))
    print(name, price)
