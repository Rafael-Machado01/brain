---
tags: [curso, rcon, solyd, nmap, portscan]
tipo: curso
fonte: "Solyd"
---

# Nmap

## Scan básico

```bash
nmap 127.0.0.1
```

```text
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-17 18:53 -0300
Nmap scan report for localhost (127.0.0.1)
Host is up (0.0000060s latency).
Not shown: 998 closed tcp ports (reset)
PORT     STATE SERVICE
22/tcp   open  ssh
4000/tcp open  remoteanything

Nmap done: 1 IP address (1 host up) scanned in 0.13 seconds
```

## Com range

```bash
nmap 127.0.0.1 -p 1-3000
```

## Ou apenas portas específicas

```bash
nmap 127.0.0.1 -p 22,80,443
```

## Scan de rede /24

```bash
nmap 192.168.1.0/24
```

```text
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-17 18:56 -0300
Stats: 0:00:03 elapsed; 254 hosts completed (1 up), 1 undergoing SYN Stealth Scan
SYN Stealth Scan Timing: About 0.99% done
Stats: 0:00:04 elapsed; 254 hosts completed (1 up), 1 undergoing SYN Stealth Scan
SYN Stealth Scan Timing: About 0.99% done
Nmap scan report for 192.168.1.1
Host is up (0.0021s latency).
Not shown: 996 filtered tcp ports (no-response)
PORT     STATE SERVICE
22/tcp   open  ssh
53/tcp   open  domain
80/tcp   open  http
1900/tcp open  upnp
MAC Address: 00:EB:D8:CE:35:9F (Mercusys Technologies)

Nmap scan report for 192.168.1.108
Host is up (0.000031s latency).
Not shown: 998 filtered tcp ports (no-response)
PORT     STATE SERVICE
22/tcp   open  ssh
4000/tcp open  remoteanything

Nmap done: 256 IP addresses (2 hosts up) scanned in 14.98 seconds
```

## Lista específica de IPs

```bash
nmap -iL lista_ips.txt
```

## Vendo versão de serviços

```bash
nmap -sV 127.0.0.1
```

```text
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-17 18:59 -0300
Nmap scan report for localhost (127.0.0.1)
Host is up (0.0000020s latency).
Not shown: 998 closed tcp ports (reset)
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 10.6p2 Debian 1 (protocol 2.0)
4000/tcp open  http    Golang net/http server
```

## Links relacionados

- [[NetCat - Capturando banners]]
- [[Scanners de rede]]
- [[WAF IDS IPS]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
