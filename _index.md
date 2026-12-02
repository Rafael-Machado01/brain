---
tags: [index, home]
tipo: index
---

# Brain

Vault de conhecimento pessoal: faculdade, cursos, livros e ferramentas.

## Áreas

| Área | Índice |
| --- | --- |
| Faculdade — ADS | [[Analise Desenvolvimento de Sistemas/_index\|Faculdade]] |
| Cursos | [[Cursos/_index\|Cursos]] |
| Livros | [[Livros/_index\|Livros]] |
| Ferramentas | [[Ferramentas/_index\|Ferramentas]] |
| YouTube | [[Youtube/_index\|YouTube]] |
| Projetos | [[projects/_index\|Projetos]] |

## Revisão pendente

Features marcadas com `dominado: false`. A ideia é revisar até conseguir explicar a lógica sem olhar o código.

```base
filters:
  and:
    - file.hasTag("feature")
    - note.dominado == false
views:
  - type: table
    name: Features para revisar
    order:
      - file.name
      - note.projeto
      - note.nivel
    sort:
      - property: file.name
        direction: ASC
```

## Acesso rápido

- [[ideia|Backlog de ideias de notas]]
- [[Cursos/NextJs/dev-sync/_index|dev-sync]]
- [[Templates/aula|Template de aula]]
- [[Templates/feature|Template de feature]]
- [[Templates/projeto|Template de projeto]]
- [[Ferramentas/OpenCode/AGENTS.md|AGENTS.md global]]

## Convenções

- **Índices:** cada área tem um `_index.md`; a home aponta para todos.
- **Tags:** `aula`, `curso`, `exercicio`, `projeto`, `feature`, `livro`, `index`, além da tecnologia (`react`, `nextjs`, `sql`, `docker`).
- **Frontmatter:** `tipo` define a natureza da nota; `dominado` e `nivel` são usados nas features.
- **Links:** prefira wikilinks; use o caminho completo quando o nome da nota não for único.
- **Binários:** PDFs e imagens ficam junto das notas; artefatos de build não são versionados.
