---
tags: [curso, wireless, solyd, laboratorio, docker]
tipo: curso
fonte: "Solyd"
---

# Laboratório Solyd WiFi

O curso usa o `solydwifilab`, um laboratório Docker com APs e clientes simulados. Ele permite praticar captura, deauth, WEP, WPA e WPS sem depender de redes reais.

## Estrutura

```text
solydwifilab/
├── docker-compose.yml
├── cracked.json          ← resultado do Wifite (gerado)
├── logsAP/               ← logs dos APs (hostapd, dnsmasq etc.)
├── logsClient/           ← logs dos clientes (wpa_supplicant etc.)
└── solydwifilab.tar      ← export do laboratório (~1,6 GB)
```

O `solydwifilab.tar`, os logs e o `cracked.json` ficam apenas no disco local e são ignorados pelo Git.

## Subindo o laboratório

```bash
cd solydwifilab
docker compose up -d
```

O `docker-compose.yml` do curso:

```yaml
version: '3.4'
services:
  aps:
    image: solydwifi_aps:latest
    restart: unless-stopped
    container_name: SolydWiFiLab-APs
    volumes:
      - /lib/modules:/lib/modules
      - ./logsAP:/root/logs/
    network_mode: host #NETNS
    privileged: true #NETNS

  clients:
    image: solydwifi_clients:latest
    restart: unless-stopped
    container_name: SolydWiFiLab-Clients
    volumes:
      - /lib/modules:/lib/modules
      - ./logsClient:/root/logs/
    depends_on:
      - aps
    network_mode: host #NETNS
    privileged: true #NETNS
```

O compose espera as imagens `solydwifi_aps:latest` e `solydwifi_clients:latest`, que acompanham o laboratório do curso. A linha `version` é ignorada pelo Compose v2 (gera apenas um aviso).

## Script de apoio

O script `Cursos/Solyd/solydlab.sh` automatiza o ciclo do laboratório:

```bash
./solydlab.sh start   # sobe os containers
./solydlab.sh stop    # para os containers
./solydlab.sh clean   # para e remove as interfaces virtuais
```

Ele resolve o caminho do laboratório a partir da própria localização, então funciona mesmo se o vault estiver em outro diretório.

## Aviso

- `privileged: true` e `network_mode: host` dão aos containers acesso ao kernel e à rede do host. Rode o laboratório em uma VM isolada, nunca na máquina principal.
- Use os ataques apenas nas redes simuladas do laboratório ou em redes próprias/autorizadas.

## Links relacionados

- [[Cursos/Solyd/Wireless/_index|Wireless — índice]]
- [[Wifite]]
