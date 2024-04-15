from socket import *
import pickle

def send_message(message):
    serverName = 'localhost'
    serverPort = 5656
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    clientSocket.send(message.encode())
    
    print('From Client:\n\n', message)
    response = clientSocket.recv(1024)
    loaded_message = pickle.loads(response)
    print('From Server:\n\n', loaded_message)
    
    clientSocket.close()