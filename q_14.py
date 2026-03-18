n = int(input("Digite o valor de N: "))
resultado = 0
i = 1

while i * i <= n:
    resultado = i * i
    i += 1

print(f"O maior quadrado menor ou igual a {n} é {resultado}")