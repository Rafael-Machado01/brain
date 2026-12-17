def divisao(n1, n2):
    try:
        return n1 / n2
    except Exception as e:
        print("Divisão Inválida!")
        print(e)
divisao(0,0)