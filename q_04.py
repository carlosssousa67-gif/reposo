a0 = int(input("Digite o valor inicial (A0): "))
limite = int(input("Digite o valor limite: "))
r = int(input("Digite a razão (R): "))

termo = a0

print(f"Valores da PG menores que {limite}:")

while termo < limite:
    print(termo)
    termo = termo * r 