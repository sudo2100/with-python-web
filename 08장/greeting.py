from tkinter import *

def greet():
    name = entry.get()                          # 입력값 읽기
    result_label.config(text=f"안녕, {name}!")  # 라벨 글자 바꾸기

root = Tk()
root.title("Greeting")
root.geometry("240x100")

entry = Entry(root)
entry.pack(padx=20, pady=10)
Button(root, text="인사하기", command=greet).pack()
result_label = Label(root, text="")             # 결과를 표시할 빈 라벨
result_label.pack(padx=20, pady=10)

root.mainloop()
