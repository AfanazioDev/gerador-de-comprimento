from random import *

executa = True
nomes = ["Martin", "Bob", "Luna", "Mel", "Thor", "Nina"]

print("Serviço de escolha de nome para animais de estimação")
print("-------------------------------------------------")

print("""
Menu
    c = escolher nome
    a = adicionar nome
    d = remover nome
    p = imprimir nomes
    q = sair
""")

while executa == True:
    menuChoice = input("\n> ").lower()

    if menuChoice == 'c':
        if nomes:
            print("Você deve chamar seu animal de estimação de", choice(nomes))
        else:
            print("A lista de nomes está vazia!")

    elif menuChoice == 'a':
        itemToAdd = input("Digite um nome para o animal: ")

        if itemToAdd not in nomes:
            nomes.append(itemToAdd)
            print("Nome adicionado com sucesso!")
        else:
            print("Esse nome já está na lista!")

    elif menuChoice == 'd':
        itemToDelete = input("Digite o nome a ser removido: ")

        if itemToDelete in nomes:
            nomes.remove(itemToDelete)
            print("Nome removido com sucesso!")
        else:
            print("Esse nome não está na lista!")

    elif menuChoice == 'p':
        print(nomes)

    elif menuChoice == 'q':
        executa = False

    else:
        print("Insira uma opção válida!")
