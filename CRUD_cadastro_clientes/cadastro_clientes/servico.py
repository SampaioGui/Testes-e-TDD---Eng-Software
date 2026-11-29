from cadastro_clientes.cliente import Cliente
from cadastro_clientes.excecoes import CpfDuplicadoError
from cadastro_clientes.repositorio import RepositorioMemoria


class CadastroClientes:
 
    def __init__(self, repositorio=None):
        self._repo = repositorio or RepositorioMemoria()

    def criar(self, nome, cpf, email):    
        cliente = Cliente(nome=nome, cpf=cpf, email=email)
        self._garantir_cpf_livre(cliente.cpf)
        cliente.id = self._repo.proximo_id()
        return self._repo.salvar(cliente)

    def obter(self, id_cliente):        
        return self._repo.buscar(id_cliente)

    def listar(self):
        return self._repo.todos()

    def atualizar(self, id_cliente, nome=None, cpf=None, email=None):
        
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
        self._repo.excluir(id_cliente)

    def _garantir_cpf_livre(self, cpf, ignorar_id=None):
        if self._repo.existe_cpf(cpf, ignorar_id=ignorar_id):
            raise CpfDuplicadoError(f"CPF {cpf} já cadastrado.")
