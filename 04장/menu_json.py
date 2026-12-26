import json

menu = {"바게트": 4500, "깜파뉴": 6000, "소금빵": 3000}

with open("menu.json", "w", encoding="utf-8") as f:
    json.dump(menu, f, ensure_ascii=False, indent=2)
    
with open("menu.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["소금빵"], type(loaded))
