# Mystogan ERP

Sistema de gestão empresarial (ERP) web que reúne comercial, estoque, logística, financeiro e RH em um só lugar. Projeto final da disciplina de Programação III do curso de Ciência da Computação da UNOESC Videira, feito em grupo.

![Dashboard com receitas, despesas, saldo, alertas de estoque, entregas pendentes e o gráfico dos últimos 7 dias](docs/dashboard.png)

## O que o sistema faz

- **Pedidos:** compras e vendas. Cada pedido confere o estoque, atualiza o saldo e registra a movimentação sozinho. O total usa o preço do banco, não o valor enviado pela tela.
- **Parceiros:** cadastro de clientes e fornecedores.
- **Estoque:** saldo, estoque mínimo, alerta de estoque baixo e histórico de entradas e saídas.
- **Entregas:** acompanhamento de cada entrega: pendente, em transporte, entregue ou cancelada.
- **Financeiro:** receitas, despesas e saldo.
- **RH:** funcionários, cargos e departamentos.
- **Dashboard:** indicadores das áreas, gráfico dos últimos 7 dias e exportação em PDF.

O menu muda conforme o perfil de quem entra: administrador, gerente, estoque ou RH.

| Pedidos | Estoque |
|---|---|
| ![Lista de pedidos de compra e venda](docs/pedidos.png) | ![Produtos com saldo, estoque mínimo e situação](docs/estoque.png) |

## Tecnologias

- **Backend:** Python, FastAPI, SQLAlchemy e PostgreSQL
- **Frontend:** React, Vite e React Router
- **Autenticação:** token JWT e senhas com bcrypt
- **Ambiente:** Docker Compose

## Como rodar

Você precisa do [Docker](https://www.docker.com/) e do [Node.js](https://nodejs.org/) 20.19 ou mais novo (na versão 22, a partir da 22.12). As portas 8000, 5432 e 5173 precisam estar livres.

**1. Baixe o projeto e suba a API com o banco:**

```bash
git clone https://github.com/iThiago8/MystoganERP.git
cd MystoganERP
docker compose up -d --build
```

**2. Carregue os dados de demonstração (opcional).** O comando apaga os produtos, movimentações, entregas e transações que já existirem:

```bash
docker compose exec app python -m Utils.seed_test_data
```

Os produtos de demonstração vêm com preço zero. Defina o preço na tela de Estoque antes de criar um pedido.

**3. Suba o frontend:**

```bash
cd frontend
npm ci
npm run dev
```

Abra http://localhost:5173 e entre com uma das contas de demonstração:

| Perfil | E-mail | Senha |
|---|---|---|
| Administrador | `admin@empresa.com` | `admin123` |
| Estoque | `estoque@empresa.com` | `estoque123` |

A documentação da API fica em http://localhost:8000/docs.

Para pausar, use `docker compose stop`. O `docker compose down` remove os containers, e os dados se perdem.

## Testes

```bash
docker compose exec app python -m pytest
```

Os testes conferem que toda rota da API exige login, menos a de status e a de login, e que cada perfil só acessa o comercial, o estoque e o financeiro quando pode. Eles usam um banco temporário próprio.

## Organização do código

Cada requisição passa por camadas, e cada uma tem um papel só:

| Pasta | Papel |
|---|---|
| `Controllers/` | Rotas da API |
| `Services/` | Regras de negócio |
| `Repositories/` | Acesso ao banco |
| `Interfaces/` | Contratos dos repositórios |
| `Models/` | Tabelas |
| `DTOs/` | Formato dos dados que entram e saem |
| `Config/` e `Utils/` | Dependências, segurança e dados iniciais |
| `frontend/` | Interface em React |

## Equipe

[cbGabriel9](https://github.com/cbGabriel9), [iThiago8](https://github.com/iThiago8), [marcosvrms](https://github.com/marcosvrms) e [CristianoPirolli](https://github.com/CristianoPirolli)
