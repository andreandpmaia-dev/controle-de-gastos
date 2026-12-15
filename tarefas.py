import os
tarefas = {}
execc = True
if 2 == 1+1:
    if 4 == 2+2:
        def menu():
            print("1 - Adicionar tarefa")
            print("2 - Remover Tarefa")
            print("3 - Mostrar tarefas")
            print("4 - Marcar como concluida")
            print("5 - Fechar programa")
            
            global opc
            opc = input("\nEscolha uma opcao:\n")

        def programa(opcao):
            global execc
            execc = True
            match opcao:
                case "1":
                    input("Tecle Enter para continuar. . .")
                    os.system("cls")
                    qtd = int(input("\nIntroduza a quantidade de tarefas voce deseja adicionar:\n"))
                    for i in range(qtd):
                        input("Tecle Enter para continuar. . .")
                        os.system("cls")
                        nome = input("\nIntroduza o nome da tarefa:\n")
                        status = int(input("\nA tarefa esta: \n1 - Concluida\n2 - Pendente\n"))
                        if status == 1:
                            tarefas[nome] = "Concluida"
                            print("\nTarefa adicionada com sucesso.\n")
                            print(f"{nome} - ",end="")
                        elif status == 2:
                            tarefas[nome] = "Pendente"
                            print("\nTarefa adicionada com sucesso.\n")
                            print(f"{nome} - ",end="")
                        else:
                            print("\nValor invalido. Tente novamente.\n")
                            i = i - 1

                        if status == 1:
                            print("Concluida")
                        else:
                            print("Pendente")
                    input("\nTecle enter para continuar. . .")
                    os.system("cls")
                case "2":
                    input("Tecle Enter para continuar. . .")
                    os.system("cls")
                    escolha = {}
                    num = 0
                    for t,s in tarefas.items():
                        num = num + 1
                        print(f"\n{num}: {t} - {s}\n")
                        escolha[num] = t
                        
                    escolhido = int(input("\nEscolha a tarefa para remover: "))
                    chave=escolha[escolhido]
                    
                    print(f"Removendo tarefa {chave}. . .")
                    del tarefas[chave]
                    print("\nTarefa removida com sucesso!\n")
                    input("Tecle Enter para continuar. . .")
                    os.system("cls")
                    
                case "3":
                    input("Tecle Enter para continuar. . .")
                    os.system("cls")
                    for t,s in tarefas.items():
                        print(f"\n{t} - {s}\n")
                    input("Tecle Enter para continuar. . .")
                    os.system("cls")
                case "4":
                    input("\nTecle enter para continuar. . .")
                    os.system("cls")
                    escolha = {}
                    num = 0
                    for t,s in tarefas.items():
                        num = num + 1
                        print(f"\n{num}: {t} - {s}\n")
                        escolha[num] = t
                        
                    escolhido = int(input("Escolha a tarefa para marcar como concluida:\n"))
                    chave = escolha[escolhido]
                    input("\nTecle enter para continuar. . .")
                    os.system("cls")
                    
                    print(f"Definindo tarefa {chave} como concluida. . .")
                    tarefas[chave] = "Concluida"
                    print("\nTarefa foi marcada como concluida com sucesso!\n")
                    input("\nTecle enter para continuar. . .")
                    os.system("cls")
                    
                case "5":
                    os.system("cls")
                    input("Programa encerrado. Pressione enter para sair. . .")
                    execc = False
            

while execc == True:
    menu()
    programa(opc)
