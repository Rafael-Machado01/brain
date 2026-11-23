# Definindo a "stack", vamos rodar nodejs no OS alpineLinux
FROM node:alpine 
# Trabalhe sempre dentro da pasta app
WORKDIR /app
# Copie tudo que estiver na pasta app
COPY ./app.js .

# Rode o comando para executar o projeto.
CMD node app.js

# Crie a imagem com docker build -t hi .
# Rode com docker run hi