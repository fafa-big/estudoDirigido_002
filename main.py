from pratica_guiada.jogo_da_adivinhacao import jogo_adivinha
from pratica_guiada.cadastro import cadastro_simples
from pratica_guiada.pagamentos import calculadora_pedidos
from caixa import simulador_caixa


def menu():
    print("\n=== MENU PRINCIPAL ===")
    print("1 - Jogo da Adivinhação")
    print("2 - Cadastro Simples")
    print("3 - Calculadora de Pedidos")
    print("4 - Simulador de Caixa")
    print("5 - Sair")


def main():
    try:
        while True:
            menu()
            op = input("Escolha uma opção: ").strip().lower()

            # aceita várias formas: "5", "sair", "q", "exit"
            if op in ("5", "sair", "q", "exit"):
                print("Saindo... Até mais!")
                break
            elif op == "1" or op == "jogo":
                jogo_adivinha()
            elif op == "2" or op == "cadastro":
                cadastro_simples()
            elif op == "3" or op == "pedidos":
                calculadora_pedidos()
            elif op == "4" or op == "caixa":
                simulador_caixa()
            else:
                print("Opção inválida! Tente novamente.")
    except KeyboardInterrupt:
        print("\nPrograma encerrado pelo usuário (KeyboardInterrupt).")
    except Exception as e:
        print(f"\nOcorreu um erro: {e}")
        print("Voltando ao menu...")


if __name__ == "__main__":
    main()
