basic_fare = 4800       # 기본요금
basic_distance = 1600   # 기본거리(미터)
unit_distance = 131     # 추가 요금 기준 거리(미터)
unit_fare = 100         # 추가 요금

distance = float(input("이동거리(km)를 입력하세요: "))
distance_m = distance * 1000        # km를 m로 변환

if distance_m <= basic_distance:
    total_fare = basic_fare
else:
    extra_distance = distance_m - basic_distance
    extra_count = int(extra_distance // unit_distance)
    total_fare = basic_fare + (extra_count * unit_fare)

print(f"이동거리: {distance}km")
print(f"예상 택시요금: {total_fare:,}원")   # :,는 세 자리마다 쉼표
