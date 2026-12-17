### LAN
Local Area Network
Rede Local

### WLAN
Wide Area Network


#### Camadas - Kurose Model

![[Pasted image 20261216214011.png]]

###  IP - Internet Protocol
Conjunto de regras.
Endereço lógico de cada dispositivo, facilitando a comunicação.

![[Pasted image 20261216214209.png]]

IPv4
- Public IP
- Private IP
- 32 bits

IPv6
- 128bits


### DHCP - Dynamic Host Configuration Protocol
Ele decide qual será o seu IP.
Padrão em LAN ele fará 192.168.1.x
x vai de 2 a 255

![[Pasted image 20261216214622.png]]

### NAT - Network Address Translation


![[Pasted image 20261216215012.png]]

O Client manda a fonte e o destino. 
O NAT acessa a fonte

Por que? Na WLAN os dispositivos da LAN tem o mesmo ip publico, quem sabe quem pediu é o NAT

### ARP - Address Resolution Protocol

![[Pasted image 20261216215245.png]]

Cada dispositivo de rede tem o endereço MAC

O ARP é quem identifica os endereços MAC

### UDP - User Datagram Protocol
Ele envia e não precisa de conexão ele apenas envia.
- 8 bits
- Sem recuperação de erros
- Não reenvia pacotes perdidos
- Sem controle

## TCP - Transmission Control Protocol
Ele exige uma resposta de como foi recebido o pacote
- 20bits
- Reenvia pacotes até ser aceitado
- Mantém pacotes em ordem
- 3 way Handshake
	Ele confirma antes de enviar o pacote, criando a conexão

### DNS - Domain Name Server
Livro de endereços, ele pesquisa o ip pelo nome
Google.com -> 10.10.10.10

![[Pasted image 20261216220030.png|558]]

### Aplicações - Portas

![[Pasted image 20261216220339.png]]
