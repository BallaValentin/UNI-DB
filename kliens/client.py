from socket import *
import pickle
import gui_controller as gc

def send_message(message):
    serverName = 'localhost'
    serverPort = 5656
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    clientSocket.send(message.encode())
    
    print('From Client:\n\n', message)
    response = clientSocket.recv(1024)
    loaded_responses = pickle.loads(response)
    print('From Server:\n\n', loaded_responses)
    
    clientSocket.close()
    return loaded_responses

def process_response(responses, output):
    for response in responses:
        if(response[0] != 0):
            print('ERROR ', response[1])
        elif response[2] == 'create database':
            gc.concat_output(output, response[1])
        elif response[2] == 'create table':
            gc.concat_output(output, response[1])
        elif response[2] == 'create index':
            gc.concat_output(output, response[1])
        elif response[2] == 'drop database':
            gc.concat_output(output, response[1])
        elif response[2] == 'drop table':
            gc.concat_output(output, response[1])
        elif response[2] == 'use database':
            gc.concat_output(output, response[1])
        else:
            gc.concat_output(output, response[1])