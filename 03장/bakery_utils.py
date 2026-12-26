# bakery_utils.py — 빵집 계산 도구 모음
FREE_DELIVERY = 20000          # 이 금액 이상이면 배달비 무료

def bread_total(price, count):
    return price * count

def delivery(price):
    if price < FREE_DELIVERY:
        return price + 3000
    return price
