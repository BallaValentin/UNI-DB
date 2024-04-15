from socket import *
import pickle
import gui_controller as gc

def get_database_in_use_name():
    serverName = 'localhost'
    serverPort = 5656
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    clientSocket.send('get database name'.encode())
    
    print('From Client:\n\n', 'get database name')
    response = clientSocket.recv(1024).decode()
    print('From Server:\n\n', response)

    clientSocket.close()
    return response

def send_message(message):
    serverName = 'localhost'
    serverPort = 5656
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    clientSocket.send(message.encode())
    
    print('From Client:\n\n', message)
    response = clientSocket.recv(1024)
    loaded_responses = pickle.loads(response)
    print('From Server:\n\n')

    for response in loaded_responses:
        print(response)
    
    clientSocket.close()
    return loaded_responses

def process_response(responses, output, label_current_database):
    print('\nPROCESSING RESPONSE\n')
    for response in responses:
        # print(response)
        if(response[0] == -2):
            print('WRONG COMMAND')
            gc.concat_output(output, response[1])
        elif(response[0] == -1):
            print('ERROR')
            gc.concat_output(output, response[1])
        elif(response[0] == 1):
            print('Okay')
            gc.concat_output(output, response[1])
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
            gc.update_current_database(label_current_database, response[3])
        else:
            print('Got no parsing')
            gc.concat_output(output, response[1])