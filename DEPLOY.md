# Deploy do MystoganERP

A aplicação sobe como **um único serviço**: o FastAPI serve a API e o build do
React na mesma origem, então existe uma URL só e nenhum CORS para configurar.

- Backend + frontend: **Render** (plano free)
- Banco: **Neon** (Postgres, plano free)

O `Dockerfile` é multi-stage — o Node builda o `frontend/` e o resultado é
copiado para `/app/static`, que o `main.py` serve.

---

## Estado atual

- [x] Código preparado para produção na branch `deploy/producao`
- [ ] Projeto criado no Neon (`DATABASE_URL` em mãos)
- [ ] Blueprint aplicado no Render
- [ ] URL do deploy no botão "Ver projeto" do portfólio
- [ ] Merge de `deploy/producao` na `main`

> Marque os itens conforme avançar, para saber onde parou.

---

## 1. Banco no Neon

1. [neon.tech](https://neon.tech) → **Sign up with GitHub**
2. **Create project** → nome `mystogan-erp` → região **AWS South America (São Paulo)**
3. Copie a connection string:
   `postgresql://usuario:senha@ep-xxx.sa-east-1.aws.neon.tech/neondb?sslmode=require`

O `?sslmode=require` é obrigatório — o Neon recusa conexão sem ele.

## 2. App no Render

1. [render.com](https://render.com) → **Sign up with GitHub**
2. **New +** → **Blueprint** → repositório `iThiago8/MystoganERP`
3. Branch: `deploy/producao`
4. Ele lê o `render.yaml` e pede só a `DATABASE_URL` → cole a string do Neon
5. **Apply**

O `SECRET_KEY` é gerado pelo próprio Render (`generateValue: true` no
`render.yaml`), não precisa inventar nada.

A primeira build leva 5–10 min. Nos **Logs**, o sucesso aparece nesta ordem:

```
Banco disponivel.
Rodando seed...
Iniciando servidor...
```

## 3. Acesso à demo

O seed (`Utils/seed.py`) cria:

- `admin@empresa.com` / `admin123`
- `estoque@empresa.com` / `estoque123`

São credenciais **públicas de demonstração** — qualquer visitante pode entrar e
alterar dados. É o esperado num portfólio, mas nunca reutilize essas senhas.

## 4. Portfólio

A URL do Render (`https://<nome>.onrender.com`) vai direto no botão
"Ver projeto". Nada mais a configurar.

---

## Variáveis de ambiente

| Variável | Onde | Observação |
|---|---|---|
| `DATABASE_URL` | Render | Connection string do Neon |
| `SECRET_KEY` | Render | Gerada automaticamente pelo Blueprint |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Render | `60` |
| `PORT` | — | Injetada pela plataforma; não defina manualmente |
| `ALLOWED_ORIGINS` | — | Só se o frontend rodar em outro domínio |
| `VITE_API_URL` | build | O `Dockerfile` fixa em `/` (mesma origem) |

## Cold start

O plano free do Render hiberna o serviço após 15 min sem tráfego; a visita
seguinte leva ~50s. É o preço de ser gratuito para sempre.

## Rodando local

Continua igual, sem nenhuma dessas variáveis:

```bash
docker compose up
```

O `docker-compose.yml` define `RELOAD=true`, então o hot-reload segue
funcionando. Sem a pasta `static/` (que só existe na imagem Docker de
produção), a aplicação serve apenas a API — o frontend roda à parte com
`npm run dev` em `frontend/`.
