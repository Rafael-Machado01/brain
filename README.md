# Brain

Vault pessoal de estudos no [Obsidian](https://obsidian.md): faculdade, cursos online, livros e ferramentas..

## Comece por aqui

| Área | Índice |
| --- | --- |
| Home / painel | `_index.md` |
| Faculdade — ADS | `Analise Desenvolvimento de Sistemas/_index.md` |
| Cursos | `Cursos/_index.md` |
| Livros | `Livros/_index.md` |
| Ferramentas | `Ferramentas/_index.md` |
| YouTube | `Youtube/_index.md` |
| Projetos | `projects/_index.md` |

A home também usa um bloco `base` para listar as features com `dominado: false`.

## Estrutura

```text
brain/
├── _index.md                              ← home e painel de revisão
├── Anexos/                                ← imagens e PDFs anexados às notas
├── ideia.md                               ← backlog de ideias de notas
├── Templates/                             ← modelos de nota
│   ├── aula.md
│   ├── feature.md
│   ├── projeto.md
│   ├── livro.md
│   └── daily.md
├── Analise Desenvolvimento de Sistemas/   ← faculdade
│   ├── _index.md
│   ├── Algoritmo/
│   ├── Banco de Dados/
│   ├── Computação/
│   ├── Estatística/
│   ├── Gestão de Projetos/
│   ├── Linguagem/
│   ├── Lógica/
│   ├── Matematica/
│   └── TCC/
├── Cursos/                                ← cursos online
│   ├── _index.md
│   ├── Docker/
│   ├── Engenharia Prompt/
│   ├── Gestão de Tempo/
│   ├── Laravel/
│   ├── NextJs/
│   ├── Solyd/                              ← Linux, Python, Redes, Criptografia, RCON, Pentest em Redes e Wireless
│   ├── TipsCode/
│   ├── Udemy/
│   └── Vercel/
├── Ferramentas/                           ← configuração e uso de ferramentas
│   ├── _index.md
│   ├── Linux/
│   ├── OpenCode/
│   └── Zed/
├── Livros/
│   ├── _index.md
│   ├── Atual/
│   ├── Concluidos/
│   └── Fila/
├── Youtube/
│   ├── _index.md
│   └── Construindo Software do zero - Serie/
└── projects/
    ├── _index.md
    └── TakeTwo.md
```

Os diretórios `Cursos/Docker/app`, `Cursos/Docker/netflix`, `Cursos/Laravel/notes`, `Cursos/TipsCode/shop-app`, `Cursos/Udemy/Next` e os `nextjs-dashboard` contêm código de exemplo ou scaffolds de curso — não são notas de estudo. Em `Cursos/Solyd/Python` as notas ficam na raiz do módulo e o código nas subpastas por aula; os ambientes virtuais (`bin/`, `lib/`, `include/`, `.venv` e `Redes/client_ssh`) não são conteúdo de estudo. Em `Cursos/Solyd/Criptografia`, `rockyou.txt` e `passwords.txt` ficam apenas no disco local e são ignorados pelo Git. Em `Cursos/Solyd/RCON`, as saídas de ferramentas em `pentest-bancocn/` são textos pequenos de laboratório e são versionadas; dados pessoais de WHOIS foram omitidos de `WhoIs.md`. Em `Cursos/Solyd/Pentest em Redes`, os payloads `trojan_payload.exe` e `payload.war` são gerados localmente, ficam fora do Git e as senhas de laboratório foram omitidas de `Enumerando SMB.md` e `Invadindo o Apache Tomcat.md`; os PoCs `exploit.py` e `honeypot.pl` são textos pequenos e versionados. Em `Cursos/Solyd/Wireless`, as notas, as imagens e os arquivos pequenos de `Atacks/bruteforce/` (wordlists e `free-wifi.conf`, dados fictícios) são versionados; o laboratório `solydwifilab/` (o `solydwifilab.tar` de ~1,6 GB, os logs e o `cracked.json`) e as capturas `Atacks/wep/` (`wep-01.cap` de ~120 MB, CSVs/netxml, `wep.conf`) e `replay_arp-*.cap` ficam apenas no disco local e são ignorados pelo Git; a chave WEP do laboratório foi omitida de `Wifite.md` e das notas de ataque. O script `Cursos/Solyd/solydlab.sh` sobe, para e limpa o laboratório.

## Como adicionar uma nota

1. Escolha a pasta da área.
2. Abra a paleta de comandos (`Ctrl+P`) e selecione **Templates: Insert template**.
3. Escolha o template adequado.
4. Preencha o frontmatter e escreva com suas palavras.
5. Adicione o link no `_index.md` da área (ou no índice do curso/projeto).

### Templates

| Template | Para que serve |
| --- | --- |
| `aula` | Aula da faculdade: resumo, conceitos-chave, código e autoavaliação |
| `feature` | Feature de projeto: lógica, onde está no código e checklist de revisão |
| `projeto` | Visão geral de projeto, tecnologias, estrutura e TODO |
| `livro` | Leitura: progresso, capítulos, insights e avaliação |
| `daily` | Diário de estudos: o que estudou, tarefas, dúvidas e próximo passo |

## Frontmatter

### Aula

```yaml
---
tags: [aula, algoritmo, codigo]
disciplina: "Algoritmo"
fonte: ""
data: 2026-12-02
tipo: aula
---
```

### Feature

```yaml
---
tags: [projeto, feature]
projeto: dev-sync
arquivo: actions.tsx
nivel: intermediario
dominado: false
tipo: feature
---
```

Use `dominado: true` somente quando conseguir explicar a lógica sem olhar o código.

### Livro

```yaml
---
tags: [livro]
autor: "Robert Greene"
titulo: "As 48 leis do poder"
status: lendo
progresso: 56
rating: 0
data_inicio: 2026-08-27
data_fim: ""
tipo: livro
---
```

Status possíveis: `fila`, `lendo`, `pausado`, `concluido`.

## Tags

| Tag | Uso |
| --- | --- |
| `#aula` | Notas de aula da faculdade |
| `#curso` | Conteúdo de cursos online |
| `#exercicio` | Exercícios práticos |
| `#projeto` | Documentação de projetos |
| `#feature` | Features de projetos |
| `#livro` | Notas de leitura |
| `#index` | Mapas de conteúdo e índices |
| `#codigo` | Notas com exemplos de código |
| `#revisao` | Resumos e revisões |

As tags de tecnologia (`react`, `nextjs`, `sql`, `docker`, `poo`, `algoritmo`, etc.) complementam as tags de tipo.

## Configuração do Obsidian

- **Templates:** pasta `Templates/`.
- **Anexos:** pasta global `Anexos/` (`attachmentFolderPath`).
- **Daily notes:** pasta raiz (`/`).
- **Bases:** plugin ativado; a home usa um bloco `base` para listar features pendentes.
- **Arquivos ignorados:** `userIgnoreFilters` em `.obsidian/app.json` esconde do Search e do Graph View:
  - `node_modules`, `.next`, `.agents`, `.claude`, `.windsurf`, `__MACOSX`
  - `wwwroot/lib`
  - `nextjs-dashboard`, `shop-app`
  - `Cursos/Docker/{app,netflix}`
  - `Cursos/Udemy/Next/{auth,data-fetching,estilos,introducao}`
  - `Cursos/Solyd/.venv` e `Cursos/Solyd/Python/{03-Api/api,04-Caller,05-Bot_Bitcoin}/{bin,lib,include}`
  - `Cursos/Solyd/Criptografia/rockyou.txt`
  - `Cursos/Solyd/Wireless/solydwifilab` e `Cursos/Solyd/Wireless/Atacks/wep`
- **Estado local:** `.obsidian/workspace.json` não é versionado.

## Git e arquivos grandes

- `Cursos/Docker/app/app/app.tar` é um artefato de build/exportação e não é mais rastreado; o arquivo continua no disco local.
- PDFs de materiais de estudo são versionados de propósito.
- `Cursos/Solyd/Criptografia/rockyou.txt` (wordlist de 134 MB) e `passwords.txt` (credenciais de laboratório) são ignorados pelo Git; o `rockyou.txt` também está oculto no Obsidian.
- `Cursos/Solyd/Pentest em Redes/*.exe` (payloads gerados em laboratório, como `trojan_payload.exe`) é ignorado pelo Git; apenas os scripts de estudo são versionados.
- `Cursos/Solyd/Pentest em Redes/*.war` (payloads gerados em laboratório, como `payload.war`) também é ignorado; os comandos e hashes ficam nos placeholders `.txt`.
- `Cursos/Solyd/Wireless/solydwifilab/` (tar de ~1,6 GB, logs e `cracked.json`) é ignorado pelo Git e oculto no Obsidian; as capturas `Atacks/wep/` (incluindo `wep.conf` com a chave) e `replay_arp-*.cap`, além de qualquer `*.cap`, `*.csv` e `*.netxml` dentro do módulo, também são ignoradas.
- O histórico antigo ainda contém blobs grandes. Limpar isso exige reescrever o histórico (`git filter-repo`) e fazer force-push — operação destrutiva que não é feita automaticamente.
- Não versione `.obsidian/workspace.json`, `__MACOSX/`, `._*`, `node_modules/` ou `.next/`.

## Manutenção

- Use a home para ver as features pendentes de revisão.
- Atualize o `_index.md` da área ao criar notas importantes.
- Ao concluir um livro, mova a nota para `Livros/Concluidos/` e atualize o status.
- Prefira wikilinks; use o caminho completo quando o nome da nota não for único.

## Licença

Veja [LICENSE](LICENSE).
