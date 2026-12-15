import os
saldo = float(input("Introduza o saldo em conta (R$):\n"))
input("\nTecle enter para continuar. . .")
os.system("cls")

debitos = int(input("Em quantas coisas voce gastou o seu dinheiro?\n"))
input("\nTecle enter para continuar. . .")
os.system("cls")

debito = 0
t_saldo = saldo
lista = {}
for d in range(debitos):
    coisa = input(f"\nNome do gasto {d+1}:\n")
    debito = float(input(f"\n{coisa} - Valor gasto:\n"))
    t_saldo = t_saldo - debito
    input("\nTecle enter para continuar. . .")
    os.system("cls")
    lista[coisa] = debito
    

    print(f"Saldo inicial / Salario:  {saldo:.2f}R$\n")
    
    valores = dict(sorted(lista.items(), key=lambda item: item[1], reverse=True))
    
for ctg, val in valores.items():
    
    print(f"{ctg} = {val:.2f} R$")
    
if saldo < 0:
    print(f"\nVoce esta {(saldo*-1):.2f} R$ endividado!")

elif saldo == 0:
    print("\nVoce esta sem dinheiro!")

else:
    print(f"\nSaldo restante ao final do mes: {t_saldo:.2f}")