from pathlib import Path
import sys

import hashlib
import os

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from models.cliente import Cliente
from models.equipamento import Equipamento
from models.ordem_servico import OrdemServico

cliente = Cliente(
    id_cliente = 1,
    nome_usuario = "",
    senha = "",
    nome = "",
    data_nascimento = "",
    email = "",
    numero_telefone = ""
)

os_1 = OrdemServico(
    id_ordem_servico=1,
    id_cliente=cliente.id_cliente,
    nome_cliente=cliente.nome,
    valor=150.0,
    problema="Equipamento não liga",
)

