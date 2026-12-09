expenses = []

def make_list(expenses):
    count = int(input("Введите кол-во товаров: "))
    while len(expenses) < count:
        item = input("Товар: ")
        price = int(input("Цена: "))
        a = {"item": item, "price": price} 
        expenses.append(a)
    return expenses

def get_total(expenses):
    for prices in expenses:
        total += expenses["price"]
    

make_list(expenses)
print(expenses)
print(f"Итого: {get_total(expenses)}")
