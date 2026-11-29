import unittest

from cadastro_clientes.cliente import Cliente
from cadastro_clientes.excecoes import DadosInvalidosError


class TestCliente(unittest.TestCase):
    def test_cria_cliente_com_dados_validos(self):
        c = Cliente(nome="Ana Souza", cpf="529.982.247-25", email="ana@exemplo.com")
        self.assertEqual(c.nome, "Ana Souza")
        self.assertEqual(c.email, "ana@exemplo.com")

    def test_cpf_e_armazenado_somente_com_digitos(self):
        c = Cliente(nome="Ana Souza", cpf="529.982.247-25", email="ana@exemplo.com")
        self.assertEqual(c.cpf, "52998224725")

    def test_nome_e_limpo_de_espacos_nas_pontas(self):
        c = Cliente(nome="  Ana Souza ", cpf="52998224725", email="ana@exemplo.com")
        self.assertEqual(c.nome, "Ana Souza")

    def test_nome_vazio_levanta_erro(self):
        with self.assertRaises(DadosInvalidosError):
            Cliente(nome="   ", cpf="52998224725", email="ana@exemplo.com")

    def test_cpf_invalido_levanta_erro(self):
        with self.assertRaises(DadosInvalidosError):
            Cliente(nome="Ana", cpf="11111111111", email="ana@exemplo.com")

    def test_email_invalido_levanta_erro(self):
        with self.assertRaises(DadosInvalidosError):
            Cliente(nome="Ana", cpf="52998224725", email="ana-sem-arroba")

    def test_novo_cliente_ainda_nao_tem_id(self):
        c = Cliente(nome="Ana", cpf="52998224725", email="ana@exemplo.com")
        self.assertIsNone(c.id)


if __name__ == "__main__":
    unittest.main()
