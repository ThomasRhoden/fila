fila = [] # Cria uma lista(fila) vazia para armazenar os nomes dos clientes
fila_prioritaria = [] # Cria uma lista(fila_prioritaria) vazia para armazenar os nomes dos clientes prioritários


while True: # Loop infinito para exibir o menu e processar as opções do usuário
    print("\n1-Registrar atendimento prioritário\n2-Registrar atendimento\n3-Atender\n4-Ver fila\n0-Sair\n") # Exibe o menu de opções para o usuário
    op = input("Opção: ") # Solicita ao usuário que insira uma opção do menu


    if op == "1": # Se a opção for "1", o programa tentará registrar um novo atendimento prioritário
        if len(fila_prioritaria) < 4: # Verifica se a fila prioritária tem menos de 4 clientes
            fila_prioritaria.append(input("Nome: ")) # Solicita ao usuário que insira o nome do cliente e adiciona à fila prioritária
        else: # Se a fila prioritária estiver cheia (4 clientes), exibe uma mensagem informando que a fila está cheia
            print("Fila prioritária cheia (máx. 4).")
    elif op == "2": # Se a opção for "2", o programa tentará registrar um novo atendimento
        if len(fila) < 4: # Verifica se a fila tem menos de 4 clientes
            fila.append(input("Nome: ")) # Solicita ao usuário que insira o nome do cliente e adiciona à fila
        else: # Se a fila estiver cheia (4 clientes), exibe uma mensagem informando que a fila está cheia
            print("Fila cheia (máx. 4).")
    elif op == "3": # Se a opção for "3", o programa tentará atender o próximo cliente na fila
        if len(fila_prioritaria) > 0: # Verifica se há clientes na fila prioritária
            print("Atendendo:", fila_prioritaria.pop(0)) # Remove e exibe o primeiro cliente da fila prioritária
        elif len(fila) > 0: # Se não houver clientes na fila prioritária, verifica se há clientes na fila normal
            print("Atendendo:", fila.pop(0)) # Remove e exibe o primeiro cliente da fila normal
        else: # Se não houver clientes em nenhuma das filas, exibe uma mensagem informando que não há clientes para atender
            print("Não há clientes para atender.")
    elif op == "4": # Se a opção for "4", o programa exibirá a lista de clientes na fila
        print("Fila prioritária:", fila_prioritaria) # Exibe a lista de clientes na fila prioritária
        print("Fila:", fila) # Exibe a lista de clientes na fila normal
    elif op == "0": # Se a opção for "0", o programa encerrará o loop e sairá do menu
        break