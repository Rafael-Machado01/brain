import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


try:    
    while True:
        msg = input("Digite a mensagem:")
        client.sendto(msg.encode(), ("127.0.0.1", 80))
        data, sender = client.recvfrom(1024)
        print(sender[0] + ":" + data.decode())
except:
    print("erro de conexão")
