uncorrect = "Введены некоректные данные"

i = float(input("Введите годовую процентную ставку: "))
s = float(input("Введите сумму займа: "))
n = float(input("Введите количество месяцев, на которые взят кредит: "))

def size(i, s, n):
    p = i / 12
    cons = (1 + p)
    result = s * p * cons ** n / cons - 1
    return result

try:
    print(f"Размер ежемесячной выплаты = {size(i, s, n)}")
except ValueError:
    print(uncorrect)