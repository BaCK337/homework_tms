word = input("Введите строку: ")

len_w = len(word)

print(word[2])
print(word[-2])
print(word[0:5])
print(word[0:len_w - 2])
print(word[0::2])
print(word[1::2])
print(word[::-1])

word_back = word[::-1]

print(word_back[0::2])
print(len_w)