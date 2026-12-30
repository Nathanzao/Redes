from socket import *
import threading

def receber_mensagens(minhaThread):
    while True:
        try:
            msg = minhaThread.recv(1024).decode('utf-8')
            
            if not msg:
                print("\nConexão encerrada pelo servidor.")
                minhaThread.close()
                break
            
            # Imprime a msg que chegou.
            print(f"\n{msg}")
            
        except Exception as e:
            # Captura erro caso a thread principal feche o socket (ex: ao digitar FIM)
            break
    



def iniciarComServidor():

    serverName = '127.0.0.1'
    serverPort = 1200

    clientSocket = socket(AF_INET, SOCK_STREAM)

    try:
        clientSocket.connect((serverName, serverPort)) # Como clientSocket.connect não retorna True, não da pra usar IF-ELSE.
        nome = input("Digite seu nome para entrar no chat: ")
        clientSocket.send(nome.encode('utf-8'))
    except:
        print(f"Erro. Não foi possível conectar ao servidor.")
        return

    thread_rec = threading.Thread(target=receber_mensagens, args=(clientSocket,))
    thread_rec.daemon = True
    thread_rec.start()

    while True:
        msg = input('Digite a msg ou "END" para sair: ')

        if msg == 'END':
            print('Encerrando conexao com o server...')
            clientSocket.close()
            break

        clientSocket.send(msg.encode('utf-8'))


iniciarComServidor()