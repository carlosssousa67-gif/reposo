def contar_ate_n():
    # Leitura do valor N
    n = int(input("Digite o valor de N: "))
    
    print(f"Exibindo números de 1 até {n}:")
    
    for i in range(1, n + 1):
        print(i)

contar_ate_n()