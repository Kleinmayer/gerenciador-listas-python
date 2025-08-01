def adicionar_nome(nomes):
    add_nome = input("Informe o nome: ")
    if add_nome:
        nomes.append(add_nome)
        print(f"{add_nome} adicionado à lista")
    else:
        print("Nome inválido")

def verificar_nome(nomes):
    nome = input("Informe o nome: ")
    resultado = "Sim" if nome in nomes else "Não"
    print(f"{nome} está na lista?\n{resultado}")

def exibir_lista(nomes):
    print("=====Lista de nomes=====")
    for indice, nome in enumerate(nomes, start=1):
        print(f"{indice}: {nome}")
    print("========================")

                
def remover_nome(nomes):
    remove_nome = input("Informe o nome: ")
    if remove_nome in nomes:
        nomes.remove(remove_nome)
        print(f"{remove_nome} foi removido da lista.\n")
    else:
        print(f"{remove_nome} não está na lista.")


