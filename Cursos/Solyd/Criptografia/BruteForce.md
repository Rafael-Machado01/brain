---
tags: [curso, criptografia, solyd, bruteforce]
tipo: curso
fonte: "Solyd"
---

# BruteForce

## John

Usando o John the Ripper para descobrir um hash MD5:

```bash
john hash.txt --format=raw-md5
```

## Usando wordlist

```bash
john hash.txt --format=raw-md5 --wordlist=rockyou.txt
```

Com o Hashcat seria no mesmo estilo.

## Hydra

Atacando um servidor SSH com Hydra:

```bash
hydra -l sprint -P rockyou.txt -V 127.0.0.1 ssh
```

![[Pasted image 20261214143041.png]]

## Metasploit

Igual ao Hydra; primeiro use `set` para as options.

![[Pasted image 20261214143246.png]]

## Links relacionados

- [[Bruteforce em Forms]]
- [[Cursos/Solyd/Criptografia/_index|Índice de Criptografia]]
