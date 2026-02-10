from rich.traceback import install
install() # todo e qualquer erro que acontecer a partir daqui, o rich vai formatar a saída no terminal

def divisao(x, y):
    return x / y

print(divisao(10, 0))