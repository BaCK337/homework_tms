import math as m
n_cash = int(input("Введите стоимость мечты Маши:"))
k_one_day = int(input("Введите кол-во денег которое Маша может откладывать в день: "))


def find_count(n_cash, k_one_day):
    c = 0
    res = m.ceil(n_cash / k_one_day)
    for i in range(1, res):
        if i % 6 == 0:
            c += 1
    result = c + res
    return result

print(find_count(n_cash, k_one_day))

#второй вариант решение

# n_cash = float(input("Введите стоимость мечты Маши:"))
# k_one_day = float(input("Введите кол-во денег которое Маша может откладывать в день: "))


# n_n = m.ceil(n_cash / k_one_day)

# weeks = int(n_n / 6)

# if n_n % 6 == 0:
#     days = n_n + weeks - 1
# else:
#     days = n_n + weeks 
    
# print(days)