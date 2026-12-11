# Raízes do Nordeste — API *Back-end*

API desenvolvida como Projeto Multidisciplinar, trilha Back-end, do curso Superior de Tecnologia Análise e Desenvolvimento de Sistemas, Uninter.
Fluxo entregue: Pedido → Pagamento *mock* → Atualização de status, com estoque por unidade,
fidelidade com consentimento (LGPD), perfis de acesso e auditoria.

**Links de entrega**
- Repositório: https://github.com/JuanGoper/raizesnordeste-api.git
- *Swagger* (com a API rodando): http://127.0.0.1:8000/docs
- Coleção de testes *Postman*: postman/raizes_collection.json
- Diagramas e documentação: raizesnordeste-api/docs 

**1. Requisitos**
- *Python* (elaborado em 3.15) e pip
- Banco: SQLite (sem instalação)
- Dependências: FastAPI, Uvicorn, SQLAlchemy, PyJWT, bcrypt, python-dotenv
- Requisitos listados em requirements.txt

**2. Instalação**

No terminal:
- git clone https://github.com/JuanGoper/raizesnordeste-api.git
- cd raizesnordeste-api
- python -m venv .venv
- .venv\Scripts\activate          
- pip install -r requirements.txt

**3. Banco de dados, migrações e *seed***

Não há migrações, tabelas são criadas automaticamente na primeira execução e os dados de demonstração (*seed*)
são inseridos se o banco estiver vazio. Para recomeçar do zero, apague o arquivo raizes.db.

**4. Iniciar a API**
- uvicorn app.main:app --reload

**5. Documentação (*Swagger*)**
- Abra http://127.0.0.1:8000/docs
- Execute POST /auth/login com dados de algum usuário presente no *seed*
- Copie o *accessToken*, clique em *Authorize* e cole o *token*.

**6. Testes (*Postman*)**
- Importe postman/raizes_collection.json no *Postman*
- Com a API no ar e o banco recém-criado, clique na coleção → Run → Run Raízes do Nordeste
- A variável *baseUrl* é http://127.0.0.1:8000. Os *tokens* são guardados automaticamente pelos scripts da coleção
