# Declaração de Classe
class Gafanhoto:
    def __init__(self): # Método Construtor
        # Atributos de Instância
        self.nome = ''
        self.idade = 0

    # Método de Instância
    def aniversario(self):
        self.idade += 1

    def mensagem(self):
        return f'Olá, meu nome é {self.nome}. Sou Gafanhoto(a) e tenho {self.idade} anos.'

# Declaração de Objetos

g1 = Gafanhoto() # Instanciando o Objeto g1
g1.nome = 'Zé'
g1.idade = 5
g1.aniversario() # Chamando o Método aniversario para incrementar a idade
print(g1.mensagem()) # Exibindo a mensagem do objeto g1

g2 = Gafanhoto()
g2.nome = 'Luna'
g2.idade = 21
g2.aniversario()
print(g2.mensagem())




