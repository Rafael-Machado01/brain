---
tags: [aula, docker, compose, orquestração, cursos]
curso: "Docker"
fonte: "Curso Docker"
arquivo: "Cursos/Docker/netflix/netflix/docker-compose.yml"
tipo: aula
data: 2026-11-22
---

# Docker Compose — stack Netflix

O **Compose** define vários containers em um único arquivo YAML. Não é "docker composer": é `docker compose` (o arquivo é `docker-compose.yml` / `compose.yml`).

## Resumo

> [!important] Conceito Principal
> O `dockerfile` descreve **como construir uma imagem**. O `docker-compose.yml` descreve **como rodar um conjunto de serviços** (redes, portas, volumes, variáveis e ordem de inicialização).

O projeto `netflix` sobe 3 serviços:

| Serviço | Origem | Porta | Função |
| --- | --- | --- | --- |
| `frontend` | `build: ./frontend` | `3000:3000` | Interface, depende do backend |
| `backend` | `build: ./backend` | `3001:3001` | API, depende do db |
| `db` | `image: mongo:4.0-xenial` | `27017:27017` | MongoDB com volume persistente |

## Conceitos-chave

```yaml
version: "3.8"

services:
  frontend:
    depends_on:
      - backend
    build: ./frontend
    ports:
      - 3000:3000

  backend:
    depends_on:
      - db
    build: ./backend
    ports:
      - 3001:3001
    environment:
      DB_URL: mongodb://db/vidly
    command: ./docker-entrypoint.sh

  db:
    image: mongo:4.0-xenial
    ports:
      - 27017:27017
    volumes:
      - vidly:/data/db

volumes:
  vidly:
```

| Diretiva | O que faz |
| --- | --- |
| `services:` | Cada chave vira um container |
| `build: ./pasta` | Usa o `Dockerfile` da pasta para **construir** a imagem |
| `image: mongo:4.0-xenial` | Usa uma imagem **pronta** (puxa do registry) |
| `depends_on:` | Define a **ordem de criação**, não garantia de prontidão |
| `ports:` | Mapeia `host:container` |
| `environment:` | Injeta variáveis de ambiente no container |
| `command:` | Sobrescreve o `CMD` do Dockerfile |
| `volumes:` | Persiste dados fora do container (nomeado `vidly` → `/data/db`) |

> [!warning] `depends_on` não espera o banco "estar pronto"
> Ele só garante que `db` seja **criado antes** de `backend`. Se a API tentar conectar antes do Mongo aceitar conexões, ainda pode falhar — por isso o projeto usa `wait-port`/`docker-entrypoint.sh` no backend.

> [!tip] Por que `DB_URL: mongodb://db/vidly`?
> Dentro da rede do Compose, o **nome do serviço** (`db`) funciona como hostname. Não é `localhost` — localhost, dentro do container, é o próprio container.

## Código / Exemplos

```bash
# sobe tudo em background (build + create + start)
docker compose up -d

# acompanha os logs de todos os serviços
docker compose logs -f

# sobe/reconstrói após alterar um Dockerfile
docker compose up -d --build

# status
docker compose ps

# derruba os containers (mantém o volume vidly)
docker compose down

# derruba e apaga também os volumes
docker compose down -v
```

Os `Dockerfile`s de `frontend/` e `backend/` seguem o mesmo padrão: `node:14.16.0-alpine3.13`, criam usuário `app`, `WORKDIR /app`, instalam de `package*.json`, copiam o código e terminam com `npm start`.

## Checklist de revisão

- [x] Sei explicar a diferença entre `build` e `image` no Compose
- [x] Sei por que `depends_on` não garante prontidão
- [ ] Revisão após 1 semana

## Links relacionados

[[Dockerfile - Seção de imagens]] · [[Docker - erros de build e push]] · [[Criando a primeira image]] · [[Cursos/Docker/_index|_index da seção]]
