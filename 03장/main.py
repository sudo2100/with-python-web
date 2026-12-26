import bakery_utils

subtotal = bakery_utils.bread_total(4500, 2) + bakery_utils.bread_total(3000, 3)
print("빵 값:", subtotal, "원")
print("배달비 포함:", bakery_utils.delivery(subtotal), "원")
