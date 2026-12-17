import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("google.com",80))

client.send(b"GET / HTTP/1.1\nHost: www.gooogle.com\n\n\n")

response = client.recv(100024).decode()

print(response)