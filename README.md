# Challenge Tech2C

Este é um projeto de **REST API** desenvolvido em **Python** com **FastAPI**.<br/>
Este README fornece instruções para instalar e executar o projeto, além de acessar a docs via **Swagger**.

## Pré-requisitos

- Python >= 3.12.x (recomendado 3.12.4)

## Passos para iniciar o projeto

1. Clone o repositório:

```bash
git clone <https://link-do-repositorio.git>
cd backend
```

2. Setup do Projeto:
> O script irá criar um ambiente virtual e ativar (`challenge-venv`).<br/>
> Instalar todas as dependências do projeto.
```bash
source setup.sh
````

3. Executando a API:
```bash
uvicorn app.main:app --reload --port 8000
````

4. Docs Swagger: http://localhost:8000/docs

## Iniciar o projeto com Docker
```bash
docker build -t backend-image .
docker run -d -p 8000:8000 backend-image
````