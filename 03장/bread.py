class Bread:
    def __init__(self, name, price):
        self.name = name        # 빵 이름
        self.price = price      # 가격

    def info(self):
        print(f"{self.name}: {self.price}원")

bread1 = Bread("바게트", 4500)
bread2 = Bread("소금빵", 3000)
bread1.info()
bread2.info()
print(bread1.name, bread1.price)
