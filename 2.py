allowed_i = input("Введите разрешенные ID через пробел: ")
allowed_set = set(allowed_i.split())

incoming_i = input("Введите входящие ID через пробел: ")
incoming_list = incoming_i.split()
for id_val in incoming_list: #входящий ID
    if id_val in allowed_set:
        print("OK")
    else:
        print("ADDED")
        allowed_set.add(id_val)