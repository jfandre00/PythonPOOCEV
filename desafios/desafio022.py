class ControleRemoto:
    def __init__(self):
        self.volume = 50
        self.canal = 1
        self.ligado = False

    def ligar_desligar(self):
        if self.ligado:
            self.ligado = False
            print("TV desligada.")
        else:
            self.ligado = True
            print("TV ligada.")

    def aumentar_volume(self):
        if self.ligado:
            if self.volume < 100:
                self.volume += 1
            print(f"Volume aumentado para {self.volume}.")
        else:
            print("A TV está desligada.")

    def diminuir_volume(self):
        if self.ligado:
            if self.volume > 0:
                self.volume -= 1
            print(f"Volume diminuído para {self.volume}.")
        else:
            print("A TV está desligada.")

    def aumentar_canal(self):
        if self.ligado:
            self.canal += 1
            print(f"Canal aumentado para {self.canal}.")
        else:
            print("A TV está desligada.")

    def diminuir_canal(self):
        if self.ligado:
            if self.canal > 1:
                self.canal -= 1
            print(f"Canal diminuído para {self.canal}.")
        else:
            print("A TV está desligada.")

# Exemplo de uso
controle = ControleRemoto()
controle.ligar_desligar()
controle.aumentar_volume()
controle.aumentar_canal()
controle.diminuir_volume()
controle.diminuir_canal()
controle.ligar_desligar()
controle.aumentar_volume()  # Tentativa de aumentar o volume com a TV desligada