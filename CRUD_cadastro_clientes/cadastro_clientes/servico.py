"""Serviço de cadastro de clientes (operações do CRUD)."""

from cadastro_clientes.cliente import Cliente
from cadastro_clientes.excecoes import CpfDuplicadoError
from cadastro_clientes.repositorio import RepositorioMemoria


class CadastroClientes:
    """Regras de negócio do CRUD de clientes.

    Args:
        repositorio: Armazenamento a usar. Por padrão, um
            :class:`RepositorioMemoria` novo.
    """

    def __init__(self, repositorio=None):
        self._repo = repositorio or RepositorioMemoria()

    def criar(self, nome, cpf, email):
        """Cadastra um novo cliente.

        Args:
            nome: Nome completo.
            cpf: CPF válido (com ou sem máscara).
            email: E-mail válido.

        Returns:
            O :class:`Cliente` cadastrado, já com ``id``.

        Raises:
            DadosInvalidosError: Se algum dado for inválido.
            CpfDuplicadoError: Se já existir cliente com o mesmo CPF.
        """
        cliente = Cliente(nome=nome, cpf=cpf, email=email)
        self._garantir_cpf_livre(cliente.cpf)
        cliente.id = self._repo.proximo_id()
        return self._repo.salvar(cliente)

    def obter(self, id_cliente):
        """Busca um cliente pelo identificador.

        Raises:
            ClienteNaoEncontradoError: Se o id não existir.
        """
        return self._repo.buscar(id_cliente)

    def listar(self):
        """Retorna todos os clientes, na ordem de cadastro."""
        return self._repo.todos()

    def atualizar(self, id_cliente, nome=None, cpf=None, email=None):
        """Atualiza os dados de um cliente existente.

        Apenas os argumentos informados (diferentes de ``None``) são alterados.
        Se algum dado novo for inválido, nada é alterado.

        Raises:
            ClienteNaoEncontradoError: Se o id não existir.
            DadosInvalidosError: Se algum dado novo for inválido.
            CpfDuplicadoError: Se o novo CPF pertencer a outro cliente.
        """
        atual = self.obter(id_cliente)
        novo = Cliente(
            nome=atual.nome if nome is None else nome,
            cpf=atual.cpf if cpf is None else cpf,
            email=atual.email if email is None else email,
            id=atual.id,
        )
        self._garantir_cpf_livre(novo.cpf, ignorar_id=novo.id)
        return self._repo.salvar(novo)

    def remover(self, id_cliente):
        """Remove um cliente do cadastro.

        Raises:
            ClienteNaoEncontradoError: Se o id não existir.
        """
        self._repo.excluir(id_cliente)

    def _garantir_cpf_livre(self, cpf, ignorar_id=None):
        if self._repo.existe_cpf(cpf, ignorar_id=ignorar_id):
            raise CpfDuplicadoError(f"CPF {cpf} já cadastrado.")
