from tkinter import *

def greet():
    name = name_entry.get()
    try:
        age = int(age_entry.get())                  # 숫자가 아니면 ValueError
        result_label.config(text=f"{name}님은 내년에 {age + 1}살입니다.")
    except ValueError:
        result_label.config(text="나이는 숫자로 입력하세요.")

root = Tk()
root.title("Greeting")
Label(root, text="이름").grid(row=0, column=0, padx=10, pady=5, sticky=W)
name_entry = Entry(root)
name_entry.grid(row=0, column=1, padx=10, pady=5)
Label(root, text="나이").grid(row=1, column=0, padx=10, pady=5, sticky=W)
age_entry = Entry(root)
age_entry.grid(row=1, column=1, padx=10, pady=5)
Button(root, text="인사하기", command=greet).grid(row=2, column=0, columnspan=2, pady=5)
result_label = Label(root, text="")
result_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)
root.mainloop()
