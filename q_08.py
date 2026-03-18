n = int(input("Digite o número N: "))
limite_inf = int(input("Digite o Limite Inferior: "))
limite_sup = int(input("Digite o Limite Superior: "))

print(f"Múltiplos de {n} entre {limite_inf} e {limite_sup}:")

for i in range(limite_inf, limite_sup + 1):
    if i % n == 0:
        print(i)