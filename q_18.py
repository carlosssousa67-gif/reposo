def calcular_soma_invertida(n):
    s = 0
    for i in range(1, n + 1):
        s += i / (n - i + 1)
    return s

n = int(input("Digite N: "))
print(f"S = {calcular_soma_invertida(n):.2f}")