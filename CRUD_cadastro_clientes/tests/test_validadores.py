import unittest

from cadastro_clientes.validadores import validar_cpf, validar_email


class TestValidarCpf(unittest.TestCase):
    def test_cpf_valido_somente_digitos(self):
        self.assertTrue(validar_cpf("52998224725"))

    def test_cpf_valido_com_mascara(self):
        self.assertTrue(validar_cpf("529.982.247-25"))

    def test_cpf_com_tamanho_incorreto_e_invalido(self):
        self.assertFalse(validar_cpf("1234567890"))
        self.assertFalse(validar_cpf("529982247250"))

    def test_cpf_com_letras_e_invalido(self):
        self.assertFalse(validar_cpf("5299822472a"))

    def test_cpf_com_digitos_verificadores_errados_e_invalido(self):
        self.assertFalse(validar_cpf("52998224724"))

    def test_cpf_com_todos_digitos_iguais_e_invalido(self):
        self.assertFalse(validar_cpf("11111111111"))

    def test_cpf_vazio_ou_nao_texto_e_invalido(self):
        self.assertFalse(validar_cpf(""))
        self.assertFalse(validar_cpf(None))


class TestValidarEmail(unittest.TestCase):
    def test_emails_validos(self):
        self.assertTrue(validar_email("ana@exemplo.com"))
        self.assertTrue(validar_email("ana.silva+loja@mail.exemplo.com.br"))

    def test_emails_sem_arroba_ou_dominio_sao_invalidos(self):
        self.assertFalse(validar_email("anaexemplo.com"))
        self.assertFalse(validar_email("ana@"))
        self.assertFalse(validar_email("@exemplo.com"))
        self.assertFalse(validar_email("ana@exemplo"))

    def test_email_com_espaco_e_invalido(self):
        self.assertFalse(validar_email("ana silva@exemplo.com"))

    def test_email_vazio_ou_nao_texto_e_invalido(self):
        self.assertFalse(validar_email(""))
        self.assertFalse(validar_email(None))


if __name__ == "__main__":
    unittest.main()
