menu="""

[c] cutting
[b] bulking
[s] sair

"""

def cutting(kg):
    proteinas=(2.2*kg)
    carboidrato=(4*kg)
    creatina=(0.07* kg)
    agua=(35*kg)/1000

    print(f"você terá que ingerir, cerca de {proteinas} gramas de proteínas por dia")
    print()
    print(f"você terá que ingerir, cerca de {carboidrato} gramas de carboidratos por dia")
    print()
    print(f"você terá que ingerir, cerca de {creatina} gramas de creatina por dia")
    print()
    print("você terá que ingerir, cerca de até 5 gramas de sal por dia")
    print()
    print(f"você terá que beber no minímo, cerca de {agua} litros de água por dia")
    print()
    print("OBS: sugiro que reduza a quantidade de carboitratos gradativamente até chegar ao objetivo para facilitar a adaptação")
def bulking(kg):
    proteinas=(2.0*kg)
    carboidrato=(7*kg)
    creatina=(0.07* kg)
    agua=(35*kg)/1000

    print(f"você terá que ingerir, cerca de {proteinas} gramas de proteínas por dia")
    print()
    print(f"você terá que ingerir, cerca de {carboidrato} gramas de carboidratos por dia")
    print()
    print(f"você terá que ingerir, cerca de {creatina} gramas de creatina por dia")
    print()
    print("você terá que ingerir, cerca de até 5 gramas de sal por dia")
    print()
    print(f"você terá que beber no minímo, cerca de {agua} litros de água por dia")
while True:
    dieta=input(menu)
    print()
    if dieta == "c":
        peso=int(input("digite seu peso corporal em quilos: "))
        print()
        print(cutting(peso))

    elif dieta == "b":
        peso=int(input("digite seu peso corporal em quilos: "))
        print()
        print(bulking(peso))

    elif dieta == "s":
        print("saindo...")
        break

    else:
        print("operação invalida, por favor selecione novamente a operação desejada")





    

    