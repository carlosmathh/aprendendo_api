#  API de Tarefas com Autenticação (FastAPI)

Este projeto é uma API desenvolvida com FastAPI com o objetivo de simular um backend real, evoluindo desde um CRUD simples até um sistema com autenticação, autorização e controle de acesso por usuário.

A ideia principal foi aprender na prática como estruturar uma API moderna e entender os problemas reais que surgem durante o desenvolvimento.

---

##  Funcionalidades

- CRUD de tarefas
- Autenticação com JWT
- Sistema multiusuário
- Controle de acesso por roles (user / admin)
- Proteção de rotas
- Validação de dados
- Tratamento de erros com exceções customizadas

---

##  Conceitos aplicados

- Arquitetura em camadas (routes, services, schemas, dependencies)
- Separação de responsabilidades
- Autenticação vs autorização
- Role-Based Access Control (RBAC)
- Manipulação de tokens JWT
- Uso de variáveis de ambiente (.env)
- Tratamento global de exceções
- Validação de dados no backend

---

##  Estrutura do projeto

    app/

    ├── 📁 core/          # Configurações globais (JWT, Env Vars, Segurança)

    ├── 📁 db/            # Conexão e persistência (Fake DB / Migrations)

    ├── 📁 dependencies/  # Injeção de dependências (Auth, Permissions)

    ├── 📁 routes/        # Camada de entrada (HTTP / Controllers)

    ├── 📁 schemas/       # Contratos de dados e validação (Pydantic Models)

    ├── 📁 services/      # Core Business Logic (Regras de negócio)

    └── 📄 main.py        # Ponto de entrada e tratamento global de exceções


---

##  Autenticação

A API utiliza JWT para autenticação.

O token contém:

- `sub`: id do usuário
- `role`: tipo de usuário (user ou admin)
- `exp`: tempo de expiração

As rotas protegidas utilizam o token via header:


Authorization: Bearer <token>

---

##  Regras de acesso

### Usuário comum (`user`)

- Pode criar tarefas
- Pode visualizar apenas suas tarefas
- Pode deletar apenas suas tarefas

### Administrador (`admin`)

- Pode visualizar todas as tarefas
- Pode deletar qualquer tarefa

---

##  Como executar o projeto

### 1. Clonar o repositório


git clone <seu-repo>
cd <nome-do-projeto>

---

### 2. Criar ambiente virtual


python -m venv venv


Ativar:

- Windows:

venv\Scripts\activate


---

### 3. Instalar dependências


pip install -r requirements.txt

---

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz:


JWT_SECRET_KEY=sua_chave_secreta_aqui
ALGORITHM=HS256


---

### 5. Rodar o servidor


uvicorn app.main:app --reload


---

### 6. Acessar documentação


http://localhost:8000/docs


---

##  Integração com frontend (teste)

Foi feita uma integração simples com HTML + JavaScript para validar:

- login
- armazenamento do token
- requisições autenticadas

Também foi necessário configurar CORS para permitir comunicação entre frontend e backend.

---

##  Principais desafios encontrados

Durante o desenvolvimento, alguns problemas reais apareceram:

- JWT inválido por tipo incorreto no campo `sub`
- variáveis de ambiente não sendo carregadas corretamente
- erro de autenticação (401) mesmo com token aparentemente válido
- configuração de CORS para permitir integração com frontend
- organização de responsabilidades entre routes e services

---

##  Próximos passos

- Integração com banco de dados real (SQLite/PostgreSQL)
- Hash de senha com bcrypt
- Testes automatizados (pytest)
- Deploy da aplicação

---

##  Observação

Este projeto foi desenvolvido com foco em aprendizado prático, simulando situações reais de desenvolvimento backend.

---

## Autor

Carlos Matheus