# Importar .sql no MariaDB

## Criar o banco (se ainda não existir)

```sql
CREATE DATABASE nome_do_banco;
```

## Importar pelo terminal

```bash
mariadb -u root -p nome_do_banco < arquivo.sql
```

O cliente `mysql` também funciona na maioria das instalações:

```bash
mysql -u root -p nome_do_banco < arquivo.sql
```

## Importar dentro do cliente

```sql
USE nome_do_banco;
SOURCE /caminho/absoluto/arquivo.sql;
```

## Verificar

```sql
SHOW TABLES;
```
