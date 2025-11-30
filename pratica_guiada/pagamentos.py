def verifica_pagamento(forma, valor):
    forma = forma.lower()

    if forma == "cartao" and valor > 20:
        return True
    elif forma == "pix":
        return True
    elif forma == "dinheiro" and valor == 10:
        return True
    return False


def calculadora_pedidos():
    print("=== Calculadora de Pedidos ===")

    for i in range(1, 4):
        print(f"\nPedido {i}:")
        forma = input("Forma de pagamento (cartao/pix/dinheiro): ")
        valor = float(input("Valor: "))

        if verifica_pagamento(forma, valor):
            print("Pagamento ACEITO! ✔")
        else:
            print("Pagamento RECUSADO! ✘")

    print()
