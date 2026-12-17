---
tags: [curso, rcon, solyd, dns, whois]
tipo: curso
fonte: "Solyd"
---

# WhoIs

Consultar o [whois.com](https://www.whois.com/) ou a [ferramenta WhoIs do Registro.br](https://registro.br/tecnologia/ferramentas/whois) mostra os dados de quem registrou um domínio, como servidores DNS, datas de criação e expiração e contatos.

```bash
whois exemplo.com.br
```

Saída resumida:

```text
domain:      exemplo.com.br
owner:       [redigido]
ownerid:     [redigido]
responsible: [redigido]
country:     BR
owner-c:     [redigido]
tech-c:      [redigido]
nserver:     b.sec.dns.br
nserver:     c.sec.dns.br
created:     20000906 #422947
changed:     20230624
expires:     20290906
status:      published
```

> [!note]
> Os campos `owner`, `ownerid`, `responsible` e os blocos de contato (`nic-hdl-br`, `person`, `e-mail`) foram omitidos por conterem dados pessoais.

## Links relacionados

- [[DNS Reverse]]
- [[ZoneTransfer]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
