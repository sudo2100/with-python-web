import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference

# 1) 판다스로 요약표와 부서별 시트 만들기
df = pd.read_excel("직원명단.xlsx")
summary = df.groupby("부서")["월급"].agg(["count", "sum", "mean"]).reset_index()
summary.columns = ["부서", "인원", "월급합계", "평균월급"]
summary["평균월급"] = summary["평균월급"].astype(int)

with pd.ExcelWriter("직원현황_보고서.xlsx") as writer:
    summary.to_excel(writer, sheet_name="요약", index=False)
    for name, group in df.groupby("부서"):          # 부서 수만큼 반복
        group.to_excel(writer, sheet_name=name, index=False)

# 2) openpyxl로 모든 시트 꾸미기
wb = load_workbook("직원현황_보고서.xlsx")
for ws in wb.worksheets:
    for cell in ws[1]:                               # 제목 행
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="257DE0")
        cell.alignment = Alignment(horizontal="center")
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = 16
        for cell in col[1:]:
            if isinstance(cell.value, int):
                cell.number_format = "#,##0"         # 천 단위 쉼표

# 3) 요약 시트에 합계 행(수식)과 차트 넣기
ws = wb["요약"]
last = ws.max_row
total = last + 1
ws.cell(row=total, column=1, value="합계")
ws.cell(row=total, column=2, value=f"=SUM(B2:B{last})")
ws.cell(row=total, column=3, value=f"=SUM(C2:C{last})")
ws.cell(row=total, column=3).number_format = "#,##0"
for c in range(1, 4):
    ws.cell(row=total, column=c).font = Font(bold=True)

chart = BarChart()
chart.title = "부서별 평균 월급"
chart.y_axis.title = "원"
data = Reference(ws, min_col=4, min_row=1, max_row=last)   # D열 평균월급
cats = Reference(ws, min_col=1, min_row=2, max_row=last)   # A열 부서
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.legend = None                                        # 계열이 하나라 범례 생략
chart.x_axis.delete = False                                # 축 보이기
chart.y_axis.delete = False
ws.add_chart(chart, "F2")

wb.save("직원현황_보고서.xlsx")
print("완성:", wb.sheetnames)
