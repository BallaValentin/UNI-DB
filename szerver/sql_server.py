import sql_commands
import sql_parser
import socket

database_in_use = None

def process_message(message_from_client):
    global database_in_use
    processed_messages = sql_parser.parse_text(message_from_client)
    for processed_message in processed_messages:
        if processed_message[0] == 'create database':
            sql_commands.create_database(processed_message[1])
        elif processed_message[0] == 'create table':
            sql_commands.create_table(database_in_use, processed_message[1], processed_message[2])
        elif processed_message[0] == 'create index':
            sql_commands.create_index(database_in_use, processed_message[1], processed_message[2], processed_message[3])
        elif processed_message[0] == 'drop database':
            sql_commands.drop_database(processed_message[1])
        elif processed_message[0] == 'drop table':
            sql_commands.drop_table(database_in_use, processed_message[1])
        elif processed_message[0] == 'insert into':
            sql_commands.drop_table(database_in_use, processed_message[1], processed_message[2], processed_messages[3])
        elif processed_message[0] == 'delete_from':
            sql_commands.drop_table(database_in_use, processed_message[1], processed_message[2])
        elif processed_message[0] == 'use database':
            if not database_in_use:
                database_in_use = processed_message[1]
            else:
                print(f'Database {database_in_use} is currently in use')
        else:
            print(processed_message[1])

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
process_message(text_from_client)