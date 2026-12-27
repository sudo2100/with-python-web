# 예외 발생: 아래 print 줄 앞의 #을 지우고 실행하면 프로그램이 여기서 멈춥니다.
# print(20 + '20')
# TypeError: unsupported operand type(s) for +: 'int' and 'str'

try:
    # TypeError: unsupported operand type(s) for +: 'int' and 'str'
    print(20 + '20')
except TypeError as e:
    print("자료형 오류가 발생했습니다.", e)
