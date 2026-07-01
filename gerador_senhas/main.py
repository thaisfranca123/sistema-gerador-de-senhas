from senhas import (
    gerar_senha_normal,
    gerar_senha_preferencial,
    gerar_senha_retirada,
    mostrar_historico,
    reiniciar_sistema
)

def exibir_menu():
    print("\n" + "=" * 35)
    print("     GERADOR DE SENHAS")
    print("=" * 35)
    print("1 - Gerar senha Normal")
    print("2 - Gerar senha Preferencial")
    print("3 - Gerar senha Retirada")
    print("4 - Ver histórico")
    print("5 - Reiniciar sistema")
    print("0 - Sair")
    print("=" * 35)


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            senha = gerar_senha_normal()
            print(f"\nSenha gerada: {senha}")

        elif opcao == "2":
            senha = gerar_senha_retirada()
            print(f"\nSenha gerada: {senha}")
            
        elif opcao == "3":
            senha = gerar_senha_retirada()
            print(f"nSenha gerada: {senha}")

        elif opcao == "4":
            historico = mostrar_historico()
            
            if not historico:
                print("\nNenhuma senha foi gearda ainda.")
            else:
                print("n\==== HISTÓRICO ====")
                for senha in historico:
                    print(senha)

        elif opcao == "5":
            reiniciar_sistema()
            print("\nSistema reiniciado com sucesso!")

        elif opcao == "0":
            print("Sistema encerrado. Até logo!")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()