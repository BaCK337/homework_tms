import math as m

uncorect = "Введены неверные данные!"

r = float(input("Введите радиус орбиты первой планеты (мл. км.): "))
v = float(input("Введите орбитальную скорость первой планеты (км/ч): "))

r_1 = float(input("Введите радиус орбиты второй планеты (мл. км.): "))
v_2 = float(input("Введите орбитальную скорость второй планеты (км/ч): "))


def find_len(r, v):
    result = 2 * r * m.pi / v
    return result

try:
    l_1 = find_len(r, v)
    l_2 = find_len(r_1, v_2)
    if l_1 > l_2:
        print(f"Длина года на первой планете больше чем на второй {l_1}")
    else:
        print(f"Длинна года на второй планете больше чем на первой {l_2}")
except ValueError:
    print(uncorect)