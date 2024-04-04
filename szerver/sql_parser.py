import re

commands = ['create', 'drop', 'use']
types = ['int', 'float', 'bit', 'varchar', 'date', 'datetime']
database_objects = ['database', 'table', 'index']
keytypes = ['primary_key', 'foreign key', 'uniq']

'''
output = [command_index, structure_index, structure_name, attr_list, attr_type_list, attr_len_list, null_list
            primary_key_list, foreign_key_list, unique_key_list, ref_tables, ref_attrs]
'''

outputs = []

def parse_create_database(request):
    pattern = r'^\s*CREATE\s+DATABASE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-1, 'Error at creating database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = [0, 0, database_name]
        outputs.append(output)

def parse_create_table(request):
    pattern = r'^\s*CREATE\s+TABLE\s+([a-zA-Z]\w*)\s*\(\s*(.+)\s*\)\s*$'
    match = re.match(pattern, request, re.IGNORECASE | re.DOTALL)
    if not match:
        output = [-2, 'Error at creating table: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        column_definitions = match.group(2).split(',')
        definitions = []
        for column_definition in column_definitions:
            pattern = r'^\s*([a-zA-Z]\w*)\s+(INT|VARCHAR|FLOAT|DATETIME|BIT|DATE)(\(\s*\d+\s*\))?((?:\s+(?:PRIMARY\s+KEY|UNIQUE|NULL|NOT\s+NULL|FOREIGN\s+KEY\s+REFERENCES\s+[a-zA-Z]\w*\s*\(\s*[a-zA-Z]\w*\s*\)))*)\s*$'
            match = re.match(pattern, column_definition, re.IGNORECASE)
            if not match:
                output = [-20, 'Error at column definition: invalid pattern']
                outputs.append(output)
                return
            else:
                attr_name = match.group(1)
                attr_type = match.group(2)
                attr_len = match.group(3).strip('()') if match.group(3) else None
                attributes = match.group(4)
                primary_key = unique_key = not_null_type = False
                ref_table = ref_attr = None
                if attributes:
                    primary_key = 'PRIMARY KEY' in attributes
                    unique_key = 'UNIQUE' in attributes
                    not_null_type = 'NOT NULL' in attributes
                    foreign_key = 'FOREIGN KEY' in attributes
                if foreign_key:
                    foreign_key_match = re.search(r'REFERENCES\s+([a-zA-Z]\w*)\s*\(\s*([a-zA-Z]\w*)\s*\)', attributes)
                    if foreign_key_match:
                        ref_table = foreign_key_match.group(1)
                        ref_attr = foreign_key_match.group(2)
                definition = (
                    attr_name,
                    attr_type,
                    attr_len,
                    primary_key,
                    unique_key,
                    not_null_type,
                    foreign_key,
                    ref_table,
                    ref_attr
                )
                definitions.append(definition)
        output = [0, 1, table_name, definitions]
        outputs.append(output)

def parse_create_index(request):
    pattern = r'^\s*CREATE\s+INDEX\s+([a-zA-Z]\w*)\s+ON\s+([a-zA-Z]\w*)\(\s*([a-zA-Z]\w*(?:,\s*[a-zA-Z]\w*)*)\)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-3, 'Error at creating new index: invalid pattern']
        outputs.append(output)
    else:
        index_name = match.group(1)
        table_name = match.group(2)
        attributes = match.group(3).split(',')
        output = [0, 2, index_name, table_name, attributes]
        outputs.append(output)

def parse_drop_database(request):
    pattern = r'^\s*DROP\s+DATABASE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-4, 'Error at dropping database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = [1, 0, database_name]
        outputs.append(output)

def parse_drop_table(request):
    pattern = r'^\s*DROP\s+TABLE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-5, 'Error at dropping table: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        output = [1, 1, table_name]
        outputs.append(output)

def parse_use_database(request):
    pattern = r'^\s*USE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-6, 'Error at use database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = [1, 0, database_name]
        outputs.append(output)

def handle_invalid_request():
    output = [-100, 'Error: invalid request']
    outputs.append(output)

def handle_request(request):
    if re.match(r'^\s*CREATE\s+DATABASE\s+', request, re.IGNORECASE):
            parse_create_database(request)
    elif re.match(r'^\s*CREATE\s+TABLE\s+', request, re.IGNORECASE):
        parse_create_table(request)
    elif re.match(r'^\s*CREATE\s+INDEX\s+', request, re.IGNORECASE):
        parse_create_index(request)
    elif re.match(r'^\s*DROP\s+DATABASE\s+', request, re.IGNORECASE):
        parse_drop_database(request)
    elif re.match(r'^\s*DROP\s+TABLE\s+', request, re.IGNORECASE):
        parse_drop_table(request)
    elif re.match(r'^\s*USE\s+', request, re.IGNORECASE):
        parse_use_database(request)
    else:
        handle_invalid_request()

def parse_text(text_from_client):
    text_from_client = re.sub(r'--.*', '', text_from_client)
    text_from_client = re.sub(r'/\*(?s:.*?)\*/', '', text_from_client)

    requests = text_from_client.split(';')
    requests = requests[:-1]

    for request in requests:
        handle_request(request)

    return outputs
        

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
        DROP DATABASE Jatekforgalmazas;
        """
parse_text(text_from_client)