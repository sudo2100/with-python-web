import pandas as pd

df = pd.read_csv("sales.csv")

# 열 고르기(검색)
print(df["빵"].head(3))
print(df[["날짜", "빵", "개수"]].head(3))

# 조건으로 고르기
salt = df[df["빵"] == "소금빵"]
print(len(salt))
big = df[(df["빵"] == "소금빵") & (df["개수"] >= 50)]
print(big)

# 정렬
print(df.sort_values("개수", ascending=False).head(3))

# 그룹별 집계
print(df.groupby("빵")["개수"].sum())

# 기록된 줄 수
print(df["빵"].value_counts())
