# AppImage — criar atalho

Ele não é um instalador, então precisamos manter ele no sistema e criar um atalho para executar.

No nosso caso vamos guardar ``` www/apps/```

Agora de a permissão de executar.
_Com chmod +x ./file_

```
sprint@ThinkPad:~/www/apps$ ls
dbgate-premium-latest.AppImage

sprint@ThinkPad:~/www/apps$ chmod +x dbgate-premium-latest.AppImage
````

Agora para o atalho crie 

```
mkdir -p ~/.local/share/applications
````

Agora crie o atalho. 
```
nano ~/.local/share/applications/nome-do-app.desktop
````

Agora dentro do arquivo cole esse template

```
[Desktop Entry]
Name=DbGate
Comment=Database Manager
Exec=/home/sprint/Applications/DbGate.AppImage
Icon=applications-development
Terminal=false
Type=Application
Categories=Development;Database;
````

