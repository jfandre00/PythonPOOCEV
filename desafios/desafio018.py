class Churrasco:
    def __init__(self, titulo,convidados):
        self.titulo = titulo
        self.convidados = convidados

    def analisar(self):
        CONSUMO_PADRAO = 400  # gramas por pessoa
        PRECO_POR_KG = 82.40  # preço por kg de carne
        total_gramas = CONSUMO_PADRAO * self.convidados
        total_kg = total_gramas / 1000  # converter para kg
        custo_total = total_kg * PRECO_POR_KG
        custo_por_convidado = custo_total / self.convidados

        print (f"{self.titulo}\n"
                f"Convidados: {self.convidados}\n"
                f"Consumo total de carne: {total_kg:.2f} kg\n"
                f"Custo total: R${custo_total:.2f}\n"
                f"Custo por convidado: R${custo_por_convidado:.2f}")
    

# Exemplo de uso
churrasco1 = Churrasco("Churrasco de Aniversário", 15)
churrasco1.analisar()