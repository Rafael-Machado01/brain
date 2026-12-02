# Descompactar arquivos .tar

## Ver o conteúdo sem extrair

```bash
tar -tf arquivo.tar
```

## Extrair no diretório atual

```bash
tar -xf arquivo.tar
```

## Formatos comprimidos

```bash
tar -xzf arquivo.tar.gz   # gzip
tar -xjf arquivo.tar.bz2  # bzip2
tar -xJf arquivo.tar.xz   # xz
```

## Extrair em outra pasta

```bash
tar -xf arquivo.tar -C /caminho/destino
```

Use `-v` se quiser ver os arquivos sendo extraídos:

```bash
tar -xvf arquivo.tar
```
