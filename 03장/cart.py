class Cart:
    def __init__(self, owner):
        self.owner = owner      # 주문한 사람
        self.items = {}         # 빵 이름: 개수

    def add(self, bread, count=1):
        self.items[bread] = self.items.get(bread, 0) + count

    def remove(self, bread):
        if bread in self.items:
            del self.items[bread]
        else:
            print(f"{bread}은(는) 장바구니에 없습니다.")

    def total(self, prices):
        result = 0
        for bread, count in self.items.items():
            result += prices[bread] * count
        return result

prices = {"바게트": 4500, "깜파뉴": 6000, "소금빵": 3000}
cart1 = Cart("장그래")
cart1.add("바게트")
cart1.add("소금빵", 3)
cart1.add("바게트")
print(cart1.owner, cart1.items)
print(f"합계: {cart1.total(prices)}원")
cart1.remove("깜파뉴")

cart2 = Cart("안영이")
cart2.add("깜파뉴", 2)
print(f"{cart2.owner} {cart2.items} {cart2.total(prices)}원")
