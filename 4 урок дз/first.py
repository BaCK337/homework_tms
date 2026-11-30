import math as m

uncorect = "Введены не корректные данные!"

a = float(input("Введите значение a: "))
b = float(input("Введите значение b: "))
x = float(input("Введите значение x: "))

#решение 
cons = a ** 2 + 4

#func

def corni(a, b):
      result = (a ** 2) / 3 + (cons) / b + m.sqrt(cons) / 4 + m.sqrt(((cons) / 4) ** 3) / 4
      return result
  
def cos_sin(x):
    result =  m.cos(x) + m.sin(x)
    return result

def cbr(x): 
    result = m.cos(x ** 2) ** 2 + m.sin((2 * x - 1) ** 2) ** (1/3) 
    return result

def d(x):
    result = 5 * x + (3 * x) ** 2 * m.sqrt(1 + m.sin(x) ** 2)
    return result

#a
try:
    print(f"y = {corni(a, b)}")
except ValueError:
    print(uncorect)

#b
try:
    print(f"y = {cos_sin(x)}")
except ValueError:
    print(uncorect)
    
#c
try:
    print(f"y = {cbr(x)}")
except ValueError:
    print(uncorect)
    
#d
try:
    print(f"y = {d(x)}")
except ValueError:
    print(uncorect)
