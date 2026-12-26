from tkinter import *

root = Tk()
root.title("My Window")
root.geometry("260x80")

Button(root, text="왼쪽").pack(side=LEFT, padx=5)      # 왼쪽 끝에 붙이기
Button(root, text="오른쪽").pack(side=RIGHT, padx=5)   # 오른쪽 끝에 붙이기

root.mainloop()
