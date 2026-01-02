
from datetime import datetime
def controle_de_gastos():
    data=datetime.now()
    print("controle de gastos da data de :",data.strftime("%D"))
    print()
    capital=float(input("digite seu capital mensal: R$"))
    print()
    boletos=float(input("digite a soma dos seus boletos(contando a de energia,água,internet e etc): R$"))
    print()
    if capital>boletos:
        casos_especias=int(input("digite o gasto que você tem com alimentação: R$"))
        print()
        montante=capital-boletos-casos_especias
        print(f"seu capital resatante se baseia em:{montante}")
        print()
        print("pronto,agora dividiremos o seu dinhero em alimentação,lazer,investimento e reserva de emergencia:")
        print()
        lazer=(montante/100)*30
        investimento=(montante/100)*40
        reser_emergencia=(montante/100)*30
        print(f"2-seus gastos com lazer seram no maximo R${lazer}")
        print()
        print(f"3-seus gastos com investimento seram no maximo R${investimento}")
        print()
        print(f"4-sua reserva de emergencia será de R${reser_emergencia}")
        print()
    else:
        print("VOCÊ ESTÁ FALIDO!!!")
controle_de_gastos()