import funcoes

menu = """
  Selecione uma opção

  1) Adicionar nomes na lista
  2) Verificar nomes na lista
  3) Exibir lista
  4) Remover nome da lista
  5) Sair

>>"""

nomes = []

while True:
    opcao = input(menu)

    if opcao == "1":
        funcoes.adicionar_nome(nomes)

    elif opcao == "2":
        funcoes.verificar_nome(nomes)

    elif opcao == "3":
        funcoes.exibir_lista(nomes)

    elif opcao == "4":
        funcoes.remover_nome(nomes)

    elif opcao == "5":
        print("Saindo ...")
        break
    
    else:
        print("Opção inválida! Tente novamente.")




    