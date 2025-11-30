def jogo_adivinha():
    segredo = 5
    tentativas = 0

    print("=== Jogo da Adivinhação ===")

    while True:
        chute = int(input("Adivinhe o número (0–10): "))
        tentativas += 1

        if chute == segredo:
            print(f"Acertou! Você precisou de {tentativas} tentativas.")
            break
        elif chute < segredo:
            print("Muito baixo!")
        else:
            print("Muito alto!")
