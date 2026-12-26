import csv

orders = [
    ["날짜", "빵", "개수", "금액"],
    ["2026-12-13", "바게트", 2, 9000],
    ["2026-12-13", "소금빵", 3, 9000],
    ["2026-12-14", "깜파뉴", 1, 6000],
]

# 쓰기
with open("orders.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerows(orders)
    
# 읽기 
total = 0
with open("orders.csv", "r", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    next(reader)                 # 첫 줄(제목) 건너뛰기
    for row in reader:
        print(row)
        total += int(row[3])
print("매출 합계:", total, "원")
