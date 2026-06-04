# UrbanWatch

Middleware Inteligente de Transparência Urbana

O UrbanWatch é uma aplicação desenvolvida para coletar, validar e apresentar dados urbanos de forma simples e acessível. O sistema utiliza um backend em FastAPI para consumir APIs externas e um dashboard em Streamlit para exibir informações como temperatura, umidade e integridade dos dados.

---

## Tecnologias Utilizadas

* Python 3.10+
* FastAPI
* Uvicorn
* Streamlit
* Requests

---

## Estrutura do Projeto

```text
UrbanWatch/
│
├── backend/
│   ├── app/
│   └── requirements.txt
│
├── dashboard/
│   └── app.py
│
└── README.md
```

---

## Instalação

Clone o repositório:

```bash
git clone https://github.com/ViniKibaa/UrbanWatch.git
cd UrbanWatch
```

Crie e ative um ambiente virtual:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r backend/requirements.txt
```

---

## Executando o Backend

Entre na pasta do backend e execute:

```bash
uvicorn app.main:app --reload
```

O servidor ficará disponível em:

```text
http://127.0.0.1:8000
```

Documentação automática da API:

```text
http://127.0.0.1:8000/docs
```

---

## Executando o Dashboard

Abra um novo terminal, ative o ambiente virtual e execute:

```bash
streamlit run dashboard/app.py
```

O dashboard será aberto automaticamente no navegador.

Caso não abra, acesse:

```text
http://localhost:8501
```

---

## Funcionalidades

* Consulta de temperatura em tempo real
* Consulta de umidade
* Validação automática de dados
* Relatório de integridade
* Cache para tolerância a falhas
* Dashboard interativo

---

## Integridade dos Dados

O sistema valida os dados recebidos das APIs externas verificando:

* Cidade
* Temperatura
* Umidade

Com base nesses campos, é calculado um índice de integridade que é exibido ao usuário.

---

## Autor

Projeto desenvolvido para a disciplina de Storytelling e Engenharia de Requisitos.
