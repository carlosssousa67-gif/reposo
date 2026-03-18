def controle_boiada(n):
    id_gordo = id_magro = 0
    peso_gordo = -1.0       
    peso_magro = 1000000.0

    for _ in range(n):
        identificacao = int(input("ID do boi: "))
        nome = input("Nome do boi: ")
        peso = float(input("Peso (kg): "))

        if peso > peso_gordo:
            peso_gordo = peso
            id_gordo = identificacao
        
        if peso < peso_magro:
            peso_magro = peso
            id_magro = identificacao

    print(f"\nBoi mais gordo: ID {id_gordo}, Peso: {peso_gordo}kg")
    print(f"Boi mais magro: ID {id_magro}, Peso: {peso_magro}kg")

total_bois = int(input("Quantidade de bois no rebanho: "))
controle_boiada(total_bois)