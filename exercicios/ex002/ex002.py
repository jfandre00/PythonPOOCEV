# Declaração de Classe
class Gafanhoto:
    """
    Essa classe cria um gafanhoto, que é uma pessoa que tem nome e idade.

    Para criar uma nova pessoa, use
    variavel = Gafanhoto(nome, idade)
    """
    def __init__(self, nome = "", idade = 0): # Método Construtor
        # Atributos de Instância
        self.nome = nome
        self.idade = idade

    # Método de Instância
    def aniversario(self):
        self.idade += 1
    
    def __str__(self): # ToString Method
        return f'Olá, meu nome é {self.nome}. Sou Gafanhoto(a) e tenho {self.idade} anos.'
    
    def __getstate__(self): # Dunder Method Getstate, fazendo um override
        return f"Estado: nome = {self.nome}, idade = {self.idade}"

# Declaração de Objetos
g1 = Gafanhoto("Zé Sardinha", 17) 
g1.aniversario() 
print(g1)
print(g1.__dict__) # Dunder Attribute Dictionary
print(g1.__getstate__()) # Método Dunder Getstate
print(g1.__class__) # Dunder Attribute Class

print(g1.__doc__) # Dunder Attribute Docstring

g2 = Gafanhoto("Luna Lovegood", 21)
print(g2)
print(g2.__getstate__())



