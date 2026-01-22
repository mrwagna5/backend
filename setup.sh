#!/bin/bash

ENV_NAME="challenge-venv"

# Verifica se o ambiente virtual já existe
if [ ! -d "$ENV_NAME" ]; then
    echo "Criando ambiente virtual: '$ENV_NAME'..."
    python3 -m venv "$ENV_NAME"
else
    echo "Ambiente virtual '$ENV_NAME' já existe."
fi

# Ativa o ambiente virtual
source "$ENV_NAME/bin/activate"

# Atualiza o pip
pip install --upgrade pip

# Instala as dependências
pip install -r requirements.txt

echo "Ambiente '$ENV_NAME' ativado e dependências instaladas!"
echo "Use 'deactivate' para sair do ambiente virtual."
