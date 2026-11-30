'''
equipamento:
    id_produto: int
    marca: str
    modelo: str
    ja_reparado: bool = false
'''

class equipamento:
    def __init__ (self, id_produto, marca, modelo, ja_reparado):
        print("Classe equipamento funcionando!")