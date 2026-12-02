---
tags: [aula, poo, codigo, cpp]
disciplina: "Linguagem"
tipo: aula
---

# Aula 05 — Construtor, Destrutor e Escopo

## Construtor e Destrutor

Construtor é uma função que inicializa a classe, por exemplo, existe ele com argumentos e ele por padrão.
`Construtor() : id(0) nome("Construtor Padrão") {};`

Destrutor é para limpar a memória pós execução.

## Escopo

Escopo é aonde podemos usar variáveis.

```cpp
void imprimir() {
int x;
cout << x;
}
cout << x; // Isso é um erro de escopo x não está acessível aqui
```

## Relacionado

- [[Construtor]]
- [[POO]]
- [[This]]
- [[Encapsulamento]]
