string = input("Введите слова через пробел: ")
list = string.split()
u_words = set(list) #множество для удал дубликатов
print(f"Кол-во: {len(u_words)}")
print(f"Слова: {' '.join(sorted(u_words))}")