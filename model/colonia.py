from model.energia import Energia
from model.modulo import Modulo


class Colonia:
    """Armazena os dados principais."""

    TEMP_INTERNA_MIN = 18
    TEMP_INTERNA_MAX = 24
    TEMP_EXTERNA_MIN = -70
    TEMP_EXTERNA_MAX = -20
    PRESSAO_MIN = 350
    PRESSAO_MAX = 400

    def __init__(self):
        self.nome = "Aurora Siger"
        self.energia = Energia()

        self.temperatura_interna = 22.0
        self.temperatura_externa = -35.0
        self.pressao = 370.0
        self.velocidade_vento = 15.0

        # 1 significa funcionamento normal, 0 significa falha.
        self.equipamentos = {
            "Gerador Solar": 1,
            "Turbina Eolica": 1,
            "Sistema Termico": 1,
            "Comunicacao": 1
        }

        self.sensores = {
            "Sensor Temperatura Interna": 1,
            "Sensor Temperatura Externa": 1,
            "Sensor Pressao": 1,
            "Sensor Vento": 1
        }

        self.modulos = {
            "Habitação": Modulo("Habitação", 1, 35.0, True),
            "Alimentação": Modulo("Alimentação", 2, 25.0, True),
            "Suporte Médico": Modulo("Suporte Médico", 3, 20.0, True),
            "Centro Logístico": Modulo("Centro Logístico", 4, 15.0, False),
            "Laboratório": Modulo("Laboratório", 5, 20.0, False)
        }

        self.alertas = []
        self.modo_economia = False
        self.automacoes_criticas_bloqueadas = False

        self.historico_matriz = []

        self.atualizar_consumo_por_modulos()

    def atualizar_dados_ambientais(self, temp_interna, temp_externa, pressao, vento):
        self.temperatura_interna = temp_interna
        self.temperatura_externa = temp_externa
        self.pressao = pressao
        self.velocidade_vento = vento
        self.energia.atualizar_energia_eolica(vento)

    def atualizar_consumo_por_modulos(self):
        consumo = 0.0
        for modulo in self.modulos.values():
            if modulo.ativo:
                consumo += modulo.consumo
        self.energia.definir_consumo_total(consumo)

    def registrar_historico(self):
        self.historico_matriz.append([
            self.temperatura_interna,
            self.temperatura_externa,
            self.pressao,
            self.velocidade_vento,
            self.energia.calcular_energia_disponivel(),
            self.energia.consumo_total
        ])

    def limpar_alertas(self):
        self.alertas = []

    def adicionar_alerta(self, mensagem):
        self.alertas.append(mensagem)

    def ligar_todos_modulos(self):
        for modulo in self.modulos.values():
            modulo.ligar()
        self.atualizar_consumo_por_modulos()

    def gerar_resumo_operacional(self):
        return {
            "nome": self.nome,
            "temperatura_interna": self.temperatura_interna,
            "temperatura_externa": self.temperatura_externa,
            "pressao": self.pressao,
            "velocidade_vento": self.velocidade_vento,
            "modo_economia": self.modo_economia,
            "automacoes_bloqueadas": self.automacoes_criticas_bloqueadas,
            "alertas": self.alertas,
            "energia": self.energia.gerar_resumo(),
            "equipamentos": self.equipamentos,
            "sensores": self.sensores,
            "modulos": [modulo.gerar_resumo() for modulo in self.modulos.values()],
            "historico": self.historico_matriz
        }
