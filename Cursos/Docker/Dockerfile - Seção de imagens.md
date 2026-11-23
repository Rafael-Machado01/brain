---
tags: [aula, docker, imagem, dockerfile, cursos]
curso: "Docker"
fonte: "Curso Docker"
arquivo: "Cursos/Docker/app/app/dockerfile"
tipo: aula
data: 2026-11-22
---

# Dockerfile — Seção de imagens

O `dockerfile` é a **receita** da imagem: cada instrução gera uma camada. O `docker build` executa essas camadas uma vez e guarda o resultado; o `docker run` só inicia o que foi gerado.

## Resumo

> [!important] Conceito Principal
> **Imagem** é o artefato imutável (camadas em read-only). **Container** é uma instância da imagem com uma camada gravável em cima. `RUN` acontece no **build**; `CMD` acontece no **run**.

- `FROM` define a base (aqui `node:12-alpine`, ou seja, Node sobre Alpine Linux).
- `WORKDIR` cria e entra no diretório de trabalho — equivalente a um `cd` persistente.
- `COPY` / `ADD` trazem arquivos do contexto de build para a imagem.
- `RUN` executa comandos no build e **cria uma camada**.
- `CMD` é o comando padrão do container, substituível na hora do `docker run`.
- `EXPOSE` é documentação da porta; quem publica de verdade é `-p porta_host:porta_container`.
- `USER` troca o usuário efetivo — **a ordem dessa linha muda tudo**.

## Conceitos-chave

| Instrução | O que faz | Anotação do curso |
| --- | --- | --- |
| `FROM node:12-alpine` | Define a imagem base | "Definindo a stack" — Alpine é leve, mas `python2` pode sumir em versões novas |
| `WORKDIR /app` | Cria/entra em `/app` | "Trabalhe sempre dentro da pasta app" |
| `RUN addgroup -S dev && adduser -S -G dev rafa` | Cria grupo e usuário | A ordem é `adduser ... -G GRUPO USUARIO` (não o contrário) |
| `COPY . .` | Copia o contexto para `/app` | Para cópia simples, use `COPY` |
| `ADD <url> <dest>` | Copia e também extrai/externa | Use para `.tar`/URL, não para cópia comum |
| `RUN apk add --no-cache python2 g++ make` | Instala pacotes do sistema | `--no-cache` evita guardar o índice de pacotes na camada |
| `RUN yarn install --production` | Instala dependências | `--production` ignora `devDependencies` |
| `ENV API_URL=...` | Variável de ambiente | Sintaxe sem espaços em volta do `=` |
| `EXPOSE 3000` | Documenta a porta | Não publica; `docker run -p 3000:3000` publica |
| `USER rafa` | Define o usuário do runtime | Vai **depois** de tudo que precisa de root |
| `CMD ["node", "src/index.js"]` | Comando padrão | Formato `exec` (array) é o preferido |

> [!warning] RUN × CMD — a dúvida do curso
> `RUN` executa **durante o build** e vira uma camada da imagem (`apk add`, `yarn install`, `mkdir`).
> `CMD` executa **quando o container sobe** e pode ser sobrescrito: `docker run app node outro.js`.
> Resumo: `RUN` prepara, `CMD` inicia a app.

> [!tip] COPY × ADD
> `COPY` = arquivos locais, simples e previsível. `ADD` = mesmo comportamento + extrai arquivos compactados e aceita URLs. Se for só copiar, use `COPY`.

## Código / Exemplos

Versão final do `app/app/dockerfile` depois dos ajustes da seção:

```dockerfile
FROM node:12-alpine
WORKDIR /app

# Crio o grupo dev e o usuario rafa que está no grupo
RUN addgroup -S dev && adduser -S -G dev rafa

# Copia o contexto (ainda como root)
COPY . .

# Dependencias do sistema
RUN apk add --no-cache python2 g++ make

# Instala e ajusta permissoes ainda como root
RUN yarn install --production \
    && chown -R rafa:dev /app \
    && mkdir -p /etc/todos \
    && chown -R rafa:dev /etc/todos

# ENV API_URL=https://localhost:3000/api

EXPOSE 3000
USER rafa

CMD ["node", "src/index.js"]
```

Build, execução e publicação:

```bash
docker build -t app .
docker run -dp 3000:3000 app
docker logs -f <id>

docker tag app:latest sprintsz/app:latest
docker push sprintsz/app:latest
```

> [!note] Por que `mkdir /etc/todos` no build?
> O `src/persistence/sqlite.js` grava o banco em `/etc/todos/todo.db` (via `SQLITE_DB_LOCATION`). Como o container roda como `rafa`, ele não consegue criar pasta em `/etc`. O build cria a pasta como root e passa a propriedade pro usuário. O `mkdirSync` no código já usa `{ recursive: true }`, então pasta existente não gera `EEXIST`.

## Armadilhas encontradas

Todas as mensagens de erro e as correções estão em [[Docker - erros de build e push]].

## Checklist de revisão

- [x] Sei explicar a diferença entre `RUN` e `CMD`
- [x] Sei explicar por que o `USER` fica no final
- [x] Sei a diferença entre `COPY` e `ADD`
- [x] Revisão após 1 semana

## Links relacionados

[[Criando a primeira image]] · [[Docker Compose - stack Netflix]] · [[Docker - erros de build e push]] · [[Cursos/Docker/_index|_index da seção]]
