def mostrar_produtos(produtos):
    print("\n=== Produtos Disponíveis ===")
    for codigo, item in produtos.items():
        print(f"{codigo} - {item['nome']} (R${item['preco']})")
    print()


def escolher_produto(produtos):
    while True:
        escolha = input("Escolha o código do produto (ou 'sair'): ").lower()
        if escolha == "sair":
            return None
        if escolha in produtos:
            return escolha
        print("Código inválido! Tente novamente.\n")


def calcular_total(preco, quantidade):
    return preco * quantidade


def pode_pagar(saldo, total):
    return saldo >= total


def simulador_caixa():
    print("=== Simulador de Caixa ===")

    nome = input("Nome do cliente: ")
    saldo = float(input("Saldo disponível: "))

    produtos = {
        "1": {"nome": "Maçã", "preco": 3.0},
        "2": {"nome": "Pão", "preco": 5.0},
        "3": {"nome": "Café", "preco": 8.0},
        "4": {"nome": "Chocolate", "preco": 120.0},
        "5": {"nome": "Suco", "preco": 7.5}
    }

    while saldo > 0:
        mostrar_produtos(produtos)
        codigo = escolher_produto(produtos)

        if codigo is None:
            print("Compra encerrada.")
            break

        quantidade = int(input("Quantidade: "))
        preco = produtos[codigo]["preco"]
        total = calcular_total(preco, quantidade)

        print(f"Total da compra: R${total:.2f}")

        if pode_pagar(saldo, total):
            saldo -= total
            print(f"Pagamento aprovado! Saldo restante: R${saldo:.2f}\n")
        else:
            print("Saldo insuficiente!\n")

        if saldo <= 0:
            print("Você ficou sem saldo! Finalizando compras.\n")

    print(f"Obrigado, {nome}! Saldo final: R${saldo:.2f}")
