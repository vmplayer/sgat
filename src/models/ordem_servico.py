'''
ordem_servico:
    id_ordem_servico: int
    id_cliente: Cliente.id_cliente
    nome_cliente: Cliente.nome
    valor: float
    problema: str
'''

class ordem_servico:
    def __init__ (self, id_ordem_servico, id_cliente, nome_cliente, valor, problema):
        print("Classe ordem_servico funcionando!")
