# ---------- Stage 1: build do frontend (React + Vite) ----------
FROM node:22-alpine AS frontend-build

WORKDIR /frontend

COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci

COPY frontend/ ./

# baseURL relativa: a API e o site sao servidos pela mesma origem
ENV VITE_API_URL=/
RUN npm run build

# ---------- Stage 2: backend FastAPI ----------
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# O build do React vai para /app/static, servido pelo main.py
COPY --from=frontend-build /frontend/dist ./static

CMD ["python", "entrypoint.py"]
