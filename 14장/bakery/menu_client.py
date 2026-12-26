import requests

res = requests.get("http://127.0.0.1:5000/api/menu", timeout=10)
menu = res.json()                          # JSON → 리스트
for bread in menu:
    print(bread["name"], bread["price"])
