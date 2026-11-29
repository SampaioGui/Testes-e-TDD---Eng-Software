"""Exceções do domínio do cadastro de clientes."""


class CadastroError(Exception):
    


class DadosInvalidosError(CadastroError):


class ClienteNaoEncontradoError(CadastroError):


class CpfDuplicadoError(CadastroError):
