import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"     # 윈도우 한글 글꼴
plt.rcParams["axes.unicode_minus"] = False        # 마이너스 기호 깨짐 방지

df = pd.read_csv("sales_clean.csv", parse_dates=["날짜"])

# 1) 날짜별 매출 - 꺾은선
daily = df.groupby("날짜")["매출"].sum()
plt.figure(figsize=(9, 4))
plt.plot(daily.index, daily.values, color="#257de0", linewidth=2)
plt.title("날짜별 매출")
plt.xlabel("날짜")
plt.ylabel("매출(원)")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("daily_sales.png", dpi=150)

# 2) 빵별 매출 - 가로 막대
by_bread = df.groupby("빵")["매출"].sum().sort_values()
plt.figure(figsize=(6, 4))
plt.barh(by_bread.index, by_bread.values / 10000, color="#257de0")
plt.title("빵별 매출 (9~11월)")
plt.xlabel("매출(만 원)")
plt.tight_layout()
plt.savefig("bread_sales.png", dpi=150)

# 3) 요일별 평균 판매 개수 - 세로 막대
order = ["월", "화", "수", "목", "금", "토", "일"]
by_day = df.groupby("요일")["개수"].mean().reindex(order)
plt.figure(figsize=(6, 4))
plt.bar(by_day.index, by_day.values, color="#257de0")
plt.title("요일별 평균 판매 개수")
plt.ylabel("개수")
plt.tight_layout()
plt.savefig("weekday_sales.png", dpi=150)
plt.show()
