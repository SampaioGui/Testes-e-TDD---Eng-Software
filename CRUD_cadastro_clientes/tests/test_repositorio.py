import unittest

from cadastro_clientes.cliente import Cliente
from cadastro_clientes.excecoes import ClienteNaoEncontradoError
from cadastro_clientes.repositorio import RepositorioMemoria


def novo_cliente(repo, nome="Ana", cpf="52998224725"):
    c = Cliente(nome=nome, cpf=cpf, email="x@exemplo.com", id=repo.proximo_id())
    return repo.salvar(c)


class TestRepositorioMemoria(unittest.TestCase):
    def setUp(self):
        self.repo = RepositorioMemoria()

    def test_proximo_id_e_sequencial(self):
        self.assertEqual([self.repo.proximo_id() for _ in range(3)], [1, 2, 3])

    def test_salvar_e_buscar(self):
        c = novo_cliente(self.repo)
        self.assertIs(self.repo.buscar(c.id), c)

    def test_buscar_inexistente_levanta_erro(self):
        with self.assertRaises(ClienteNaoEncontradoError):
            self.repo.buscar(1)

    def test_excluir_inexistente_levanta_erro(self):
        with self.assertRaises(ClienteNaoEncontradoError):
            self.repo.excluir(1)

    def test_existe_cpf_pode_ignorar_um_id(self):
        c = novo_cliente(self.repo)
        self.assertTrue(self.repo.existe_cpf(c.cpf))
        self.assertFalse(self.repo.existe_cpf(c.cpf, ignorar_id=c.id))
        self.assertFalse(self.repo.existe_cpf("39053344705"))


if __name__ == "__main__":
    unittest.main()
