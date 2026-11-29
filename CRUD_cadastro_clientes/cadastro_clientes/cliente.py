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
