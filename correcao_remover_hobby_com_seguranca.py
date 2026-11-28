hobbies = ["andar de bicicleta", "programar", "fazer chá"]

menuChoice = input("Digite d para remover um hobby: ").lower()

if menuChoice == 'd':
    itemToDelete = input("Insira o hobby a ser removido: ")

    if itemToDelete in hobbies:
        hobbies.remove(itemToDelete)
        print("Hobby removido com sucesso!")
    else:
        print("O hobby não está na lista!")

print("Lista atualizada:", hobbies)
