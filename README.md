# TaskFlow API

API REST para gerenciamento de tarefas, desenvolvida em Python com FastAPI, SQLAlchemy e MySQL. O projeto demonstra a implementação de operações CRUD, validação de dados, filtros, paginação e testes automatizados.

## Funcionalidades

- Cadastro de tarefas.
- Listagem de tarefas com filtro por status.
- Consulta de tarefa por ID.
- Atualização parcial de tarefas.
- Exclusão de tarefas.
- Validação de dados com Pydantic.
- Paginação de resultados.
- Tratamento global de erros inesperados.
- Registro de erros com logging.
- Testes automatizados com Pytest.

## Tecnologias

- **Python 3.11+**
- **FastAPI** — construção da API REST.
- **SQLAlchemy 2** — ORM e interação com o banco de dados.
- **MySQL** — banco de dados principal.
- **PyMySQL** — driver de conexão com MySQL.
- **Pydantic 2** — validação e estruturação dos dados.
- **Pytest** — testes automatizados.
- **HTTPX** — cliente HTTP utilizado nos testes.

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/TSRichard/taskflow-api.git
cd taskflow-api
```

### 2. Criar e ativar o ambiente virtual

No Windows, utilizando PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar o banco de dados

É necessário ter o MySQL instalado e em execução.

Crie o banco de dados:

```sql
CREATE DATABASE taskflow
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Crie uma cópia do arquivo de configuração:

```powershell
Copy-Item .env.example .env
```

Edite o arquivo `.env` com as credenciais do seu MySQL:

```env
DATABASE_URL=mysql+pymysql://usuario:senha@localhost:3306/taskflow
```

Substitua `usuario` e `senha` pelas credenciais do usuário MySQL que possui acesso ao banco `taskflow`.

**Importante:** não compartilhe nem publique seu arquivo `.env`.

### 5. Executar a aplicação

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

- Aplicação: http://127.0.0.1:8000
- Documentação Swagger: http://127.0.0.1:8000/docs
- Documentação alternativa: http://127.0.0.1:8000/redoc

As tabelas são criadas automaticamente na inicialização da aplicação.

## Endpoints

| Método | Endpoint           | Descrição                       |
| ------ | ------------------ | ------------------------------- |
| GET    | `/health`          | Verifica o funcionamento da API |
| POST   | `/tasks/`          | Cria uma tarefa                 |
| GET    | `/tasks/`          | Lista tarefas                   |
| GET    | `/tasks/{task_id}` | Consulta uma tarefa             |
| PATCH  | `/tasks/{task_id}` | Atualiza uma tarefa             |
| DELETE | `/tasks/{task_id}` | Exclui uma tarefa               |

### Filtros e paginação

A listagem permite filtrar tarefas pelo status:

```http
GET /tasks/?status=pending
GET /tasks/?status=in_progress
GET /tasks/?status=completed
```

Também é possível controlar a paginação:

```http
GET /tasks/?skip=0&limit=10
```

Parâmetros:

- `skip`: quantidade de registros a ignorar (padrão: 0).
- `limit`: quantidade máxima de registros (padrão: 10, máximo: 100).
- `status`: filtro opcional por situação da tarefa.

## Exemplo de cadastro

Requisição:

```json
{
  "title": "Estudar integração Python com MySQL",
  "description": "Testar operações da API com banco de dados",
  "status": "pending"
}
```

A API valida os dados recebidos e retorna a tarefa cadastrada.

## Testes automatizados

Para executar os testes:

```bash
python -m pytest -v
```

Os testes utilizam um banco SQLite temporário e isolado, sem alterar o banco MySQL utilizado pela aplicação.

**Resultado atual:** 11 testes aprovados.

## Estrutura do projeto

```text
taskflow-api/
├── app/
│   ├── routers/
│   │   └── tasks.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── tests/
│   ├── conftest.py
│   └── test_tasks.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Próximas evoluções

- Implementar migrações de banco de dados com Alembic.
- Adicionar autenticação e gerenciamento de usuários.
- Ampliar a cobertura de testes.
- Implementar integração contínua com GitHub Actions.
- Aprimorar o monitoramento e a documentação da API.

---

**Projeto desenvolvido para fins de aprendizado e portfólio**, com foco em desenvolvimento backend utilizando Python.
