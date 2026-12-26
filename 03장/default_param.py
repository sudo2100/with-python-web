def power(base, exp=2):          # exp를 생략하면 2(제곱)
    return base ** exp

print(power(3))                  # 3의 2제곱
print(power(2, 3))               # 2의 3제곱

def hello(name, msg="안녕하세요"):
    print(name + "님,", msg)

hello("장그래")  # 기본값 사용
hello("안영이", "반갑습니다")  # 값 전달
