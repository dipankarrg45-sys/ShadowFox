#1. Function using format(145, 'o')
def format_number():
    result = format(145, 'o')
    return result

print(format_number())

#2. Area of a circular pond and total water in it
radius = 84
pi = 3.14

area = pi * radius * radius
print("Area of the pond:", area)
water_per_sq_meter = 1.4

total_water = area * water_per_sq_meter
print("Total water in the pond:", int(total_water))

#3. Speed calculation (meters per second)
distance = 490
time_seconds = 7 * 60

speed = distance / time_seconds
print("Speed:", int(speed), "m/s")

