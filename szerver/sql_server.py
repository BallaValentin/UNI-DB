import sql_commands
import sql_parser
from socket import *
import pickle

database_in_use = None

def process_message(message_from_client):
    global database_in_use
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
        elif processed_message[0] == 'use database':
            if not database_in_use:
                response.append((0, f'Database {database_in_use} is currently in use was switched to {processed_message[1]}', 'use database', processed_message[1]))
                database_in_use = processed_message[1]
            else:
                response.append((1, f'Database {database_in_use} is currently in use', 'use database', processed_message[1]))
        else:
            print(processed_message[1])
            response.append((-2, 'The command is not implemented yet'))
    return response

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

        message = connectionSocket.recv(4096).decode()
        if(message == 'get database name'):
            if(database_in_use):
                connectionSocket.send(database_in_use.encode())
                connectionSocket.close()
            else:
                connectionSocket.send(''.encode())
                connectionSocket.close()
        else:
            response = process_message(message)
            print("Sending: \n\n", response)
            
            dumped_message = pickle.dumps(response)
            print('\n\n',dumped_message)

            connectionSocket.send(dumped_message)
            connectionSocket.close()
        if message == "exit\n":
            break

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