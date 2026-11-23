---
tags: [aula, docker, debug, erros, cursos]
curso: "Docker"
fonte: "Curso Docker"
tipo: aula
data: 2026-11-22
---

# Docker — erros de build e push

Registro dos erros encontrados ao construir, rodar e publicar a imagem do app da seção de imagens.

## Resumo

> [!important] Conceito Principal
> Na maioria das vezes o erro não é do Node — é de **permissão**, **ordem das instruções** ou **nome da tag**. Leia o `docker logs` antes de mudar o Dockerfile.

## Conceitos-chave

| Erro | Causa | Correção |
| --- | --- | --- |
| `adduser: group rafa not found` / `unable to find user rafa` | Argumentos invertidos: criou o usuário `dev` no grupo `rafa` | `addgroup -S dev && adduser -S -G dev rafa` |
| `apk add -no--cache` (flag inválida) | Typo na flag | `apk add --no-cache ...` |
| `Unable to lock database: Permission denied` (exit 99) | `USER rafa` estava antes do `apk add` | Rodar `apk`/`yarn` como root e colocar `USER rafa` no final |
| `EACCES: permission denied, mkdir '/etc/todos'` | App roda como não-root e quer escrever em `/etc` | `mkdir -p /etc/todos && chown -R rafa:dev /etc/todos` no build |
| `authentication required - access token has insufficient scopes` | Push para `docker.io/library/sprintsz` (namespace de imagens oficiais) | Usar `usuario/repo:tag` + `docker login -u sprintsz` |
| `tag does not exist: sprintsz/app:latest` | Tentou dar push sem criar a tag local | `docker tag app:latest sprintsz/app:latest` antes do push |

## Código / Exemplos

### Diagnóstico rápido

```bash
docker ps -a                       # container "Exited" não aparece no docker ps
docker logs <id> 2>&1 | tail -50   # erro real da aplicação
docker inspect <id> --format '{{.State.ExitCode}} {{.State.Error}}'

# executa na frente, sem -d, e vê o erro imediatamente
docker run --rm -it app node src/index.js

docker container prune -f          # limpa containers parados
```

### Ordem correta das permissões

```dockerfile
RUN yarn install --production \
    && chown -R rafa:dev /app \
    && mkdir -p /etc/todos \
    && chown -R rafa:dev /etc/todos

USER rafa
CMD ["node", "src/index.js"]
```

### Publicando no Docker Hub

```bash
docker login -u sprintsz
docker tag app:latest sprintsz/app:latest
docker push sprintsz/app:latest
```

> [!note] Decodificando a tag
> `sprintsz:app` → `docker.io/library/sprintsz:app` ❌ (oficial)
> `sprintsz/app:latest` → `docker.io/sprintsz/app:latest` ✅ (seu repositório)
> Formato completo: `REGISTRY/USUARIO/REPO:TAG`.

> [!tip] Container some do `docker ps`
> `-d` só desanexa. Se o `CMD` falha, o container encerra e sai da listagem. Use `docker ps -a` para ver o `Exited (1)` e então `docker logs`.

## Links relacionados

[[Dockerfile - Seção de imagens]] · [[Docker Compose - stack Netflix]] · [[Criando a primeira image]] · [[Cursos/Docker/_index|_index da seção]]
