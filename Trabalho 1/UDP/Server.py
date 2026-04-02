from socket import * #Importando todas as bibliotecas nativa de redes do Python, a SOCKETS.
serverPort = 1200 #Nossa porta.

serverSocket = socket(AF_INET, SOCK_DGRAM) #Definimos que usaremos o IPv4 (AF_INET) e UDP (SOCK_GRAM)
serverSocket.bind(('', serverPort)) #Estamos dizendo que na porta 1200 do computador, receberemos dados de qualquer rede ('')

print("Servidor esta preparado.")

while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    #"message" vai receber o conteúdo de dados enviado; "clientAddres" vai pegar o IP/PORTA de onde veio a mensagem.
    #2048 é o tamanho do buffer da mensagem e "recvfrom" é o método para ler isso.
    modifiedMessage = message.decode().upper()
    #"decode" vai decodificar a mensagem e "upper" é só pra modificar um pouco ela.
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)
    #A função sendto pega esses bytes e atira de volta para o endereço.