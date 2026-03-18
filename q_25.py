def eleicao(n):
    votos = {1: 0, 2: 0, 3: 0, "nulo": 0, "branco": 0}

    for i in range(n):
        voto = int(input(f"Voto do eleitor {i+1}: "))
        if voto in [1, 2, 3]:
            votos[voto] += 1
        elif voto == 9:
            votos["nulo"] += 1
        elif voto == 0:
            votos["branco"] += 1

    print(f"\nCandidato 1: {votos[1]} | Candidato 2: {votos[2]} | Candidato 3: {votos[3]}")
    print(f"Nulos: {votos['nulo']} | Brancos: {votos['branco']}")

    # Lógica
    vencedor = max([1, 2, 3], key=lambda k: votos[k])
    print(f"Quem venceu a eleição: Candidato {vencedor}")

n_votos = int(input("Total de eleitores: "))
eleicao(n_votos)