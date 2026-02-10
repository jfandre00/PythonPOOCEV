class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas
        self.pagina_atual = 1 # todo livro começa na página 1

    def avancar_paginas(self, paginas):
        self.pagina_atual += paginas
        if self.pagina_atual > self.paginas:
            self.pagina_atual = self.paginas
        return print(f"Você avançou para a página {self.pagina_atual} do livro '{self.titulo}'. Você terminou o livro!" if self.pagina_atual == self.paginas else f"Você avançou para a página {self.pagina_atual} do livro '{self.titulo}'.")
    
    # toString
    def __str__(self):
        return f"Livro: {self.titulo}, Total de Páginas: {self.paginas}, Página Atual: {self.pagina_atual}"

#Exemplo de uso
livro1 = Livro("Aprendendo Python", 350)
livro1.avancar_paginas(145)
livro1.avancar_paginas(520)
print(livro1)

