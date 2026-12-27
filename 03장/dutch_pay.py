import math

price = 53000
people = 4
each = price / people
print(each)                              # 1인당 원래 금액
print(math.ceil(each / 100) * 100)       # 100원 단위 올림
