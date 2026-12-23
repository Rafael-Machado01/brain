---
tags: [curso, wireless, solyd, deauth, mac]
tipo: curso
fonte: "Solyd"
---

# Deauth e filtro de MAC

O ataque de desautenticação envia frames de deauth em nome do AP. O cliente é desconectado e, ao tentar voltar, expõe o ESSID (ver [[Descobrir redes ocultas]]) e gera um novo handshake.

Coloque a interface em modo monitor e intercepte as redes próximas com [[Manipulando interface Wireless]].

## Deauth

```bash
sudo aireplay-ng -0 1000 -a 02:EB:D8:CD:35:9F wlan1mon
```

- `-0 1000`: envia 1000 frames de deauth.
- `-a`: BSSID do AP.
- Sem `-c`, o deauth vai para todos os clientes associados ao AP (broadcast).
- Para mirar um cliente específico, adicione `-c <MAC-do-cliente>`:

```bash
sudo aireplay-ng -0 1000 -a 02:EB:D8:CD:35:9F -c AA:BB:CC:DD:EE:FF wlan1mon
```

O MAC do cliente aparece na coluna `STATION` do `airodump-ng`. O deauth também é usado para capturar o handshake WPA/WPA2 e para testar a resistência da rede. Em redes com PMF (802.11w), o ataque é bloqueado.

## Filtro de MAC

Redes que usam filtro de MAC só aceitam dispositivos cadastrados. Como o MAC é facilmente falsificado, o filtro não é uma barreira real. O `macchanger` troca o endereço da interface:

```bash
sudo ifconfig wlan0 down
sudo macchanger -m 02:11:22:33:44:55 wlan0
sudo ifconfig wlan0 up
```

Confira com `macchanger -s wlan0` ou `ip link show wlan0`. Use isso apenas em laboratório ou em redes próprias: falsificar o MAC de outra pessoa pode violar os termos de uso e a lei.

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Descobrir redes ocultas]]
- [[Descobrindo SSID com BruteForce]]
- [[Manipulando interface Wireless]]
- [[Mac]]
- [[Wifite]]
