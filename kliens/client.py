from socket import *
import pickle
import gui_controller as gc
from icecream import ic

def connect_to_server():
    serverName = 'localhost'
    serverPort = 5656
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    return clientSocket

def send_and_close_connection(clientSocket, message):
    # ic('From Client: sending', message)
    # ic('From Client: sending')
    clientSocket.send(pickle.dumps(message))
    clientSocket.close()
    clientSocket = connect_to_server()
    data = b""
    while True:
        chunk = clientSocket.recv(4096)
        if not chunk:
            break
        data += chunk
    loaded_responses = pickle.loads(data)
    # ic('From Server: ', loaded_responses)
    # ic('From Server: receiving')
    clientSocket.close()
    return loaded_responses

def get_info(info):
    clientSocket =  connect_to_server()
    message = ('get', info)
    info = send_and_close_connection(clientSocket, message)
    return info

def send_message(message):
    clientSocket =  connect_to_server()
    message = ('command', message)
    response = send_and_close_connection(clientSocket, message)
    return response

def get_current_database():
    return get_info('database name')

def get_tree_view():
    return get_info('tree view')

def get_table_attributes(table_name):
    return get_info(('table details', table_name))

def get_table_attributes_names(table_name):
    attributes = get_table_attributes(table_name)
    if attributes[0]:
        return attributes
    return (0, [attribute[1][1]['display name'] for attribute in attributes[1]])

def get_table_primary_key(table_name):
    return get_info(('table primary key', table_name))

def get_database_tables():
    return get_info('database tables')


def get_select_from(table_name):
    query = f'SELECT * FROM {table_name};'
    return send_message(query)

def update_tree_view(tree_view, icons):
    gc.update_tree_view(tree_view, get_tree_view(), icons)

def update_current_database(label):
    gc.update_current_database(label, get_current_database())

def refresh_current_database_and_tree_view(label, tree_view, icons):
    update_current_database(label)
    update_tree_view(tree_view, icons)

def process_response(responses, output, label_current_database, show_select_from_tree, show_select_from):
    for response in responses:
        if(response[0] == -2):
            # print('WRONG COMMAND')
            gc.concat_output(output, response[1])
        elif(response[0] == -1):
            # print('ERROR')
            gc.concat_output(output, response[1])
        elif(response[0] == 1 or response[0] == 0):
            # print('Okay')
            gc.concat_output(output, response[1])
        elif(response[0] == 200):
            # print('Got select from')
            result = gc.show_select_result(response[1], show_select_from_tree, output)
            if result:
                show_select_from()
        elif len(response) > 2:
            # print('Got no parsing')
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
            # print('Got no parsing')
            gc.concat_output(output, response[1])