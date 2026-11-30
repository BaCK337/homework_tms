num = int(input("Введите число: "))

fir_num = (num // 100)
sec_num = ((num % 100) // 10)
thir_num = (num % 10)

print(f"Сумма отдельных чисел = {fir_num + sec_num + thir_num}")