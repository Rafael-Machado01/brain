---
tags: [curso, wireless, solyd, bruteforce, ssid, mdk4, cracken]
tipo: curso
fonte: "Solyd"
---

# Descobrindo o SSID com brute force

## Cenário

A rede alvo não anuncia o ESSID. O `airodump-ng` mostra apenas o tamanho do nome oculto (`<length: 9>`):

![[Pasted image 20261223145215.png]]

A rede escondida é a `F0:9F:C2:6A:88:26`, no canal 11, com `<length: 9>`. As redes do laboratório seguem o padrão `wifi-<palavra>`; então vamos gerar uma wordlist de candidatos com 9 caracteres e testá-los com o `mdk4`.

## Gerando a wordlist com cracken

Instalação:

```bash
sudo apt install cargo
cargo install cracken
echo 'export PATH="$HOME/.cargo/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

A partir da wordlist `common.txt` do Fern WiFi, geramos candidatos no padrão `wifi-...`:

```bash
cracken -w /usr/share/wordlists/fern-wifi/common.txt "wifi-?w1" -o wifi-list.txt
```

Depois criamos a smartlist e filtramos só as palavras com 9 caracteres:

```bash
cracken create -f wifi-list.txt --smartlist smart-list.txt
awk 'length($0) == 9' smart-list.txt > wifi-9.txt
```

No laboratório, os arquivos gerados ficaram em `bruteforce/`:

- `wifi-list.txt` — saída do `cracken` com os candidatos;
- `smart-list.txt` — smartlist intermediária;
- `wifi-9.txt` — candidatos finais com 9 caracteres, usados no `mdk4`.

## Brute force com mdk4

```bash
sudo apt install mdk4
```

Coloque a interface em modo monitor (a `wlan60` do laboratório):

```bash
sudo ifconfig wlan60 down
sudo iwconfig wlan60 mode monitor
sudo ifconfig wlan60 up
```

O modo `p` do `mdk4` envia probe requests com os SSIDs candidatos e observa a resposta do AP:

```bash
sudo mdk4 wlan60 p -t F0:9F:C2:6A:88:26 -f wifi-9.txt
```

```text
Waiting for a beacon frame from target to get its SSID length.
SSID length is 9
Trying SSID: wifi-HPP1
Packets sent:      1 - Speed:    1 packets/sec
Probe Response from target AP with SSID wifi-free
Job's done, have a nice day :)
```

O AP respondeu ao probe de `wifi-free`: o ESSID oculto era esse.

## Se conectando à rede

Configuração `free-wifi.conf` para uma rede aberta (`bruteforce/free-wifi.conf`):

```ini
network={
    ssid="wifi-free"
    key_mgmt=NONE
    scan_ssid=1
}
```

```bash
sudo wpa_supplicant -D nl80211 -i wlan60 -c free-wifi.conf
```

Em outro terminal, peça um IP com o `dhclient`:

```bash
sudo dhclient wlan60
ifconfig wlan60
```

```text
wlan60: flags=867<UP,BROADCAST,NOTRAILERS,RUNNING,PROMISC,ALLMULTI>  mtu 1500
        inet 192.168.16.13  netmask 255.255.255.0  broadcast 192.168.16.255
        ether 4e:b6:7a:45:c1:99  txqueuelen 1000  (Ethernet)
```

Com o IP `192.168.16.13`, a rota da rede aparece no `route`:

```text
Destino         Roteador        MáscaraGen.  Opções Métrica Ref Uso Iface
192.168.16.0    0.0.0.0         255.255.255.0 U      0     0   0  wlan60
```

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Descobrir redes ocultas]]
- [[Dauth|Deauth e filtro de MAC]]
- [[Manipulando interface Wireless]]
- [[Laboratório]]
