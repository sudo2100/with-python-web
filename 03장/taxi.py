def taxi_fare(distance, base_fare=4800, unit_fare=100):
    base_km = 1.6
    unit_m = 131
    if distance <= base_km:
        return base_fare
    extra_m = round((distance - base_km) * 1000)
    count = extra_m // unit_m
    return base_fare + count * unit_fare

print(taxi_fare(1))
print(taxi_fare(5))
print(taxi_fare(5, 5800, 120))
print(taxi_fare(5, 6700, 140))
