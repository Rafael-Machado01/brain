# Instalar MCPs no OpenCode

## Context7
Para o opencode buscar dúvidas nas docs oficiais.

```shell
install
npx ctx7 setup --opencode
````

## Github 
Para o opencode ter acesso a repositorios, insues e PR.

Crie uma variavel de ambiente no terminal.

```
export GITHUB_TOKEN=token
```

Teste com 

```
echo $GITHUB_TOKEN
```

Arquivo de configuração do opencode

```
caso não existir
mkdir -p ~/.config/opencode 

nano ~/.config/opencode/opencode.json

```

Cole o schema do mcp github

```
"github": {
        "type": "remote",
        "url": "https://api.githubcopilot.com/mcp/",
        "oauth": false,
        "headers": {
          "Authorization": "Bearer cola o token aqui"
        }
      },
```

## Sequencial Thikning
Para o opencode quebrar problemas em etapas.

```
"sequential-thinking": {
  "type": "local",
  "command": ["npx", "-y", "@modelcontextprotocol/server-sequential-thinking"]
},
```

## Memory
Guarda grafo de conhecimento entre sessões.
```
"memory": {
  "type": "local",
  "command": ["npx", "-y", "@modelcontextprotocol/server-memory"],
  "environment": {
    "MEMORY_FILE_PATH": "/home/sprint/.config/opencode/memory.jsonl"
  }
},
```

## Playwright
Controla o navegador para ver erros frontend

```

"playwright": {
  "type": "local",
  "command": ["npx", "@playwright/mcp@latest"]
}
```

## Filesystem
Para acessar  o sistema de arquivos do projeto
```
"filesystem": {
  "type": "local",
  "command": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "/home/sprint/"]
}
```

Arquivo de config completa
```
 {
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "context7": {
        "type": "remote",
        "url": "https://mcp.context7.com/mcp",
        "oauth": false,
        "headers": {
          "CONTEXT7_API_KEY": "COLE A CHAVE DA API AQUI" 
        }
      },
      "github": {
        "type": "remote",
        "url": "https://api.githubcopilot.com/mcp/",
        "oauth": false,
        "headers": {
          "Authorization": "Bearer cola o token aqui"
        }
      },
      "sequential-thinking": {
        "type": "local",
        "command": ["npx", "-y", "@modelcontextprotocol/server-sequential-thinking"]
      },
      "memory": {
        "type": "local",
        "command": ["npx", "-y", "@modelcontextprotocol/server-memory"],
        "environment": {
          "MEMORY_FILE_PATH": "/home/sprint/.config/opencode/memory.jsonl"
        }
      },
      "playwright": {
        "type": "local",
        "command": ["npx", "@playwright/mcp@latest"]
      },
      "filesystem": {
        "type": "local",
        "command": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "/home/sprint/estudos"]
      }
    }
  }
}
```

