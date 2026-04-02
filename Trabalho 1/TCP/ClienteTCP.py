from socket import *

serverName = '127.0.0.1' # IP do próprio computador (localhost)
serverPort = 1200        # Porta do Server

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))
#Tentamos conectar ao server. Nesse momento, estamos aguardando o accept.

while True:
    mensagem = input('Digite a mensagem ou "END" para sair: ')

    clientSocket.send(mensagem.encode('utf-8'))
    #Enviamos a mensagem já em bytes.

    if mensagem == 'END':
        print('Encerrando conexao com o server...')
        clientSocket.close()
        break

    mensagemRecebida = clientSocket.recv(1024)
    #Recebemos a mensagem do server.
    print('Resposta recebida do servidor: ', mensagemRecebida.decode('utf-8'))
