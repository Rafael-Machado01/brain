## Criando o primeiro script

```
#!/bin/bash - intepretador 

# isso é um comentario em bash

echo "Hello World!"
apt update -y  && apt upgrade -y

````
[[CronJobs]] Podemos usar crontabs para atualizar o sistema diaramente..


## Script usando comandos

```
#!/bin/bash
echo "Mostrando inferface de rede"
ifconfig
echo "##########################"
echo "Mostrando processos"
ps aux
`````

[[Variáveis]] são definidas nome="rafa"
Usamos por $nome

Exemplo com input

``` 
#!/bin/bash
echo "Digite o seu nome:"
read nome
echo "Seu nome é $nome"
```


## Estrutura condicionais

```
#!/bin/bash
echo "Digite 0 para update 1 para upgrade"
read option
if [$option == "0"]
then 
sudo apt update
elif [$option == "1"]
then 
sudo apt upgrade
else
echo "Opção invalida"
fi

```

Comparação aritimetica

```
if ((number => 0 && number <= 20))
````


## Argumentos

```
#!bin/bash
echo "Nome 1: $1"
echo "Nome 2: $2"

  ./script.sh alice bob
````


## Estrutura de repetição

#### While
```
#!bin/bash
$a = 1
while [$a = 1]
do 
echo "test"
read a
done
````

#### For

```
#!bin/bash
for((i=0;i<=20;i++))
do
	sleep 1
	date
done
```