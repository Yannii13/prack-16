server_a_i= input("Введите файлы сервера A через пробел: ")
server_a = set(server_a_i.split())
server_b_i = input("Введите файлы сервера B через пробел: ")
server_b = set(server_b_i.split())
com_files = server_a & server_b
lost_files = server_a - server_b #потерян файлы
print(f"Общие: {' '.join(sorted(com_files))}")
print(f"Потерянные: {' '.join(sorted(lost_files))}")