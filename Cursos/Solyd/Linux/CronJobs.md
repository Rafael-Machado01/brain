## Serviço de agendamento de tarefas do linux

```
cat /etc/crontab
````

Exemplo de agendamento, para executar em todos os minutos: 

```
# Example of job definition:
# .---------------- minute (0 - 59)
# |  .------------- hour (0 - 23)
# |  |  .---------- day of month (1 - 31)
# |  |  |  .------- month (1 - 12) OR jan,feb,mar,apr ...
# |  |  |  |  .---- day of week (0 - 6) (Sunday=0 or 7) OR sun,mon,tue,wed,thu,fri,sat

* * * *  root  echo "active" >> log.txt
````

## Crontab

Usando o comando crontab -l para listar
crontab -e para editar 
Aqui não precisamos definir usuario pois é defindo por quem executou

Exemplo de cron
``` 00:00 do dia 1/1 ele faz um echo no log.txt
0 0 1 1 echo "Feliz ano novo" >> log.txt
```

Para essas datas o site https://crontab.guru/ ajuda.