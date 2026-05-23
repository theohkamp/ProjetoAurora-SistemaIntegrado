class Modulo:
    """Representa um módulo operacional da colônia."""

    def __init__(self, nome, prioridade, consumo, essencial=False):
        self.nome = nome
        self.prioridade = prioridade
        self.consumo = consumo
        self.essencial = essencial
        self.ativo = True

    def desligar(self):
        """Desliga somente módulos não essenciais."""
        if not self.essencial:
            self.ativo = False
            return True
        return False

    def ligar(self):
        self.ativo = True

    def gerar_resumo(self):
        return {
            "nome": self.nome,
            "prioridade": self.prioridade,
            "consumo": self.consumo,
            "essencial": self.essencial,
            "ativo": self.ativo
        }
