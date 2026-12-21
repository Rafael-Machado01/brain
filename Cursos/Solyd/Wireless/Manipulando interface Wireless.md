---
tags: [curso, wireless, solyd, aircrack-ng, modo-monitor]
tipo: curso
fonte: "Solyd"
---

# Modo monitor e captura

Para capturar o tráfego de todas as redes ao redor, a interface precisa entrar em **modo monitor**. No modo gerenciado (padrão), a placa só recebe os quadros destinados a ela; no modo monitor, ela entrega todos os quadros 802.11 ao sistema.

## Colocando a interface em modo monitor

```bash
sudo ifconfig wlan1 down
sudo iwconfig wlan1 mode monitor
sudo ifconfig wlan1 up
```

`ip link set wlan1 down` e `ip link set wlan1 up` fazem o mesmo que o `ifconfig`. Verifique o modo com:

```text
$ iwconfig wlan1
wlan1     IEEE 802.11  Mode:Monitor  Frequency:2.412 GHz  Tx-Power=20 dBm
          Retry short limit:7   RTS thr:off   Fragment thr:off
```

## airmon-ng

O `airmon-ng` automatiza a troca de modo e cria uma interface virtual com sufixo `mon`:

```bash
sudo airmon-ng start wlan1
```

No exemplo, a interface criada foi `wlan1mon`. Para voltar ao modo gerenciado:

```bash
sudo airmon-ng stop wlan1mon
```

## airodump-ng

Com a interface em modo monitor, o `airodump-ng` lista as redes próximas, os clientes conectados e os canais:

```bash
sudo airodump-ng wlan1mon
```

![[Pasted image 20261220203417.png]]

Na saída:

- **BSSID:** MAC do AP.
- **PWR:** potência do sinal.
- **Beacons / #Data:** quantidade de beacons e de pacotes de dados.
- **CH:** canal.
- **ENC / CIPHER / AUTH:** criptografia, cifra e autenticação.
- **ESSID:** nome da rede; `<length: 0>` indica rede oculta (ver [[Descobrir redes ocultas]]).

### Filtrando a captura

Por canal:

```bash
sudo airodump-ng -c 4 wlan1mon
```

Por BSSID (e canal, para não perder pacotes):

```bash
sudo airodump-ng -c 4 --bssid 02:EB:D8:CD:35:9F -w captura wlan1mon
```

O `-w captura` grava os pacotes em `captura-01.cap`, usado depois no `aircrack-ng` ou no `Wifite`.

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Cursos/Solyd/Wireless/Introdução|Introdução ao Wireless]]
- [[Descobrir redes ocultas]]
- [[Wifite]]
