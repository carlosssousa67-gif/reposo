n = int(input("Digite o valor de N: "))
soma = 0

for i in range(1, n + 1):
    soma += i

print(f"A soma de todos os números de 1 a {n} é: {soma}")