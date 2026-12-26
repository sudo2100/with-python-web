from tkinter import *
from tkinter import messagebox
import pandas as pd

SALES = "sales_clean.csv"      # 5장에서 정리한 판매 데이터

def sales_summary():                       # 5장: 판다스로 집계
    df = pd.read_csv(SALES)
    total = df.groupby("빵")["매출"].sum().sort_values(ascending=False)
    lines = [f"{bread}: {money:,}원" for bread, money in total.items()]
    lines.append(f"합계: {total.sum():,}원")
    return "빵별 매출 (2026년 9~11월)\n" + "\n".join(lines)

def make_report():                         # 6장: 엑셀 파일로 저장
    df = pd.read_csv(SALES)
    table = df.pivot_table(index="빵", columns="월", values="매출", aggfunc="sum")
    table.columns = [f"{m}월" for m in table.columns]
    table.to_excel("월별매출.xlsx")
    return "월별매출.xlsx를 만들었습니다.\n\n" + table.to_string()

def weekday_avg():                         # 연습문제 5: 요일별 평균 판매 개수 (5장 예제 5-8)
    df = pd.read_csv(SALES)
    days = ["월", "화", "수", "목", "금", "토", "일"]
    avg = df.groupby("요일")["개수"].mean().round(1).reindex(days)
    lines = [f"{day}요일: {n}개" for day, n in avg.items()]
    return "요일별 평균 판매 개수\n" + "\n".join(lines)

def show(work):                            # 공통: 실행하고 결과를 상자에 표시
    try:
        result = work()
    except FileNotFoundError as e:         # 4장: 예외 처리
        messagebox.showerror("파일 없음", f"{e.filename} 파일을 이 프로그램과 같은 폴더에 두세요.")
        return
    output.delete(1.0, END)
    output.insert(END, result)

def on_sales():
    show(sales_summary)

def on_report():
    show(make_report)

def on_weekday():
    show(weekday_avg)

root = Tk()
root.title("빵집 업무 도우미")
Button(root, text="판매 요약", width=12, command=on_sales).grid(row=0, column=0, padx=5, pady=10)
Button(root, text="엑셀 보고서", width=12, command=on_report).grid(row=0, column=1, padx=5, pady=10)
Button(root, text="요일별 평균", width=12, command=on_weekday).grid(row=0, column=2, padx=5, pady=10)
output = Text(root, width=48, height=12, font=("맑은 고딕", 11))
output.grid(row=1, column=0, columnspan=3, padx=10, pady=(0, 10))
root.mainloop()
