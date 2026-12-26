prices = {"바게트": 4500, "깜파뉴": 6000, "소금빵": 3000}
bread = input("빵 이름: ")
try:
    count = int(input("개수: "))
    total = prices[bread] * count
    print(bread, count, "개 =", total, "원")
except ValueError:
    print("개수는 숫자로 입력하세요.")
except KeyError:
    print("메뉴에 없는 빵입니다.")
