import re

commands = ['create', 'drop', 'use']
types = ['int', 'float', 'bit', 'varchar', 'date', 'datetime']
structures = ['database', 'table', 'index']
keytypes = ['primary_key', 'foreign key', 'uniq']

'''
output = [command_index, structure_index, structure_name, attr_list, attr_type_list, attr_len_list, ref_tables, ref_attrs]
'''

outputs = []

def handle_commands(request_command, request):
    request_structure = request.split()[1]

    if request_command == 'create':
        if request_structure not in structures:
            print(f'Error: {request_structure} invalid structure')
        else:
            requested_structure_name = request.split()[2]
            print(f'Structure: {request_structure}')
            if not request.endswith(';'):
                print('Request must end with `;`')
            if request_structure == 'database':
                 requested_structure_name = requested_structure_name[:-1]
                 print(f'Name: {requested_structure_name}')
                 output = [0, 0, requested_structure_name, [], [], [], [], []]
                 outputs.append(output)
            elif request_structure == 'table':
                print(f'Name: {requested_structure_name}')
                output = [0, 1, requested_structure_name, [], [], [], [], []]
                outputs.append(output)
            else:
                print(f'Name: {requested_structure_name}')
                output = [0, 2, requested_structure_name, [], [], [], [], []]
                outputs.append(output)
    elif request_command == 'drop':
        if request_structure not in ['database', 'table']:
            print(f'Error: {request_structure} invalid structure')
        else:
            requested_structure_name = request.split()[2]
            print(f'Structure: {request_structure}')
            if not request.endswith(';'):
                print('Request must end with `;`')
                return
            requested_structure_name = requested_structure_name[:-1]
            print(f'Name: {requested_structure_name}')
            if request_structure == 'database':
                 output = [0, 0, requested_structure_name, [], [], [], [], []]
                 outputs.append(output)
            else:
                output = [0, 1, requested_structure_name, [], [], [], [], []]
                outputs.append(output)
    elif request_command == 'use':
        requested_structure_name = request.split()[1]
        print(f'Structure: database')
        if not request.endswith(';'):
            print('Request must end with `;`')
            return
        requested_structure_name = requested_structure_name[:-1]
        print(f'Name: {requested_structure_name}')
        output = [2, 0, requested_structure_name, [], [], [], [], []]
        outputs.append(output)

def parse_text(text_from_client):
    text_from_client = text_from_client.lower()

    text_from_client = re.sub('--.*', '', text_from_client)
    text_from_client = re.sub('/\*(?s:.*?)\*/', '', text_from_client)
    text_from_client = re.sub(r'\s+', ' ', text_from_client)
    text_from_client = re.sub('; ', ';', text_from_client)

    print(text_from_client)
    requests = text_from_client.split(';')
    requests = requests[:-1]
    requests = [request + ';' for request in requests]

    print('Client sent the following requests: ')

    for request in requests:
        #print(f'Request: {request}')
        
        request_command = request.split()[0]
        if request_command not in commands:
            print(f'Error: {request_command} (invalid command)')
            return
        print(f'Command used in request: {request_command}', )
        handle_commands(request_command, request)

    return outputs
        

text_from_client = """
        CREATE DATABASE Jatekforgalmazas;
        USE Jatekforgalmazas;

        --Letrehozzuk a markak tablat
        CREATE TABLE Markak (
            MarkaID INT UNIQUE PRIMARY KEY,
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

        DROP TABLE Termek; 
        DROP DATABASE Jatekforgalmazas;
        """
parse_text(text_from_client)