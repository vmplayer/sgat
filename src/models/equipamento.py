'''
equipamento:
    id_produto: int
    marca: str
    modelo: str
    ja_reparado: bool = false
'''

class equipamento:
    def __init__ (
            self,
            id_produto,
            marca,
            modelo,
            ja_reparado
            ):
        self.id_produto = id_produto
        self.marca = marca
        self.modelo = modelo
        self.ja_reparado = ja_reparado
        