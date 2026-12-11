fila = [] # Cria uma lista(fila) vazia para armazenar os nomes dos clientes

while True: # Loop infinito para exibir o menu e processar as opções do usuário
    print("\n1-Registrar atendimento\n2-Atender\n3-Ver fila\n0-Sair\n") # Exibe o menu de opções para o usuário
    op = input("Opção: ") # Solicita ao usuário que insira uma opção do menu

    if op == "1": # Se a opção for "1", o programa tentará registrar um novo atendimento
        if len(fila) < 4: # Verifica se a fila tem menos de 4 clientes
            fila.append(input("Nome: ")) # Solicita ao usuário que insira o nome do cliente e adiciona à fila
        else: # Se a fila estiver cheia (4 clientes), exibe uma mensagem informando que a fila está cheia
            print("Fila cheia (máx. 4).")
    elif op == "2": # Se a opção for "2", o programa tentará atender o próximo cliente na fila
        if len(fila) > 0: # Verifica se há clientes na fila
            print("Atendendo:", fila[0]) # Exibe o nome do cliente que está sendo atendido (o primeiro da fila)
            fila.pop(0) # Remove o cliente atendido da fila
        else: # Se a fila estiver vazia, exibe uma mensagem informando que não há clientes para atender
            print("Fila vazia.")
    elif op == "3": # Se a opção for "3", o programa exibirá a lista de clientes na fila
        print("Fila:", fila) # Exibe a lista completa de clientes na fila
    elif op == "0": # Se a opção for "0", o programa encerrará o loop e sairá do menu
        break