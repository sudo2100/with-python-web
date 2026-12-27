bread = int(input("빵의 개수: "))
people = int(input("사람 수: "))
print(f"한 사람당 {bread // people}개")
print(f"남는 빵 {bread % people}개")
