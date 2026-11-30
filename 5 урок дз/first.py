import math

def sin_taylor(x, terms=10):
    result = 0.0
    for n in range(terms):
        power = 2 * n + 1
        term = ((-1) ** n) * (x ** power) / math.factorial(power)
        result += term
    return result

x = 1.0 
print(sin_taylor(x, terms=8))  # приближение рядом
print(math.sin(x))             # точное значение из библиотеки