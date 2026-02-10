from rich import print
from rich import inspect

class Funcionario:
    # Atributos de classe - todos os objetos da classe compartilham o mesmo valor para esses atributos
    empresa = "Curso em Vídeo"

    def __init__(self, nome, setor, cargo):
        # Atributos de instância
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self) -> str: 
        return f":handshake: Olá, sou [blue]{self.nome}[/blue] e sou {self.cargo} do setor de {self.setor} da empresa {Funcionario.empresa}."


c1 = Funcionario('Maria', 'Administração', 'Diretora')
#print(c1.__dict__) # {'nome': 'Maria', 'setor': 'Administração', 'cargo': 'Diretora'}
#inspect(c1, methods=True) # Vai mostrar a estrutura do objeto, incluindo os atributos e seus valores.
print(c1.apresentacao())

c2 = Funcionario('Pedro', 'TI', 'Programador')
print(c2.apresentacao())

#inspect(Funcionario, all=True)

