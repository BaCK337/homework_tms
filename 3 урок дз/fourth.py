word = input("Введите текст: ")

word_2 = word[1:-1]
word_2 = word_2.replace("h", "H")

print(word[0] + word_2 + word[-1])