hobbies = ["andar de bicicleta", "programar", "fazer chá"]

while True:
    menuChoice = input("\nEscolha (a = adicionar, p = listar, s = sair): ").strip().lower()

    if menuChoice == "a":
        itemToAdd = input("Adicione o hobby: ").strip()

        if itemToAdd == "":
            print("Digite um hobby válido!")
        else:
            ja_existe = False
            for h in hobbies:
                if h.strip().lower() == itemToAdd.lower():
                    ja_existe = True
                    break

            if ja_existe:
                print("Esse hobby já está na lista!")
            else:
                hobbies.append(itemToAdd)
                print("Hobby adicionado com sucesso!")

    elif menuChoice == "p":
        print("Hobbies:", hobbies)

    elif menuChoice == "s":
        break

    else:
        print("Opção inválida!")
