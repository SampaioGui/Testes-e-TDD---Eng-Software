"""Armazenamento em memória dos clientes."""

from cadastro_clientes.excecoes import ClienteNaoEncontradoError


class RepositorioMemoria:
    """Guarda clientes em um dicionário e gera identificadores sequenciais."""

    def __init__(self):
        self._dados = {}
        self._proximo_id = 1

    def proximo_id(self):
        """Reserva e retorna o próximo identificador (nunca é reutilizado)."""
        id_novo = self._proximo_id
        self._proximo_id += 1
        return id_novo

    def salvar(self, cliente):
        """Insere ou substitui um cliente (indexado por ``cliente.id``)."""
        self._dados[cliente.id] = cliente
        return cliente

    def buscar(self, id_cliente):
        """Retorna o cliente ou levanta ``ClienteNaoEncontradoError``."""
        try:
            return self._dados[id_cliente]
        except KeyError:
            raise ClienteNaoEncontradoError(f"Cliente {id_cliente} não encontrado.")

    def todos(self):
        """Retorna todos os clientes na ordem de inserção."""
        return list(self._dados.values())

    def excluir(self, id_cliente):
        """Remove o cliente ou levanta ``ClienteNaoEncontradoError``."""
        self.buscar(id_cliente)
        del self._dados[id_cliente]

    def existe_cpf(self, cpf, ignorar_id=None):
        """Informa se algum cliente (exceto ``ignorar_id``) possui o CPF."""
        return any(c.cpf == cpf and c.id != ignorar_id for c in self._dados.values())
