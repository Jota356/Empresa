operacional = input("Demandara grande esforço da equipe? (s/n)").lower()
financeiro = input("A parte financeira e grande caso o problema se concretire? (s/n)").lower()
marcado = input("O marcado apresenta incerteza? (s/n)").lower()

if operacional == "s" and financeiro == "s" and marcado == "s":
    print("Pense 1000x antes🧠")
elif operacional == "s" and financeiro == "s":
    print("Investir em um setor mais seguro🧨")
elif operacional == "s" and marcado == "s":
    print("Procure coisas mais importates🔍")
elif marcado == "s" and financeiro == "s":
    print("Compra pizza pra equipe. Voce vai precisar🍊")
elif marcado == "s":
    print("Arrisca, vai que da bom🐮")
elif financeiro == "s":
    print("Pega com itau🫡")
elif operacional == "s":
    print("Demite too mundo e troca por estagiarios😊😊")
else:
    print("Ta tudo lindo. Vai na frente🚀🚀")