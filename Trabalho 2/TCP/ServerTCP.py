from socket import * 
import threading
import sys



clientes = {} # Criando a lista de clientes.
def broadcast(msg, remetente_socket): # Função para mandar msg para todos.
    for nome, socket_cliente in clientes.items():
        if socket_cliente != remetente_socket:
            try:
                socket_cliente.send(msg.encode('utf-8'))
            except:
                print("Error.")
                pass

def clienteThreading(conexao, endereco):
    cliente_registrou = False # Pode dar problema de variável não iniciada na hora de tratar o nome, caso o usuário não insira ele.
    try:
        nome_cliente = conexao.recv(1024).decode('utf-8')
        clientes[nome_cliente] = conexao
        cliente_registrou = True
        
        print(f"[{nome_cliente}] conectou a partir de {endereco}")
        broadcast(f"{nome_cliente} entrou no chat! ---", conexao)

        # Vamos executar um loop infinito igual ao trabalho 1, só que apenas para esse cliente.
        while True:
            msg = conexao.recv(1024).decode('utf-8')
            
            # Se a msg vier vazia, significa que o cliente chamou o close().
            if not msg:
                break

            # 1 Verificação de Unicast.
            if msg.startswith('/p '):
                # Quebra a string em até 3 pedaços: /p, Destinatario, msg
                divisoes = msg.split(' ', 2) 
                
                if len(divisoes) >= 3: # Tem que ter no mínimo 3 divisoes a msg.
                    destinatario = divisoes[1]
                    msg_privada = divisoes[2]


                    # resultado: ['/p', 'Maria', 'Olá, tudo bem?']
                    #  índice:     [0]     [1]        [2]


                    # Verifica se o usuário existe antes de mandar.
                    if destinatario in clientes:
                        socket_destino = clientes[destinatario]
                        texto_envio = f"Privado de {nome_cliente}: {msg_privada}"
                        socket_destino.send(texto_envio.encode('utf-8'))
                    else:
                        erro = f"Servidor: O usuário {destinatario} não existe."
                        conexao.send(erro.encode('utf-8'))
            else:
                # 2 Se não for comando Unicast é Broadcast.
                texto_envio = f"{nome_cliente}: {msg}"
                broadcast(texto_envio, conexao)
    
    finally:
        if cliente_registrou: # Garante implicitamente que exista um cliente com esse nome na lista.
            del clientes[nome_cliente]
            print(f"--- {nome_cliente} saiu do chat ---")
            broadcast(f"--- {nome_cliente} saiu do chat ---", conexao)
        
        
        conexao.close()


def mainThreading():
    serverPort = 1200
    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    serverSocket.bind(('', serverPort))

    serverSocket.listen(5) # Agora existe fila de até 5 clientes.
    print("Servidor de CHAT esta preparado.")

    while True:
        connectionSocket, EnderecoCliente = serverSocket.accept()

        nova_thread = threading.Thread(target=clienteThreading, args=(connectionSocket, EnderecoCliente))
        nova_thread.start()

mainThreading()