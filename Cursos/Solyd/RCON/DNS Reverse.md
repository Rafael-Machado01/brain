---
tags: [curso, rcon, solyd, dns]
tipo: curso
fonte: "Solyd"
---

# DNS Reverse

O DNS reverso lista todos os domínios que apontam para o mesmo IP.

- Ferramenta online: [yougetsignal — Web Sites on Web Server](https://www.yougetsignal.com/tools/web-sites-on-web-server)
- Também é possível usar [[WhoIs]] para ver as tabelas DNS.

## DIG

Usando `dig` para consultar diretamente em outro servidor DNS:

```bash
dig @8.8.8.8 bancocn.com
```

## DNS ENUM

```text
┌──(sprint㉿kali)-[~/brain/Cursos/Solyd/RCON]
└─$ dnsenum google.com
dnsenum VERSION:1.3.1


-----   google.com   -----


Host's addresses:
__________________

google.com.                              152     IN    A       172.217.172.174


Name Servers:
______________

ns1.google.com.                          73216   IN    A       216.239.32.10
ns2.google.com.                          73216   IN    A       216.239.34.10
ns3.google.com.                          73216   IN    A       216.239.36.10
ns4.google.com.                          73216   IN    A       216.239.38.10


Mail (MX) Servers:
___________________

smtp.google.com.                         300     IN    A       142.250.0.27
smtp.google.com.                         300     IN    A       142.250.0.26
smtp.google.com.                         300     IN    A       172.217.192.26
smtp.google.com.                         300     IN    A       142.251.0.26
smtp.google.com.                         300     IN    A       142.251.0.27


Trying Zone Transfers and getting Bind Versions:
_________________________________________________
```

## Encontrando subdomínios com crt.sh

O [crt.sh](https://crt.sh) consulta certificados de transparência para descobrir subdomínios de um domínio.

## Amass

<!-- Pendente: adicionar os comandos de enumeração de subdomínios com Amass. -->

## Links relacionados

- [[DNS Enum com Python e C]]
- [[WhoIs]]
- [[ZoneTransfer]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
