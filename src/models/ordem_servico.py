'''
ordem_servico:
    id_ordem_servico: int
    id_cliente: Cliente.id_cliente
    nome_cliente: Cliente.nome
    valor: float
    problema: str
    situacao: str
'''
from .cliente import Cliente

class OrdemServico:
    def __init__(
        self,
        id_ordem_servico,
        id_cliente,
        nome_cliente,
        valor,
        problema,
        situacao = "Pendente",
    ) -> None:
        self.id_ordem_servico = id_ordem_servico
        self.id_cliente = id_cliente
        self.nome_cliente = nome_cliente
        self.valor = valor
        self.problema = problema
        self.situacao = situacao

    def alterar_situacao(self, nova_situacao):
        self.situacao = nova_situacao

    def exibir_informacoes(self):
        return (
            f"OS #{self.id_ordem_servico:03d} | Cliente: {self.nome_cliente} "
            f"(ID {self.id_cliente}) | Situação: {self.situacao} | "
            f"Valor: R$ {self.valor:.2f} | Problema: {self.problema}"
        )
