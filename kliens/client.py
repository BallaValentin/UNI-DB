from socket import *
import pickle
import gui_controller as gc

def get_info(info):
    serverName = 'localhost'
    serverPort = 5656
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    message = ('get', info)
    clientSocket.send(pickle.dumps(message))
    
    print('From Client:\n\n', f'get {info}')
    response = clientSocket.recv(1024)
    loaded_responses = pickle.loads(response)
    print('From Server:\n\n', loaded_responses)

    clientSocket.close()
    return loaded_responses

def get_current_database():
    return get_info('database name')

def get_tree_view():
    return get_info('tree view')

def update_tree_view(tree_view):
    gc.update_tree_view(tree_view, get_tree_view())

def update_current_database(label):
    gc.update_current_database(label, get_current_database())

def refresh_current_database_and_tree_view(label, tree_view):
    update_current_database(label)
    update_tree_view(tree_view)

def send_message(message):
    serverName = 'localhost'
    serverPort = 5656
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    message = ('command', message)
    clientSocket.send(pickle.dumps(message))
    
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