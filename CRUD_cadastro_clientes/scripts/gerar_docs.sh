#!/usr/bin/env bash
# Gera a documentação HTML do código-fonte em docs/ usando o pydoc (biblioteca padrão).
set -euo pipefail
cd "$(dirname "$0")/.."
rm -f docs/*.html
python3 -m pydoc -w cadastro_clientes
for modulo in cliente excecoes repositorio servico validadores; do
  python3 -m pydoc -w "cadastro_clientes.${modulo}"
done
mv ./*.html docs/
echo "Documentação gerada em docs/ - abra docs/cadastro_clientes.html no navegador."
