#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <arpa/inet.h>
#include <unistd.h>

int main(){
    int sock = 0;
    if ((sock = socket(AF_INET,SOCK_STREAM,0) <0 ) {
        printf("Erro na criação do Socket")
        return -1
    }
}