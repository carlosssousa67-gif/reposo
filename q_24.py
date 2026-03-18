def pesquisa_prefeitura(n):
    soma_salarios = 0
    soma_filhos = 0
    pessoas_ate_1000 = 0

    for _ in range(n):
        salario = float(input("Salário: "))
        filhos = int(input("Número de filhos: "))

        soma_salarios += salario
        soma_filhos += filhos
        
        if salario <= 1000:
            pessoas_ate_1000 += 1

    print(f"\nMédia salarial: R$ {soma_salarios/n:.2f}")
    print(f"Média de filhos: {soma_filhos/n:.1f}")
    print(f"Pessoas com salário até R$ 1000: {(pessoas_ate_1000/n)*100:.1f}%")

n_hab = int(input("Quantidade de habitantes: "))
pesquisa_prefeitura(n_hab)