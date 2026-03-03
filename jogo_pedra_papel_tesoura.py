from random import choice

vitoria_jogador = 0
vitoria_maquina = 0

def jogador():
    esc_jogador = input("escolha pedra papel ou tesoura: ").lower().strip()
    if esc_jogador == "pedra":
        return "pedra"
    elif esc_jogador == "papel":
        return "papel"
    elif esc_jogador == "tesoura":
        return "tesoura"
    else:
        print("resposta invalida, tente novamente:")
        jogador()


def maquina():
    esc_maquina = choice(["pedra", "papel", "tesoura"])
    return esc_maquina


while True:

    print("-"*30)
    esc_jogador = jogador()
    esc_maquina = maquina()
    print("-"*30)

    if (esc_jogador == "pedra") and (esc_maquina == "tesoura") \
        or (esc_jogador == "papel") and (esc_maquina == "pedra") \
            or (esc_jogador == "tesoura") and (esc_maquina == "papel"):
        #Jogador ganha a rodada.
        print(f"Jogador ecolheu {esc_jogador} e a maquina escolheu {esc_maquina} Resultado: Voce ganhou!")
        vitoria_jogador += 1

    elif esc_jogador == esc_maquina:
        print(f"Joagdor escolheu {esc_jogador} e a Maquina escolheu {esc_maquina} Resultado: Empate")
            # Maquina ganha a rodada
    else:
        print(f"Jogador escolheu {esc_jogador} e a maquina escolheu {esc_maquina} Resultado: A maquina ganhou!")
        vitoria_maquina += 1

    print("-"*30)
    print(f"vitorias do jogador: {vitoria_jogador}")
    print(f"vitorias da maquina: {vitoria_maquina}")
    print("-"*30)

    esc_jogador = input("voce quer jogar novamente? ")
    if esc_jogador in ["SIM", "sim", "Sim", "S", "s"]:
        pass
    elif esc_jogador in ["NAO", "nao", "Nao", "N", "n"]:
        break
    else:
        break


