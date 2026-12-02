# Cache do token do GitHub

Evite `git config --global credential.helper store`: esse helper grava o token em texto puro em `~/.git-credentials`.

## Opção recomendada: GitHub CLI

```bash
gh auth login
```

O `gh` usa o keyring do sistema quando disponível.

## Alternativa: credential helper do keyring

```bash
git config --global credential.helper libsecret
```

Em outros sistemas:

- macOS: `osxkeychain`
- Windows: `manager`

## Conferir o helper atual

```bash
git config --global credential.helper
```

## Se você já usou `store`

Depois de migrar para um helper seguro, remova o arquivo antigo:

```bash
rm ~/.git-credentials
```

Confirme que o token não ficou exposto em backups ou histórico de comandos.
