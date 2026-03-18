n = int(input("Quantos termos da sequência? "))
termo = 0

for i in range(1, n + 1):
    termo += i 
    print(termo, end=" ")