from cadastro_clientes.excecoes import ClienteNaoEncontradoError


class RepositorioMemoria:
    """Guarda clientes em um dicionário e gera identificadores sequenciais."""

    def __init__(self):
        self._dados = {}
        self._proximo_id = 1

    def proximo_id(self):
        id_novo = self._proximo_id
        self._proximo_id += 1
        return id_novo

    def salvar(self, cliente):
        self._dados[cliente.id] = cliente
        return cliente

    def buscar(self, id_cliente):
        try:
            return self._dados[id_cliente]
        except KeyError:
            raise ClienteNaoEncontradoError(f"Cliente {id_cliente} não encontrado.")

    def todos(self):
        return list(self._dados.values())

    def excluir(self, id_cliente):
        self.buscar(id_cliente)
        del self._dados[id_cliente]

    def existe_cpf(self, cpf, ignorar_id=None):
        return any(c.cpf == cpf and c.id != ignorar_id for c in self._dados.values())
