"""Entidade Cliente."""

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
    """Representa um cliente do cadastro.

    Os dados são validados e normalizados na criação: o nome perde espaços
    nas pontas e o CPF é guardado somente com dígitos.

    Attributes:
        nome: Nome completo (não pode ser vazio).
        cpf: CPF válido, com ou sem máscara.
        email: E-mail em formato válido.
        id: Identificador atribuído pelo repositório (``None`` até salvar).

    Raises:
        DadosInvalidosError: Se nome, CPF ou e-mail forem inválidos.
    """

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
