"""Funções de validação de dados cadastrais."""

import re


def normalizar_cpf(cpf):    
    return cpf.replace(".", "").replace("-", "")


def _digito_verificador(numeros, quantidade):    
    soma = sum(numeros[i] * (quantidade + 1 - i) for i in range(quantidade))
    resto = (soma * 10) % 11
    return 0 if resto == 10 else resto


def validar_cpf(cpf):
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
    return isinstance(email, str) and bool(_PADRAO_EMAIL.match(email))
