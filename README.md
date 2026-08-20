# API Connect - Cruzeiro do Sul (MVP)

A **API Connect** é um Produto Mínimo Viável (MVP) desenvolvido como uma API RESTful para o gerenciamento de usuários. O projeto contempla o ciclo completo de vida dos dados através das quatro operações básicas de CRUD (Create, Read, Update, Delete), acompanhado de tratamento rigoroso de erros, validações de entrada e padronização de respostas JSON com os devidos códigos de status HTTP.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.10+
* **Framework Web:** Flask
* **Gerenciamento de Dependências:** `pip` / `requirements.txt`
* **Isolamento de Ambiente:** `venv` (Virtual Environment)
* **Estrutura de Dados:** Lista de dicionários em memória (`data/database.py`)
* **Versionamento:** Git & GitHub

---

## 📁 Arquitetura do Projeto

A aplicação foi organizada seguindo o princípio da separação de responsabilidades (*Separation of Concerns*):

```text
APIcruzeirodosul/
├── data/
│   └── database.py        # Camada de dados em memória e gerador de IDs únicos
├── routes/
│   └── user_routes.py    # Controladores, rotas RESTful e validações de dados
├── .gitignore            # Arquivos ignorados no versionamento (venv, __pycache__)
├── app.py                # Ponto de entrada (Entrypoint) e registro de Blueprints
├── README.md             # Documentação técnica do repositório
└── requirements.txt      # Manifesto de dependências do projeto