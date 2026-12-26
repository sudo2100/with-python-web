from tkinter import *

def increase():
    global count
    count += 1
    label.config(text=str(count))

def decrease():
    global count
    count -= 1
    label.config(text=str(count))

root = Tk()
root.title("Counter")
root.geometry("240x100")

count = 0
label = Label(root, text=str(count))
label.grid(row=0, column=0, columnspan=2, padx=10, pady=10)
Button(root, text="증가", command=increase).grid(row=1, column=0, padx=10, pady=10)
Button(root, text="감소", command=decrease).grid(row=1, column=1, padx=10, pady=10)
root.mainloop()
