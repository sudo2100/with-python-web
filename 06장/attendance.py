from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

wb = Workbook() # 새로운 워크북 생성
ws = wb.active  # 활성화된 워크시트 선택
ws.title = "출석부"  # 워크시트 이름 변경
ws["A1"] = "이름"    # 셀 A1에 "이름" 입력
ws["B1"] = "출석일수"
ws.append(["김민준", 5])  # 한 행 추가
ws.append(["이서연", 4])
ws.append(["박지훈", 5])
ws["A5"] = "합계"
ws["B5"] = "=SUM(B2:B4)"  # 엑셀 수식

# 셀 서식 지정
for cell in ws[1]:  # 첫 번째 행의 모든 셀에 대해 반복
    cell.font = Font(bold=True, color="FFFFFF")  # 굵은 흰색 글씨
    cell.fill = PatternFill("solid", fgColor="257DE0") # 파란색 배경
    cell.alignment = Alignment(horizontal="center") # 가운데 정렬
ws.column_dimensions["A"].width = 12  # A열 너비 설정
wb.save("출석부.xlsx")
wb = load_workbook("출석부.xlsx")

# 다시 열어 읽기
ws = wb["출석부"]
print(ws["A2"].value, ws.cell(row=2, column=2).value)
for row in ws.iter_rows(min_row=2, max_row=4, values_only=True):
    print(row)
print("마지막 행 번호:", ws.max_row)
print(ws["B5"].value)
