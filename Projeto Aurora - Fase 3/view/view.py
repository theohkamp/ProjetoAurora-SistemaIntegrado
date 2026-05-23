class AuroraView:
    """Interface de terminal do sistema."""

    def __init__(self, controller):
        self.controller = controller

    def iniciar(self):
        self.controller.executar_analise_automatica()

        while True:
            self._mostrar_menu()
            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.mostrar_relatorio()
            elif opcao == "2":
                self.atualizar_dados_ambientais()
            elif opcao == "3":
                self.atualizar_dados_energia()
            elif opcao == "4":
                self.atualizar_equipamentos()
            elif opcao == "5":
                self.atualizar_sensores()
            elif opcao == "6":
                self.executar_simulacoes()
            elif opcao == "7":
                self.controller.religar_modulos()
                print("\nMódulos religados e análise reprocessada.")
            elif opcao == "0":
                print("\nSistema encerrado. Colônia Aurora Siger em monitoramento seguro.")
                break
            else:
                print("\nOpção inválida. Tente novamente.")

    def _mostrar_menu(self):
        print("\n" + "=" * 60)
        print(" SISTEMA DE MONITORAMENTO - COLÔNIA AURORA SIGER")
        print("=" * 60)
        print("1 - Exibir relatório operacional")
        print("2 - Atualizar dados ambientais")
        print("3 - Atualizar energia solar e bateria")
        print("4 - Atualizar estado dos equipamentos")
        print("5 - Atualizar integridade dos sensores")
        print("6 - Simular cenários")
        print("7 - Religar todos os módulos")
        print("0 - Sair")

    def ler_float(self, mensagem):
        while True:
            try:
                return float(input(mensagem).replace(",", "."))
            except ValueError:
                print("Valor inválido. Digite um número.")

    def ler_estado_binario(self, mensagem):
        while True:
            valor = input(mensagem).strip()
            if valor in ["0", "1"]:
                return int(valor)
            print("Valor inválido. Digite 1 para funcionando/íntegro ou 0 para falha.")

    def atualizar_dados_ambientais(self):
        print("\n--- Atualização Ambiental ---")
        temp_interna = self.ler_float("Temperatura interna (°C): ")
        temp_externa = self.ler_float("Temperatura externa (°C): ")
        pressao = self.ler_float("Pressão (kPa): ")
        vento = self.ler_float("Velocidade do vento (km/h): ")

        self.controller.atualizar_ambiente(temp_interna, temp_externa, pressao, vento)
        print("\nDados ambientais atualizados.")
        self.mostrar_alertas()

    def atualizar_dados_energia(self):
        print("\n--- Atualização Energética ---")
        solar = self.ler_float("Energia solar gerada (kWh): ")
        bateria = self.ler_float("Energia armazenada em bateria (kWh): ")

        self.controller.atualizar_energia(solar, bateria)
        print("\nDados energéticos atualizados.")
        self.mostrar_alertas()

    def atualizar_equipamentos(self):
        resumo = self.controller.obter_resumo()
        print("\n--- Equipamentos ---")

        for nome, estado in resumo["equipamentos"].items():
            texto_estado = "funcionando" if estado == 1 else "falha"
            print(f"- {nome}: {texto_estado}")

        nome = self._escolher_item(list(resumo["equipamentos"].keys()), "equipamento")
        estado = self.ler_estado_binario("Novo estado (1 funcionando / 0 falha): ")
        self.controller.atualizar_equipamento(nome, estado)
        print("\nEquipamento atualizado.")
        self.mostrar_alertas()

    def atualizar_sensores(self):
        resumo = self.controller.obter_resumo()
        print("\n--- Sensores ---")

        for nome, estado in resumo["sensores"].items():
            texto_estado = "íntegro" if estado == 1 else "falha"
            print(f"- {nome}: {texto_estado}")

        nome = self._escolher_item(list(resumo["sensores"].keys()), "sensor")
        estado = self.ler_estado_binario("Novo estado (1 íntegro / 0 falha): ")
        self.controller.atualizar_sensor(nome, estado)
        print("\nSensor atualizado.")
        self.mostrar_alertas()

    def _escolher_item(self, itens, tipo):
        while True:
            print(f"\nEscolha um {tipo}:")
            for indice, item in enumerate(itens, start=1):
                print(f"{indice} - {item}")

            try:
                escolha = int(input("Número: "))
                if 1 <= escolha <= len(itens):
                    return itens[escolha - 1]
            except ValueError:
                pass

            print("Escolha inválida.")

    def executar_simulacoes(self):
        print("\n--- Simulações ---")
        print("1 - Cenário normal")
        print("2 - Baixa energia")
        print("3 - Falha de equipamento e sensor")
        print("4 - Anomalia ambiental")
        print("5 - Vento extremo")

        opcao = input("Escolha uma simulação: ").strip()
        if opcao == "1":
            self.controller.simular_cenario_normal()
        elif opcao == "2":
            self.controller.simular_cenario_baixa_energia()
        elif opcao == "3":
            self.controller.simular_cenario_falha()
        elif opcao == "4":
            self.controller.simular_cenario_ambiental()
        elif opcao == "5":
            self.controller.simular_cenario_vento_extremo()
        else:
            print("Simulação inválida.")
            return

        print("\nSimulação executada.")
        self.mostrar_relatorio()

    def mostrar_relatorio(self):
        resumo = self.controller.obter_resumo()
        energia = resumo["energia"]

        print("\n" + "=" * 60)
        print(f" RELATÓRIO OPERACIONAL - {resumo['nome'].upper()}")
        print("=" * 60)
        print("\nAMBIENTE")
        print(f"Temperatura interna: {resumo['temperatura_interna']:.1f} °C")
        print(f"Temperatura externa: {resumo['temperatura_externa']:.1f} °C")
        print(f"Pressão: {resumo['pressao']:.1f} kPa")
        print(f"Velocidade do vento: {resumo['velocidade_vento']:.1f} km/h")

        print("\nENERGIA")
        print(f"Solar: {energia['solar']:.1f} kWh")
        print(f"Eólica: {energia['eolica']:.1f} kWh")
        print(f"Bateria: {energia['bateria']:.1f} kWh")
        print(f"Disponível: {energia['disponivel']:.1f} kWh")
        print(f"Consumo: {energia['consumo']:.1f} kWh")
        print(f"Saldo: {energia['saldo']:.1f} kWh")
        print(f"Turbinas travadas: {'sim' if energia['turbinas_travadas'] else 'não'}")

        print("\nMÓDULOS")
        for modulo in resumo["modulos"]:
            status = "ativo" if modulo["ativo"] else "desligado"
            essencial = "essencial" if modulo["essencial"] else "não essencial"
            print(
                f"- {modulo['nome']} | prioridade {modulo['prioridade']} | "
                f"{essencial} | {status} | {modulo['consumo']:.1f} kWh"
            )

        print("\nDECISÃO AUTOMÁTICA")
        print(f"Modo economia: {'ativo' if resumo['modo_economia'] else 'inativo'}")
        bloqueio = "sim" if resumo["automacoes_bloqueadas"] else "não"
        print(f"Automações críticas bloqueadas: {bloqueio}")

        self.mostrar_alertas()

        print("\nHISTÓRICO")
        print(f"Leituras registradas na matriz: {len(resumo['historico'])}")

    def mostrar_alertas(self):
        resumo = self.controller.obter_resumo()

        print("\nALERTAS")
        if not resumo["alertas"]:
            print("- Nenhum alerta no momento.")
            return

        for alerta in resumo["alertas"]:
            print(f"- {alerta}")
