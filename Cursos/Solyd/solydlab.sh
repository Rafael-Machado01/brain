#!/bin/bash
# Sobe, para e limpa o laboratório Solyd WiFi.
# Uso: ./solydlab.sh {start|stop|clean}

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$SCRIPT_DIR/Wireless/solydwifilab"

start_lab() {
    echo "Iniciando Solyd WiFi Lab..."
    cd "$PROJECT_DIR" || { echo "Diretório não encontrado: $PROJECT_DIR"; exit 1; }
    sudo docker compose up -d
}

stop_lab() {
    echo "Parando Solyd WiFi Lab..."
    cd "$PROJECT_DIR" || { echo "Diretório não encontrado: $PROJECT_DIR"; exit 1; }
    sudo docker compose down
}

remove_interfaces() {
    echo "Parando o laboratório antes da limpeza..."
    cd "$PROJECT_DIR" || { echo "Diretório não encontrado: $PROJECT_DIR"; exit 1; }
    sudo docker compose down || return 1

    echo "Removendo interfaces Wi-Fi virtuais..."

    if lsmod | grep -q '^mac80211_hwsim'; then
        if sudo modprobe -r mac80211_hwsim; then
            echo "Interfaces virtuais removidas!"
        else
            echo "Não foi possível remover o módulo."
            echo "Verifique se algum processo ainda está utilizando as interfaces."
            return 1
        fi
    else
        echo "O módulo mac80211_hwsim já está descarregado."
    fi

    echo
    echo "Interfaces restantes:"
    iw dev
}

case "$1" in
    start)
        start_lab
        ;;
    stop)
        stop_lab
        ;;
    clean|limpar)
        remove_interfaces
        ;;
    *)
        echo "Uso: $0 {start|stop|clean|limpar}"
        exit 1
        ;;
esac
