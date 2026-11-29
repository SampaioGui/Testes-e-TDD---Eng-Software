"""Funções de validação de dados cadastrais."""

import re


def normalizar_cpf(cpf):
    """Remove pontos e hífen de um CPF.

    Args:
        cpf: CPF com ou sem máscara.

    Returns:
        Texto apenas com os caracteres restantes (esperam-se 11 dígitos).
    """
    return cpf.replace(".", "").replace("-", "")


def _digito_verificador(numeros, quantidade):
    """Calcula um dígito verificador do CPF.

    Args:
        numeros: Lista de inteiros com os dígitos do CPF.
        quantidade: Quantos dígitos entram no cálculo (9 ou 10).

    Returns:
        O dígito verificador esperado (0 a 9).
    """
    soma = sum(numeros[i] * (quantidade + 1 - i) for i in range(quantidade))
    resto = (soma * 10) % 11
    return 0 if resto == 10 else resto


def validar_cpf(cpf):
    """Verifica se um CPF é válido.

    Aceita o CPF com ou sem máscara (``000.000.000-00``).

    Args:
        cpf: Texto contendo o CPF.

    Returns:
        ``True`` se o CPF for válido, ``False`` caso contrário.
    """
    if not isinstance(cpf, str):
        return False
    digitos = normalizar_cpf(cpf)
    if len(digitos) != 11 or not digitos.isdigit():
        return False
    if digitos == digitos[0] * 11:
        return False

    numeros = [int(d) for d in digitos]
    return all(
        numeros[quantidade] == _digito_verificador(numeros, quantidade)
        for quantidade in (9, 10)
    )


_PADRAO_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validar_email(email):
    """Verifica se um e-mail tem formato válido (``usuario@dominio.ext``).

    Args:
        email: Texto contendo o e-mail.

    Returns:
        ``True`` se o formato for válido, ``False`` caso contrário.
    """
    return isinstance(email, str) and bool(_PADRAO_EMAIL.match(email))
