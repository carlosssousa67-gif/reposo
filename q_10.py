inf = int(input("Limite Inferior: "))
sup = int(input("Limite Superior: "))

for i in range(inf, sup + 1):
    if i % 2 != 0:
        print(f"{i} é ímpar")