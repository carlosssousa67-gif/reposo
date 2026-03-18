def calcular_soma_simples(n):
    s = 0
    for i in range(1, n + 1):
        s += 1 / i
    return s

# Uso:
n = int(input("Digite N: "))
print(f"S = {calcular_soma_simples(n):.2f}")