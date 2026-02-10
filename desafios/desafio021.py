class Caneta:
    def __init__(self, cor):
        self.cor = cor
        self.tampa = True  # A caneta começa com a tampa colocada

    def tampar(self):
        self.tampa = True

    def destampar(self):
        self.tampa = False

    def escrever(self):
        if self.tampa:
            return "Não posso escrever, a caneta está tampada."
        else:
            return "Escrevendo... na cor " + self.cor
    
    def quebrar_linha(self):
        print("\n")
    
# Exemplo de uso
caneta1 = Caneta("azul")
print(caneta1.escrever())  # Tentativa de escrever com a tampa colocada
caneta1.destampar()
print(caneta1.escrever())  # Tentativa de escrever com a tampa removida
caneta1.quebrar_linha()
caneta1.tampar()
print(caneta1.escrever())  # Tentativa de escrever novamente com a tampa colocada
caneta2 = Caneta("vermelha")
caneta2.destampar()
print(caneta2.escrever())  # Escrevendo com a caneta vermelha destampada

