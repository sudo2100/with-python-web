money = 20000      # 지갑 속 돈
price = 4500       # 아메리카노 가격
count = 0          # 산 커피 잔 수
while money >= price:      # 돈이 커피값 이상인 동안 반복
    money = money - price
    count = count + 1
print("아메리카노", count, "잔을 살 수 있어요")
print("남은 돈:", money, "원")
if money >= 3000:
    print("쿠키도 살 수 있어요!")
else:
    print("쿠키는 다음에…")
