n = int(input("Quantos números na lista? "))
soma = 0

for i in range(n):
    num = float(input(f"Digite o {i+1}º número: "))
    soma += num

media = soma / n
print(f"Soma: {soma}")
print(f"Média: {media}")