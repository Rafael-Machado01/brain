---
tags: [curso, wireless, solyd, redes-ocultas]
tipo: curso
fonte: "Solyd"
---

# Redes ocultas

Uma rede oculta não anuncia o ESSID nos beacons: o campo vem vazio (`<length: 0>` no `airodump-ng`). O BSSID continua visível, porque o AP precisa transmitir o seu MAC. O que está oculto é o nome da rede, não o AP.

Para descobrir o ESSID, é preciso esperar um cliente se conectar. Os frames de probe/associação carregam o nome da rede em claro, mesmo em redes WPA2 — o ESSID não faz parte da criptografia. No `airodump-ng`:

```bash
sudo airodump-ng -c 4 --bssid 02:EB:D8:CD:35:9F -w oculta wlan1mon
```

Quando um dispositivo tenta se conectar, o ESSID aparece na coluna `ESSID`.

Outra forma é forçar a reconexão com um deauth ([[Dauth]]) ou fazer brute force do SSID quando o padrão de nome é conhecido ([[Descobrindo SSID com BruteForce]]).

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Dauth|Deauth e filtro de MAC]]
- [[Descobrindo SSID com BruteForce]]
- [[Manipulando interface Wireless]]
- [[Mac]]
- [[Wifite]]
