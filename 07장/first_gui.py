from tkinter import *                # 가져오기

root = Tk()                          # 기본 창 만들기
root.title("첫 GUI 프로그램")        # 창 제목
root.geometry("300x150")             #  창 크기(너비x높이)

Label(root, text="안녕하세요!").pack()  # 라벨 배치
Button(root, text="확인").pack()     # 버튼 배치

root.mainloop()                      # 창 띄우고 대기
