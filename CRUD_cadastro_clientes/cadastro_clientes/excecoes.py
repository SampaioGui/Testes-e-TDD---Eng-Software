"""Exceções do domínio do cadastro de clientes."""


class CadastroError(Exception):
    """Classe base de todos os erros do cadastro."""


class DadosInvalidosError(CadastroError):
    """Levantada quando os dados informados para um cliente são inválidos."""


class ClienteNaoEncontradoError(CadastroError):
    """Levantada quando não existe cliente com o identificador informado."""


class CpfDuplicadoError(CadastroError):
    """Levantada ao tentar cadastrar um CPF que já existe."""
