import sql_commands
import sql_parser
from socket import *
import pickle
from icecream import ic

database_in_use = None

def process_message(message_from_client):
    global database_in_use
    processed_message = 0
    processed_messages = sql_parser.parse_text(message_from_client)
    response = []
    for processed_message in processed_messages:
        if processed_message[0] == 'create database':
            response.append(sql_commands.create_database(processed_message[1]))
        elif processed_message[0] == 'create table':
            response.append(sql_commands.create_table(database_in_use, processed_message[1], processed_message[2]))
        elif processed_message[0] == 'create index':
            response.append(sql_commands.create_index(database_in_use, processed_message[1], processed_message[2], processed_message[3]))
        elif processed_message[0] == 'drop database':
            response.append(sql_commands.drop_database(processed_message[1]))
        elif processed_message[0] == 'drop table':
            response.append(sql_commands.drop_table(database_in_use, processed_message[1]))
        elif processed_message[0] == 'insert into':
            response.append(sql_commands.insert_into(database_in_use, processed_message[1], processed_message[2], processed_message[3]))
        elif processed_message[0] == 'delete from':
            response.append(sql_commands.delete_from(database_in_use, processed_message[1], processed_message[2]))
        elif processed_message[0] == 'select from':
            response.append(sql_commands.select_from(database_in_use, processed_message[1][0], processed_message[1][1], processed_message[2], processed_message[3], processed_message[4]))
        elif processed_message[0] == 'use database':
            sql_response = sql_commands.use_database(processed_message[1], database_in_use)
            if sql_response[0] == 0:
                database_in_use = sql_response[3]
            response.append(sql_response)
            
        else:
            response.append((-2, 'The command is not implemented yet'))
    return response

def handle_get_request(message):
    if message == 'database name':
        return database_in_use
    elif message == 'tree view':
        return sql_commands.get_treeview()
    elif not database_in_use:
        return (1, 'No database in use')
    elif message == 'database tables':
        return sql_commands.get_database_tables(database_in_use)
    elif len(message) > 1:
        if message[0] == 'table details':
            if database_in_use:
                return (0, sql_commands.get_table_attributes(message[1], database_in_use))
            else:
                return (-1, f'No database is selected in getting the attributes of the table {message[1]}')
        elif message[0] == 'table primary key':
            return (0, sql_commands.get_table_primary_key(message[1], database_in_use))
                

def main():
    # process_message(text_from_client)

    servername = "localhost"
    serverPort = 5656
    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverSocket.bind((servername, serverPort))
    serverSocket.listen(1)
    print ("The server is ready to receive")
    while True:
        connectionSocket, addr = serverSocket.accept()

        data = b""
        while True:
            chunk = connectionSocket.recv(4096)
            if not chunk:
                break
            data += chunk

        connectionSocket.close()
        connectionSocket, addr = serverSocket.accept()
        
        # message = pickle.loads(connectionSocket.recv(4096))
        message = pickle.loads(data)
        if message[0] == 'get':
            response = handle_get_request(message[1])
        elif message[0] == 'command':
            response = process_message(message[1])
        
        # ic('Sending: \n\n', response)
        dumped_message = pickle.dumps(response)

        connectionSocket.send(dumped_message)
        connectionSocket.close()

if __name__ == '__main__':
    main()



text_from_client = """
        CREATE DATABASE Jatekforgalmazas;
        USE Jatekforgalmazas;

        --Letrehozzuk a markak tablat
        CREATE TABLE Markak (
            MarkaID INT UNIQUE PRIMARY KEY NOT NULL,
            Nev VARCHAR(10),
            AlapitasiDatum DATE,
        );

        /*
        Letrehozzuk a termek tablat
        */
        CREATE TABLE Termek (
            TermekID INT PRIMARY KEY,
            Nev VARCHAR(100),
            MarkaID INT FOREIGN KEY REFERENCES Markak (MarkaID),
            Tomeg FLOAT,
            GyartasiIdo DATETIME,
        );

        CREATE TABLE Uzletek (
            UzletID INT PRIMARY KEY,
            Nev VARCHAR(20),
        );

        CREATE TABLE TermekUzletben (
            TermekID INT FOREIGN KEY REFERENCES Termek (TermekID),
            UzletID INT FOREIGN KEY REFERENCES Uzletek (UzletID),
        );

        CREATE INDEX myIndex ON Uzletek(Nev, UzletID);

        DROP TABLE Termek; 
        --DROP DATABASE Jatekforgalmazas;
        """
