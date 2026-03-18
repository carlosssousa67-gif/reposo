a0 = int(input("Digite o valor inicial (A0): "))
limite = int(input("Digite o valor limite: "))
r = int(input("Digite a razão (R): "))

print(f"Valores da PA menores que {limite}:")

for termo in range(a0, limite, r):
    print(termo)