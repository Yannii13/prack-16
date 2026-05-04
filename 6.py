dept1_input = input("Введите ID первого отдела через пробел: ")
dept2_input = input("Введите ID второго отдела через пробел: ")
dept3_input = input("Введите ID третьего отдела через пробел: ")
d1 = set(dept1_input.split()) #множ
d2 = set(dept2_input.split())
d3 = set(dept3_input.split())
present = d1 | d2 | d3
all_ids = set(str(i) for i in range(11)) #0 до 10
ghosts = all_ids - present #призрак
print(' '.join(sorted(ghosts)))