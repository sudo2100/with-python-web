import pandas as pd

# csv 읽기
df = pd.read_csv("sales.csv")

print(df.head())  
print(df.shape)

# 데이터 정보
df.info()

# 통계 용약
print(df.describe())
