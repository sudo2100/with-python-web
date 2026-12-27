def taxi_fare(distance, base_fare=4800, unit_fare=100):
    base_km = 1.6                      # 기본 거리(km)
    unit_m = 131                       # 거리 요금이 붙는 단위(m)
    if distance <= base_km:            # 기본 거리 이내면 기본요금만
        return base_fare
    extra_m = round((distance - base_km) * 1000)   # 기본 거리를 넘은 거리(m)
    count = extra_m // unit_m                      # 131m를 몇 번 달렸나
    return base_fare + count * unit_fare

print(taxi_fare(1))              # 주간 1km
print(taxi_fare(5))              # 주간 5km
