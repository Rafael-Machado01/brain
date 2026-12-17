import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    server.bind(("0.0.0.0", 4443))
    server.listen(5)
    print("Waiting..")
    client_socket, address = server.accept()
    print("Recive from:" + address[0])
    data = client_socket.recv(1024).decode()
    print(data)
    server.close()
except Exception as error:
    print("Erro: {}".format(error))

