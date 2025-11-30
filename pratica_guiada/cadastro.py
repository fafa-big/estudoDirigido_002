def pode_entrar(idade):
    return idade >= 18


def cadastro_simples():
    print("=== Cadastro Simples ===")

    while True:
        nome = input("Nome (ou 'sair'): ").strip()

        if nome.lower() == "sair":
            print("Encerrando cadastro...\n")
            break

        idade = int(input("Idade: "))

        if pode_entrar(idade):
            print(f"{nome}, você pode entrar.\n")
        else:
            print(f"{nome}, você NÃO pode entrar.\n")
