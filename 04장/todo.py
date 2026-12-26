import json
from datetime import date

FILE = "todo.json"

# 1) 저장된 할 일 불러오기 (처음 실행하면 파일이 없음)
try:
    with open(FILE, "r", encoding="utf-8") as f:
        todos = json.load(f)
except FileNotFoundError:
    todos = []

def save():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

while True:
    print("\n[오늘의 할 일]")
    num = 1
    for t in todos:
        print(f"{num}. {t}")
        num += 1
    cmd = input("1 추가 · 2 완료 · 0 끝내기 > ")

    if cmd == "1":
        todos.append(input("할 일: "))
        save()
    elif cmd == "2":
        try:
            n = int(input("완료한 번호: "))
            if n < 1:
                raise IndexError
            done = todos[n - 1]
        except ValueError:
            print("숫자만 입력하세요.")
        except IndexError:
            print("목록에 없는 번호입니다.")
        else:
            del todos[n - 1]
            save()
            # 2) 완료한 일은 날짜와 함께 업무 일지에 쌓기
            with open("done_log.txt", "a", encoding="utf-8") as f:
                f.write(f"{date.today()} {done}\n")
            print(f"'{done}' 완료!")
    elif cmd == "0":
        print("저장했습니다. 수고하셨습니다!")
        break
