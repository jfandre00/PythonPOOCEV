class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        self.loja = "Loja XYZ"  # Atributo fixo para todos os produtos

    def mostrar_etiqueta(self):
        return f"Produto: {self.nome}, Preço: R${self.preco:.2f}, Loja: {self.loja}"
    
#Exemplo de uso

produto1 = Produto("Camiseta", 49.90)
print(produto1.mostrar_etiqueta())