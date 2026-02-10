class Funcionario:
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo
        self.empresa = "Curso em Video" # Atributo fixo para todos os funcionários

    def apresentar(self):
        return f"Nome: {self.nome}, Setor: {self.setor}, Cargo: {self.cargo}, Empresa: {self.empresa}"
    

#Exemplo de uso
funcionario1 = Funcionario("Ana Silva", "Recursos Humanos", "Gerente")
print(funcionario1.apresentar())