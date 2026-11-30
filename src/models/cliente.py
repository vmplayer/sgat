'''
cliente:
    id_cliente: int
    nome_usuario: str
    senha: str
    nome: str
    data_nascimento: str
    email: str
    numero_telefone: str
'''

class Cliente:
    def __init__ (
            self,
            id_cliente,
            nome_usuario,
            passw,
            nome,
            data_nasc,
            email,
            telefone
        ):
            self.id_cliente = id_cliente
            self.nome_usuario = nome_usuario
            self.passw = passw
            self.nome = nome
            self.data_nasc = data_nasc
            self.email = email
            self.telefone = telefone

    def mostrar_nome(self):
            return self.nome

    def get_id(self):
           return self.id_cliente