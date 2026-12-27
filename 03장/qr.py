import qrcode

data = input("QR 코드로 만들 URL이나 텍스트: ").strip()
img = qrcode.make(data)
img.save("qrcode.png")
print("qrcode.png 저장 완료!")
