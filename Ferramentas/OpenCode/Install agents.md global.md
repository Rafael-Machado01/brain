# Instalar AGENTS.md global no OpenCode

O OpenCode carrega instruções globais de `~/.config/opencode/AGENTS.md`.

## Passos

1. Crie a pasta de configuração:

```bash
mkdir -p ~/.config/opencode
```

2. Copie o arquivo versionado neste vault:

```bash
cp "Ferramentas/OpenCode/AGENTS.md" ~/.config/opencode/AGENTS.md
```

3. Confirme que o arquivo existe:

```bash
ls -l ~/.config/opencode/AGENTS.md
```

4. Abra uma nova sessão do OpenCode para carregar as instruções.

## Global x projeto

- **Global:** `~/.config/opencode/AGENTS.md` — preferências que valem em todos os projetos.
- **Projeto:** `AGENTS.md` na raiz do repositório — regras específicas daquele código.

Mantenha o global para o seu jeito de trabalhar e o do projeto para arquitetura, comandos e convenções locais. Evite duplicar as mesmas regras nos dois.

O arquivo versionado neste vault fica em [[Ferramentas/OpenCode/AGENTS.md|AGENTS.md]].
