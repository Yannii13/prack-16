log1_input = input("Введите IP-адреса первого лога через пробел: ")
log2_input = input("Введите IP-адреса второго лога через пробел: ")
log3_input = input("Введите IP-адреса третьего лога через пробел: ")
log1 = set(log1_input.split()) #множ
log2 = set(log2_input.split())
log3 = set(log3_input.split())
in_all_three = log1 & log2 & log3
all_ips = log1 | log2 | log3
result = all_ips - in_all_three #искл
print(' '.join(sorted(result)))