# AI가 만든 빵집 주문 계산기 (콘솔 버전)
prices = {"바게트": 4500, "깜파뉴": 6000, "소금빵": 3000}   # 빵 이름: 가격

def total_price(bread, count):
    return prices[bread] * count        # 가격 × 개수

bread = input("빵 이름(바게트, 깜파뉴, 소금빵): ")
count = int(input("개수: "))

if bread in prices:
    total = total_price(bread, count)
    print(bread, count, "개 =", total, "원")
else:
    print("메뉴에 없는 빵입니다.")
