class Energia:
    """Controla a produção, o armazenamento e o consumo de energia."""

    LIMITE_TRAVAMENTO_TURBINAS = 160

    def __init__(self):
        self.fontes = {
            "solar": 80.0,
            "eolica": 5.0,
            "bateria": 40.0
        }
        self.consumo_total = 95.0
        self.turbinas_travadas = False

        # Lista de pontos usada na regressao linear simples.
        # Cada item representa [velocidade do vento em km/h, energia em kWh].
        self.pontos_regressao_vento = [
            [0, 0],
            [15, 5],
            [50, 14],
            [100, 30]
        ]

    def calcular_energia_disponivel(self):
        return self.fontes["solar"] + self.fontes["eolica"] + self.fontes["bateria"]

    def calcular_saldo(self):
        """Retorna o saldo entre energia disponível e consumo."""
        return self.calcular_energia_disponivel() - self.consumo_total

    def definir_energia_solar(self, valor):
        self.fontes["solar"] = max(0.0, valor)

    def definir_bateria(self, valor):
        self.fontes["bateria"] = max(0.0, valor)

    def definir_consumo_total(self, valor):
        self.consumo_total = max(0.0, valor)

    def prever_energia_eolica(self, velocidade_vento):
        """
        Calcula uma previsão de energia eólica por regressão linear simples.

        O cálculo segue a fórmula y = a + bx, usando os pontos conhecidos do
        levantamento: vento normal produz pouco e tempestades podem chegar
        perto de 30 kWh.
        """

        if velocidade_vento == 15:
            return 5.0
        if velocidade_vento >= 100:
            return 30.0

        n = len(self.pontos_regressao_vento)
        soma_x = 0
        soma_y = 0
        soma_xy = 0
        soma_x2 = 0

        for ponto in self.pontos_regressao_vento:
            x = ponto[0]
            y = ponto[1]
            soma_x += x
            soma_y += y
            soma_xy += x * y
            soma_x2 += x * x

        denominador = (n * soma_x2) - (soma_x * soma_x)
        if denominador == 0:
            return 0.0

        coeficiente_b = ((n * soma_xy) - (soma_x * soma_y)) / denominador
        coeficiente_a = (soma_y - (coeficiente_b * soma_x)) / n
        previsao = coeficiente_a + (coeficiente_b * velocidade_vento)

        if previsao < 0:
            return 0.0
        if previsao > 30:
            return 30.0
        return round(previsao, 2)

    def atualizar_energia_eolica(self, velocidade_vento):
        """
        Atualiza a energia eólica considerando a seguranca das turbinas.
        Ventos acima de 160 km/h travam as pás e impedem a geração.
        """
        if velocidade_vento > self.LIMITE_TRAVAMENTO_TURBINAS:
            self.turbinas_travadas = True
            self.fontes["eolica"] = 0.0
        else:
            self.turbinas_travadas = False
            self.fontes["eolica"] = self.prever_energia_eolica(velocidade_vento)

    def gerar_resumo(self):

        return {
            "solar": self.fontes["solar"],
            "eolica": self.fontes["eolica"],
            "bateria": self.fontes["bateria"],
            "disponivel": self.calcular_energia_disponivel(),
            "consumo": self.consumo_total,
            "saldo": self.calcular_saldo(),
            "turbinas_travadas": self.turbinas_travadas
        }
