from tkinter import *

def show():                       # 숫자를 라벨에 표시 (0보다 작으면 빨간색)
    label.config(text=str(count), fg="red" if count < 0 else "black")

def increase():
    global count
    count += 1
    show()

def decrease():
    global count
    count -= 1
    show()

def reset():                      # [초기화]: 0으로 되돌리기
    global count
    count = 0
    show()

root = Tk()
root.title("Counter")
root.geometry("260x100")

count = 0
label = Label(root, text=str(count))
label.grid(row=0, column=0, columnspan=3, padx=10, pady=10)
Button(root, text="증가", command=increase).grid(row=1, column=0, padx=10, pady=10)
Button(root, text="감소", command=decrease).grid(row=1, column=1, padx=10, pady=10)
Button(root, text="초기화", command=reset).grid(row=1, column=2, padx=10, pady=10)
root.mainloop()
