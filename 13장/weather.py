import json
from datetime import datetime, timedelta
import requests
import pandas as pd
from urllib.parse import unquote

SERVICE_KEY = "복사한 일반 인증키"          # 공공데이터포털 일반 인증키
URL = "https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtFcst"
SAVE_TO = r"C:\mysite\weather.json"   # 내 웹사이트 폴더
SKY = {"1": "맑음", "3": "구름많음", "4": "흐림"}
PTY = {"0": "", "1": "비", "2": "비/눈", "3": "눈", "5": "빗방울", "6": "빗방울눈날림", "7": "눈날림"}

def get_forecast(base_date, base_time, nx="60", ny="127"):
    params = {
        "serviceKey": unquote(SERVICE_KEY),
        "pageNo": "1", "numOfRows": "60", "dataType": "JSON",
        "base_date": base_date, "base_time": base_time, "nx": nx, "ny": ny,
    }
    res = requests.get(URL, params=params, timeout=10)
    data = res.json()
    if "response" not in data:
        raise RuntimeError(f"오류 응답: {data}")
    return data["response"]["body"]["items"]["item"]

def to_hours(items):
    df = pd.DataFrame(items)
    table = df.pivot(index=["fcstDate", "fcstTime"], columns="category", values="fcstValue")
    hours = []
    for (date, time), row in table.iterrows():
        sky = PTY.get(row["PTY"]) or SKY.get(row["SKY"], "")
        hours.append({"time": time[:2] + ":" + time[2:], "temp": float(row["T1H"]), "sky": sky})
    return hours

if __name__ == "__main__":
    now = datetime.now()
    base = now - timedelta(minutes=45)             # 발표 후 45분쯤부터 받을 수 있음
    base_date = base.strftime("%Y%m%d")            # 예: 20261213
    base_time = base.strftime("%H") + "30"         # 예: 0630 (매시 30분 발표)
    items = get_forecast(base_date, base_time)
    weather = {
        "place": "서울 종로구",
        "updated": now.strftime("%Y-%m-%d %H:%M"),
        "hours": to_hours(items),
    }
    with open(SAVE_TO, "w", encoding="utf-8") as f:
        json.dump(weather, f, ensure_ascii=False, indent=2)
    print("weather.json 저장:", weather["updated"], len(weather["hours"]), "시간")
