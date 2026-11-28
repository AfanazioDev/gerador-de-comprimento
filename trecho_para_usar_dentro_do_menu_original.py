hobbies = ["Leitura", "Corrida"]

while True:
    menuChoice = input("Escolha (a/l/d/s): ").strip().lower()

    if menuChoice == "d":
        if not hobbies:
            print("A lista de hobbies está vazia!")
        else:
            itemToDelete = input("Insira o hobby a ser removido: ").strip().lower()
            for i, h in enumerate(hobbies):
                if h.strip().lower() == itemToDelete:
                    hobbies.pop(i)
                    print("Hobby removido com sucesso!")
                    break
            else:
                print("O hobby não está na lista!")
    elif menuChoice == "s":
        break
