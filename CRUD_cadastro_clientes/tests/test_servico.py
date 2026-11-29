import unittest

from cadastro_clientes.excecoes import (
    ClienteNaoEncontradoError,
    CpfDuplicadoError,
    DadosInvalidosError,
)
from cadastro_clientes.servico import CadastroClientes

CPF_ANA = "529.982.247-25"
CPF_BRUNO = "111.444.777-35"


class TestCriarELer(unittest.TestCase):
    def setUp(self):
        self.cadastro = CadastroClientes()

    def test_criar_atribui_id_e_retorna_cliente(self):
        c = self.cadastro.criar("Ana", CPF_ANA, "ana@exemplo.com")
        self.assertEqual(c.id, 1)
        self.assertEqual(c.nome, "Ana")

    def test_ids_sao_sequenciais(self):
        a = self.cadastro.criar("Ana", CPF_ANA, "ana@exemplo.com")
        b = self.cadastro.criar("Bruno", CPF_BRUNO, "bruno@exemplo.com")
        self.assertEqual((a.id, b.id), (1, 2))

    def test_criar_com_dados_invalidos_levanta_erro(self):
        with self.assertRaises(DadosInvalidosError):
            self.cadastro.criar("Ana", "123", "ana@exemplo.com")

    def test_criar_com_cpf_duplicado_levanta_erro(self):
        self.cadastro.criar("Ana", CPF_ANA, "ana@exemplo.com")
        with self.assertRaises(CpfDuplicadoError):
            self.cadastro.criar("Outra Ana", "52998224725", "outra@exemplo.com")

    def test_obter_por_id(self):
        criado = self.cadastro.criar("Ana", CPF_ANA, "ana@exemplo.com")
        self.assertEqual(self.cadastro.obter(criado.id), criado)

    def test_obter_inexistente_levanta_erro(self):
        with self.assertRaises(ClienteNaoEncontradoError):
            self.cadastro.obter(99)

    def test_listar_retorna_todos_em_ordem_de_cadastro(self):
        self.assertEqual(self.cadastro.listar(), [])
        a = self.cadastro.criar("Ana", CPF_ANA, "ana@exemplo.com")
        b = self.cadastro.criar("Bruno", CPF_BRUNO, "bruno@exemplo.com")
        self.assertEqual(self.cadastro.listar(), [a, b])


class TestAtualizarERemover(unittest.TestCase):
    def setUp(self):
        self.cadastro = CadastroClientes()
        self.ana = self.cadastro.criar("Ana", CPF_ANA, "ana@exemplo.com")
        self.bruno = self.cadastro.criar("Bruno", CPF_BRUNO, "bruno@exemplo.com")

    def test_atualizar_altera_dados_mantendo_id(self):
        atualizado = self.cadastro.atualizar(
            self.ana.id, nome="Ana Souza", email="ana.souza@exemplo.com"
        )
        self.assertEqual(atualizado.id, self.ana.id)
        self.assertEqual(self.cadastro.obter(self.ana.id).nome, "Ana Souza")
        self.assertEqual(self.cadastro.obter(self.ana.id).email, "ana.souza@exemplo.com")

    def test_atualizar_so_o_que_foi_informado(self):
        self.cadastro.atualizar(self.ana.id, nome="Ana Souza")
        self.assertEqual(self.cadastro.obter(self.ana.id).cpf, "52998224725")

    def test_atualizar_com_dado_invalido_levanta_erro_e_nao_altera(self):
        with self.assertRaises(DadosInvalidosError):
            self.cadastro.atualizar(self.ana.id, email="invalido")
        self.assertEqual(self.cadastro.obter(self.ana.id).email, "ana@exemplo.com")

    def test_atualizar_cpf_para_um_ja_existente_levanta_erro(self):
        with self.assertRaises(CpfDuplicadoError):
            self.cadastro.atualizar(self.ana.id, cpf=CPF_BRUNO)

    def test_atualizar_mantendo_o_proprio_cpf_e_permitido(self):
        self.cadastro.atualizar(self.ana.id, cpf=CPF_ANA, nome="Ana S.")
        self.assertEqual(self.cadastro.obter(self.ana.id).nome, "Ana S.")

    def test_atualizar_inexistente_levanta_erro(self):
        with self.assertRaises(ClienteNaoEncontradoError):
            self.cadastro.atualizar(99, nome="Fulano")

    def test_remover_exclui_o_cliente(self):
        self.cadastro.remover(self.ana.id)
        self.assertEqual(self.cadastro.listar(), [self.bruno])
        with self.assertRaises(ClienteNaoEncontradoError):
            self.cadastro.obter(self.ana.id)

    def test_remover_inexistente_levanta_erro(self):
        with self.assertRaises(ClienteNaoEncontradoError):
            self.cadastro.remover(99)

    def test_id_de_cliente_removido_nao_e_reutilizado(self):
        self.cadastro.remover(self.bruno.id)
        novo = self.cadastro.criar("Carla", "390.533.447-05", "carla@exemplo.com")
        self.assertEqual(novo.id, 3)


if __name__ == "__main__":
    unittest.main()
