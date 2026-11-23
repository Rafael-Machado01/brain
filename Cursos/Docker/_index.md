---
tags: [index, docker, cursos]
tipo: index
---

# Docker

Notas do curso de Docker: construção de imagens, containers e Compose.

## Notas

| Nota | Assunto |
| --- | --- |
| [[Dockerfile - Seção de imagens\|Dockerfile]] | `FROM`, `WORKDIR`, `COPY`/`ADD`, `RUN` × `CMD`, `USER`, `EXPOSE` |
| [[Docker Compose - stack Netflix\|Compose]] | `services`, `depends_on`, `ports`, `volumes`, `build` × `image` |
| [[Docker - erros de build e push\|Erros de build e push]] | Permissões, tags e diagnósticos do dia a dia |
| [[Criando a primeira image\|Primeira imagem]] | Anotação original do `hello/` (`docker build -t hi .`) |

## Projetos

| Projeto | Arquivos |
| --- | --- |
| `app/` | `app/app/dockerfile` — API Node + SQLite, usuário `rafa` |
| `netflix/` | `docker-compose.yml` + `frontend/Dockerfile` + `backend/Dockerfile` |

---

### Como usar

1. Estude a nota da instrução antes de mexer no `dockerfile`
2. Se o build falhar, comece pelo [[Docker - erros de build e push]]
3. Ao finalizar um módulo, marque o checklist da nota
