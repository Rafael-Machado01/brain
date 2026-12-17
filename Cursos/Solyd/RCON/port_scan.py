import socket
import sys

host= input("Digite a host que deseja:")
popular_ports=[21,22,23,25,80,443,445,8000,8080,8443,3306,139,135]

for port in popular_ports:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.settimeout(0.5)
    status_code = client.connect_ex((host, port))

    if status_code == 0:
        print("[+] {} open".format(port))
    else:
        print("[-] {} closed".format(port))
