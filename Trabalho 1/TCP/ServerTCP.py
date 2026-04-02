from socket import * #Importando todas as bibliotecas nativa de redes do Python, a SOCKETS.
serverPort = 1200 #Nossa porta.

serverSocket = socket(AF_INET, SOCK_STREAM) #Definimos que usaremos o IPv4 (AF_INET) e TCP (SOCK_STREAM)
serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1) #Comando para conseguimos usar a porta rápido.
serverSocket.bind(('', serverPort)) #Estamos dizendo que na porta 1200 do computador, receberemos dados de qualquer rede ('')

serverSocket.listen(1) #Coloca o servidor em modo de escuta. Definimos uma fila com no máximo 1 conexão.
print("Servidor esta preparado.")

while True:
    connectionSocket, EnderecoCliente = serverSocket.accept()
    #Estamos criando um SOCKET só para o novo cliente. Não precisamos do EnderecoCliente por ser TCP, mas guardamos.


    #Precisamos desse loop para ficar apenas em 1 cliente.
    while True:
        mensagem = connectionSocket.recv(1024).decode('utf-8')
        #Recebemos a mensagem e guardamos. "1024" é o tamanho do buffer. "Decode", decodificamos dos bytes para string (encode('utf-8'))

        if mensagem == 'END':
            print('Encerrando a conexao.')
            break

        mensagemModificada = mensagem[::-1]
        #Invertemos os caracteres da string

        connectionSocket.send(mensagemModificada.encode('utf-8'))
        #Transformamos em bytes novamente e enviamos

    connectionSocket.close()