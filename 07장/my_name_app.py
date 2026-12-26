from tkinter import *

root = Tk()
root.title("내 이름의 앱")
root.geometry("320x200")

Label(root, text="홍길동", font=("맑은 고딕", 20)).pack(pady=20)
Button(root, text="닫기", command=root.destroy).pack()   # 누르면 창 닫기

root.mainloop()
