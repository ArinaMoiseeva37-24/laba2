import math #установка библиотеки

x = float(input("Введите значение аргумента x: ")) #введение данных

if x < -5:
    y = 1
elif -5 <= x < 0:
    y = (-3/5) * x - 2
elif 0 <= x < 2:
    y = -math.sqrt(4 - x**2)
elif 2 <= x < 4:
    y = x - 2
elif 4 <= x < 8:
    y = 2 + math.sqrt(4 - (x - 6)**2)
else: # x >= 8
    y = 2

print(f"X={x:.2f}   Y={y:.2f}")
