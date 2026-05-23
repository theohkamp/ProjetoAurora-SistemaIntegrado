from model.colonia import Colonia


class Controller:
    """Concentra as regras de decisão do sistema."""

    def __init__(self):
        self.colonia = Colonia()

    def atualizar_ambiente(self, temp_interna, temp_externa, pressao, vento):
        self.colonia.atualizar_dados_ambientais(
            temp_interna,
            temp_externa,
            pressao,
            vento
        )
        self.executar_analise_automatica()

    def atualizar_energia(self, solar, bateria):
        self.colonia.energia.definir_energia_solar(solar)
        self.colonia.energia.definir_bateria(bateria)
        self.executar_analise_automatica()

    def atualizar_equipamento(self, nome, estado):
        if nome in self.colonia.equipamentos:
            self.colonia.equipamentos[nome] = estado
        self.executar_analise_automatica()

    def atualizar_sensor(self, nome, estado):
        if nome in self.colonia.sensores:
            self.colonia.sensores[nome] = estado
        self.executar_analise_automatica()

    def religar_modulos(self):
        self.colonia.ligar_todos_modulos()
        self.executar_analise_automatica()

    def executar_analise_automatica(self):
        """Executa todas as regras obrigatorias do trabalho."""
        self.colonia.limpar_alertas()
        self.colonia.automacoes_criticas_bloqueadas = False
        self.colonia.modo_economia = False

        self._analisar_equipamentos()
        self._analisar_sensores()
        self._analisar_ambiente()
        self._analisar_vento()
        self._analisar_balanco_energetico()

        self.colonia.registrar_historico()

    def _analisar_equipamentos(self):
        for nome, estado in self.colonia.equipamentos.items():
            if estado == 0:
                self.colonia.adicionar_alerta(
                    f"MANUTENÇÃO IMEDIATA: {nome} apresentou falha."
                )

    def _analisar_sensores(self):
        for nome, estado in self.colonia.sensores.items():
            if estado != 1:
                self.colonia.automacoes_criticas_bloqueadas = True
                self.colonia.adicionar_alerta(
                    f"AUTOMAÇÃO BLOQUEADA: {nome} sem integridade."
                )

    def _analisar_ambiente(self):
        if not (Colonia.TEMP_INTERNA_MIN <= self.colonia.temperatura_interna <= Colonia.TEMP_INTERNA_MAX):
            self.colonia.adicionar_alerta(
                "ALERTA TÉRMICO: temperatura interna fora da faixa ideal."
            )

        if not (Colonia.TEMP_EXTERNA_MIN <= self.colonia.temperatura_externa <= Colonia.TEMP_EXTERNA_MAX):
            self.colonia.adicionar_alerta(
                "ALERTA ESTRUTURAL: temperatura externa anômala."
            )

        if not (Colonia.PRESSAO_MIN <= self.colonia.pressao <= Colonia.PRESSAO_MAX):
            self.colonia.adicionar_alerta(
                "INSTABILIDADE: pressão fora da faixa de 350 kPa a 400 kPa."
            )

    def _analisar_vento(self):
        self.colonia.energia.atualizar_energia_eolica(self.colonia.velocidade_vento)

        if self.colonia.energia.turbinas_travadas:
            self.colonia.adicionar_alerta(
                "SEGURANÇA EÓLICA: pás travadas por vento acima de 160 km/h."
            )

    def _analisar_balanco_energetico(self):
        self.colonia.atualizar_consumo_por_modulos()

        energia_disponivel = self.colonia.energia.calcular_energia_disponivel()
        consumo_total = self.colonia.energia.consumo_total

        if energia_disponivel < consumo_total:
            self.colonia.modo_economia = True
            self.colonia.adicionar_alerta(
                "MODO ECONOMIA: energia disponível menor que o consumo."
            )

            if not self.colonia.automacoes_criticas_bloqueadas:
                self._desligar_modulos_nao_essenciais()
            else:
                self.colonia.adicionar_alerta(
                    "DECISÃO LIMITADA: sensores com falha impedem automações críticas."
                )
        elif energia_disponivel > consumo_total:
            excedente = energia_disponivel - consumo_total
            self.colonia.adicionar_alerta(
                f"SUGESTÃO: armazenar {excedente:.1f} kWh de energia excedente nas baterias."
            )

    def _desligar_modulos_nao_essenciais(self):
        """
        Desliga primeiro modulos de menor prioridade operacional.
        Prioridade 5 desliga antes da prioridade 4.
        """
        modulos_ordenados = sorted(
            self.colonia.modulos.values(),
            key=lambda modulo: modulo.prioridade,
            reverse=True
        )

        for modulo in modulos_ordenados:
            if self.colonia.energia.calcular_energia_disponivel() >= self.colonia.energia.consumo_total:
                break

            if modulo.desligar():
                self.colonia.adicionar_alerta(
                    f"ECONOMIA: módulo {modulo.nome} desligado por baixa energia."
                )
                self.colonia.atualizar_consumo_por_modulos()

        if self.colonia.energia.calcular_energia_disponivel() < self.colonia.energia.consumo_total:
            self.colonia.adicionar_alerta(
                "CRÍTICO: apenas sistemas essenciais permanecem ativos."
            )

    def _preparar_cenario_base(self):
        """Restaura uma base estavel para que cada simulacao seja independente."""
        self.colonia.ligar_todos_modulos()
        self.colonia.atualizar_dados_ambientais(22, -35, 370, 15)
        self.colonia.energia.definir_energia_solar(80)
        self.colonia.energia.definir_bateria(80)
        for nome in self.colonia.equipamentos:
            self.colonia.equipamentos[nome] = 1
        for nome in self.colonia.sensores:
            self.colonia.sensores[nome] = 1

    def simular_cenario_normal(self):
        self._preparar_cenario_base()
        self.executar_analise_automatica()

    def simular_cenario_baixa_energia(self):
        self._preparar_cenario_base()
        self.colonia.energia.definir_energia_solar(35)
        self.colonia.energia.definir_bateria(10)
        self.executar_analise_automatica()

    def simular_cenario_falha(self):
        self._preparar_cenario_base()
        self.colonia.equipamentos["Sistema Termico"] = 0
        self.colonia.sensores["Sensor Pressao"] = 0
        self.executar_analise_automatica()

    def simular_cenario_ambiental(self):
        self._preparar_cenario_base()
        self.colonia.atualizar_dados_ambientais(29, -10, 420, 40)
        self.executar_analise_automatica()

    def simular_cenario_vento_extremo(self):
        self._preparar_cenario_base()
        self.colonia.atualizar_dados_ambientais(22, -35, 370, 180)
        self.executar_analise_automatica()

    def obter_resumo(self):
        return self.colonia.gerar_resumo_operacional()
