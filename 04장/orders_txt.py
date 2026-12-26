# 쓰기(w: 새로 만들기)
with open("orders.txt", "w", encoding="utf-8") as f:
    f.write("바게트 2개\n")
    f.write("소금빵 3개\n")
    
# 추가(a: 뒤에 붙이기)
with open("orders.txt", "a", encoding="utf-8") as f:
    f.write("깜파뉴 1개\n")

# 읽기(r)
with open("orders.txt", "r", encoding="utf-8") as f:
    print(f.read())

# 한 줄씩 읽어 리스트로 
with open("orders.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f]
print(lines)

try:
    with open("없는파일.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("파일이 존재하지 않습니다.")
