import qrcode

url = "https://sudo2100.github.io/mysite/"
img = qrcode.make(url)
img.save("mysite_qr.png")
print("QR 코드를 만들었습니다:", url)
