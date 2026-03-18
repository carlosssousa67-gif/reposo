n = int(input("Quantos números na lista? "))

maior = float(input("Digite o 1º número: "))

for i in range(2, n + 1):
    num = float(input(f"Digite o {i}º número: "))
    if num > maior:
        maior = num

print(f"O maior número digitado foi: {maior}")