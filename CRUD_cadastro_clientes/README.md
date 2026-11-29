# Cadastro de Clientes (CRUD) com TDD

Pequeno sistema de **cadastro de clientes** em Python, desenvolvido para a disciplina de
Engenharia de Software (UESC) como trabalho sobre **Testes e TDD (Test-Driven Development)**.
Todo o código de produção foi escrito depois de um teste que falhava (ciclo
*Red → Green → Refactor*), e o histórico do Git registra cada etapa.

## Funcionalidades

- **Create**: cadastrar cliente (nome, CPF, e-mail), com ID sequencial
- **Read**: obter cliente por ID e listar todos
- **Update**: atualizar nome, CPF e/ou e-mail (atualização parcial)
- **Delete**: remover cliente
- Validação de **CPF** (dígitos verificadores, com ou sem máscara) e de **e-mail**
- Regras: nome obrigatório, CPF único, IDs nunca reutilizados

## Requisitos

- Python 3.9 ou superior
- Nenhuma dependência externa (usa apenas a biblioteca padrão: `unittest` e `pydoc`)

## Estrutura

```
cadastro_clientes/
  validadores.py   # validar_cpf, validar_email
  excecoes.py      # exceções do domínio
  cliente.py       # entidade Cliente (valida e normaliza os dados)
  repositorio.py   # RepositorioMemoria (armazenamento)
  servico.py       # CadastroClientes (regras de negócio do CRUD)
tests/             # testes unitários (escritos antes do código)
docs/              # documentação HTML do código-fonte (gerada com pydoc)
scripts/gerar_docs.sh
```

## Como executar os testes

```bash
python3 -m unittest discover -v
# ou
make test
```

## Exemplo de uso

```python
from cadastro_clientes.servico import CadastroClientes

cadastro = CadastroClientes()
ana = cadastro.criar("Ana Souza", "529.982.247-25", "ana@exemplo.com")
cadastro.atualizar(ana.id, email="ana.souza@exemplo.com")
print(cadastro.listar())
cadastro.remover(ana.id)
```

## Documentação do código-fonte

A documentação é gerada a partir das *docstrings* (estilo Google) com o `pydoc`.

- **Ver a versão já gerada:** abra `docs/cadastro_clientes.html` no navegador.
- **Regenerar:** `./scripts/gerar_docs.sh` (ou `make docs`).
- **Navegar ao vivo:** `python3 -m pydoc -b` (ou `make serve-docs`) abre um servidor local
  com a documentação de todos os módulos.
- **No terminal:** `python3 -m pydoc cadastro_clientes.servico`

## Como o TDD foi aplicado

Cada funcionalidade seguiu o ciclo, com commits separados:

1. **RED**: escrever o teste e vê-lo falhar (`test(...): [RED]`)
2. **GREEN**: escrever o mínimo de código para passar (`feat(...): [GREEN]`)
3. **REFACTOR**: melhorar o código mantendo os testes verdes (`refactor(...)`)

Veja o histórico com:

```bash
git log --oneline --reverse
```

## Autor

Guilherme Sampaio Borges Santana - Ciência da Computação, UESC
