end_f = int(input("Введите конец числа фибоначи: "))

true = True

list_f = [1, 1]

while true:
    
    count = list_f[-2] + list_f[-1]
    list_f.append(count)
    
    if list_f[-1] > end_f:
        true = False
    
print(list_f) 