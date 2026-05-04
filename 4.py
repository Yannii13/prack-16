cry_i= input("Введите агентов ЦРУ через пробел: ")
mi6_i = input("Введите агентов МИ-6 через пробел: ")
kgb_i = input("Введите агентов КГБ через пробел: ")

# Создаем множества
cia = set(cry_i.split())
mi6 = set(mi6_i.split())
kgb = set(kgb_i.split())
d_agents = (cia & mi6) - kgb #двойные агенты
print(' '.join(sorted(d_agents, reverse=True)))