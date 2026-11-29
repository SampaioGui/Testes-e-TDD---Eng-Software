
from dataclasses import dataclass
from typing import Optional

from cadastro_clientes.excecoes import DadosInvalidosError
from cadastro_clientes.validadores import (
    normalizar_cpf,
    validar_cpf,
    validar_email,
)


@dataclass
class Cliente:
    
    nome: str
    cpf: str
    email: str
    id: Optional[int] = None

    def __post_init__(self):
        self.nome = (self.nome or "").strip()
        if not self.nome:
            raise DadosInvalidosError("O nome é obrigatório.")
        if not validar_cpf(self.cpf):
            raise DadosInvalidosError("CPF inválido.")
        self.cpf = normalizar_cpf(self.cpf)
        if not validar_email(self.email):
            raise DadosInvalidosError("E-mail inválido.")
