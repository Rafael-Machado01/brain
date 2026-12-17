---
tags: [curso, python, solyd, websocket, json]
tipo: curso
fonte: "Solyd"
---

# WebSocket — Bot Bitcoin

## O que é

Diferente de uma requisição HTTP comum (cliente pede, servidor responde e encerra), um WebSocket mantém uma conexão aberta e bidirecional. O servidor pode empurrar mensagens em tempo real; por isso é usado para cotações, trades, chats e notificações.

O arquivo `05-Bot_Bitcoin/main.py` se conecta ao WebSocket da Bitstamp e acompanha o canal `live_trades_btcusd`.

## Estrutura com `websocket-client`

```python
import json
import websocket

def onOpen(ws):
    ws.send(json.dumps({
        "event": "bts:subscribe",
        "data": {"channel": "live_trades_btcusd"},
    }))

def onMessage(ws, message):
    mensagem = json.loads(message)
    price = mensagem["data"]["price"]
    print(price)

def onError(ws, error):
    print("erro:", error)

ws = websocket.WebSocketApp(
    "wss://ws.bitstamp.net/",
    on_open=onOpen,
    on_message=onMessage,
    on_error=onError,
)
ws.run_forever()
```

- `WebSocketApp` recebe callbacks: `on_open` ao conectar, `on_message` a cada mensagem, `on_error` em falha e `on_close` ao encerrar.
- `run_forever()` mantém o loop de eventos bloqueante até a conexão fechar.
- A mensagem chega como texto JSON; `json.loads` transforma em dicionário Python.

## Regra do bot no código do curso

```python
if price > 45000:
    vender()
elif price < 43000:
    comprar()
else:
    print("Aguardar")
```

No arquivo original, `comprar()` e `vender()` são apenas `pass` (esqueleto); o bot só imprime o preço e a decisão.

## Pontos de atenção

- O código original usa `sslopt={"cert_reqs": ssl.CERT_NONE}`, que desliga a verificação do certificado TLS. Em código real, não desative: conexões `wss://` devem validar o certificado do servidor.
- Mensagens de controle (confirmação de inscrição, erro, heartbeats) podem não ter `data.price`; acesse com `.get()` ou verifique o tipo do evento antes.
- Trate reconexão e timeout: `run_forever` encerra se a conexão cair; bibliotecas costumam oferecer opções de reconexão e `ping_interval`.
- Valores de compra e venda estão fixos no código; num bot real, regras ficariam em configuração e seriam testadas separadamente.

## Como validar

```bash
cd Cursos/Solyd/Python/05-Bot_Bitcoin
./bin/python main.py
```

Deve imprimir os preços recebidos do canal de trades até você interromper com `Ctrl+C` (requer internet). O venv do módulo já tem `websocket-client` instalado.

## Links relacionados

- [[Consumo de API com requests]]
- [[Tratamento de Exceções em Python]]
