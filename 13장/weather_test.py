import requests
from urllib.parse import unquote

SERVICE_KEY = "복사한 일반 인증키"
URL = "https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtFcst"

params = {
    "serviceKey": unquote(SERVICE_KEY),
    "pageNo": "1",
    "numOfRows": "60",
    "dataType": "JSON",
    "base_date": "20261226",      # 오늘 날짜로 바꾸기
    "base_time": "1630",          # 가장 최근 발표 시각(매시 30분)
    "nx": "60",
    "ny": "127",
}

res = requests.get(URL, params=params, timeout=10)
data = res.json()                                  # JSON → 딕셔너리
items = data["response"]["body"]["items"]["item"]  # 예보 목록

for item in items:
    if item["category"] == "T1H":                  # 기온만 골라 출력
        print(f"{item['fcstTime']} {item['fcstValue']}℃")

# 판다스로 시간별 표 만들기
import pandas as pd

df = pd.DataFrame(items)
table = df.pivot(index="fcstTime", columns="category", values="fcstValue")
print(table[["T1H", "SKY", "PTY", "REH"]])
