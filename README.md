# Challenge Tech2C

Este é um projeto de **REST API** desenvolvido em **Python** com **FastAPI**.<br/>
Este README fornece instruções para instalar e executar o projeto, além de acessar a docs via **Swagger**.

## Pré-requisitos

- Python >= 3.12.x (recomendado 3.12.4)
- Docker (opcional)

## Iniciar o projeto com Localhost

1. Clone o repositório:

```bash
git clone <https://link-do-repositorio.git>
cd backend
```

2. Setup do projeto:
> O seguinte script irá criar um ambiente virtual e ativar (`challenge-venv`).<br/>
> Instalar todas as dependências do projeto.

```bash
source setup.sh # executar
````

3. Executar o servidor:
```bash
uvicorn app.main:app --port 8000 --reload
````

## Iniciar o projeto com Docker

1. Criar a imagem Docker do projeto:

```bash
docker build -t backend-image .
````

2. Criar a rede Docker **my-network** e executar o contêiner:
> A rede **my-network** pode ser utilizada para conectar contêineres de forma isolada.

```bash
docker network create my-network

docker run -d --name backend --network my-network -p 8000:8000 backend-image
```

3. Outros comandos:
```bash
docker rmi backend-image # Para remover a imagem

docker stop backend-image # Para parar contêiner

docker rm backend # Para remover contêiner
```

### Após iniciar o projeto:
> Abra Docs Swagger em: http://localhost:8000/docs
