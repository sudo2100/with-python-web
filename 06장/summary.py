import pandas as pd

df = pd.read_excel("직원명단.xlsx")

print(df.shape)
print(df[["이름", "부서", "월급"]].head(3))

# 부서별 요약 통계 계산
summary = df.groupby("부서")["월급"].agg(["count", "sum", "mean"]).reset_index()
summary.columns = ["부서", "인원", "월급합계", "평균월급"]  # 컬럼 이름 변경
summary["평균월급"] = summary["평균월급"].astype(int) # 평균월급을 정수형으로 변환
summary = summary.sort_values("월급합계", ascending=False) # 월급합계 기준으로 내림차순 정렬
print(summary)

# 엑셀 파일로 저장
summary.to_excel("부서별요약.xlsx", index=False)
