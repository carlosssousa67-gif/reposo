def calcular_folha_pagamento(n):
    for _ in range(n):
        codigo = input("\nCódigo do funcionário: ")
        horas = float(input("Horas trabalhadas: "))
        dependentes = int(input("Número de dependentes: "))

        # Cálculos iniciais
        salario_bruto = (horas * 12) + (dependentes * 40)
        
        # Descontos
        inss = salario_bruto * 0.085
        ir = salario_bruto * 0.05
        salario_liquido = salario_bruto - inss - ir

        print(f"Desc. INSS: R$ {inss:.2f}")
        print(f"Desc. IR: R$ {ir:.2f}")
        print(f"Salário Líquido: R$ {salario_liquido:.2f}")

n_func = int(input("Quantidade de funcionários: "))
calcular_folha_pagamento(n_func)