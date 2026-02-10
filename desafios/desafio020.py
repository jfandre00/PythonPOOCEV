class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.jogos_favoritos = []  # lista de jogos favoritos

    def add_favoritos(self, jogo):
        self.jogos_favoritos.append(jogo)
        #Deixar a lista em ordem alfabética
        self.jogos_favoritos.sort()

    def mostrar_ficha(self):
        jogos = ', '.join(self.jogos_favoritos)
        return (f"Gamer: {self.nome} <Nick: {self.nick}>\n"
                f"Jogos Favoritos: {jogos}")
    
# Exemplo de uso
gamer1 = Gamer("Lucas", "Lukinha123")
gamer1.add_favoritos("The Legend of Zelda")
gamer1.add_favoritos("Super Mario Odyssey")
print(gamer1.mostrar_ficha())
