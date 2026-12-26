import pandas as pd

df = pd.read_csv("sales.csv")

print(df[(df["빵"] == "소금빵") & (df["개수"] >= 50)])

print(df.isna().sum()) # 열마다 빈 값 개수
print(df[df["개수"].isna()]) # 빈 값이 있는 줄

print(df.duplicated().sum()) # 완전히 같은 줄이 몇 개?

df = df.drop_duplicates() # 중복 줄 지우기

df = df.dropna(subset=["개수"])  # 개수가 빈 줄 지우기

df["개수"] = df["개수"].astype(int) # 실수를 정수로 변환

df["매출"] = df["개수"] * df["단가"]  # 매출열 생성

df["날짜"] = pd.to_datetime(df["날짜"]) # 글자를 날짜로 변환
df["월"] = df["날짜"].dt.month  # 날짜에서 월만 고르기

days = {0: "월", 1: "화", 2: "수", 3: "목", 4: "금", 5: "토", 6: "일"}
df["요일"] = df["날짜"].dt.dayofweek.map(days)  # 요일 번호를 글자로
print(df.shape)
print(df.head(3))

# 빵 별 매출의 합계를 내림차순 정렬
print(df.groupby("빵")["매출"].sum().sort_values(ascending=False))

print(df.groupby("월")["매출"].sum())  # 월별 매출의 합계

order = ["월", "화", "수", "목", "금", "토", "일"]
print(df.groupby("요일")["개수"].mean().reindex(order).round(1))
print(df["매출"].sum())

# csv 파일로 저장
df.to_csv("sales_clean.csv", index=False, encoding="utf-8-sig")
