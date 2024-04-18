import re

def parse_create_database(request, outputs):
    pattern = r'^\s*CREATE\s+DATABASE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-1, 'Error at creating database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = ['create database', database_name]
        outputs.append(output)

def parse_create_table(request, outputs):
    pattern = r'^\s*CREATE\s+TABLE\s+([a-zA-Z]\w*)\s*\(\s*(.+)\s*\)\s*$'
    match = re.match(pattern, request, re.IGNORECASE | re.DOTALL)
    if not match:
        output = [-2, 'Error at creating table: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        column_definitions = (match.group(2).split(','))[:-1]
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
                primary_key = unique_key = not_null_type = foreign_key = False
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
        output = ['create table', table_name, definitions]
        outputs.append(output)

def parse_create_index(request, outputs):
    pattern = r'^\s*CREATE\s+INDEX\s+([a-zA-Z]\w*)\s+ON\s+([a-zA-Z]\w*)\(\s*([a-zA-Z]\w*(?:,\s*[a-zA-Z]\w*)*)\)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-3, 'Error at creating new index: invalid pattern']
        outputs.append(output)
    else:
        index_name = match.group(1)
        table_name = match.group(2)
        attributes = match.group(3)
        attributes = re.sub(r'\s+', '', attributes)
        attributes = attributes.split(',')
        output = ['create index', index_name, table_name, attributes]
        outputs.append(output)

def parse_drop_database(request, outputs):
    pattern = r'^\s*DROP\s+DATABASE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-4, 'Error at dropping database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = ['drop database', database_name]
        outputs.append(output)

def parse_drop_table(request, outputs):
    pattern = r'^\s*DROP\s+TABLE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-5, 'Error at dropping table: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        output = ['drop table', table_name]
        outputs.append(output)

def parse_use_database(request, outputs):
    pattern = r'^\s*USE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, re.IGNORECASE)
    if not match:
        output = [-6, 'Error at use database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = ['use database', database_name]
        outputs.append(output)

def parse_insert_into(request, outputs):
    pattern = r'^\s*INSERT\s+INTO\s+([a-zA-Z]\w*)\s*\(([^)]+)\)\s+VALUES\s+\(([^)]+)\)\s*$'
    match = re.match(pattern, request,re.IGNORECASE)
    if not match:
        output = [-7, 'Error at insert into: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        attributes = re.split(r'\s*,\s*', match.group(2), re.IGNORECASE)
        for attribute in attributes:
            if not re.match(r'[A-Za-z]\w*', attribute, re.IGNORECASE):
                output = [-7, 'Error at insert into: invalid pattern']
                outputs.append(output)
                return
        values = re.split(r'\s*,\s*', match.group(3), re.IGNORECASE)
        if len(attributes) != len(values):
            output = [-7, 'Error at insert into: invalid pattern']
            outputs.append(output)
            return
        output = ['insert into', table_name, attributes, values]
        outputs.append(output)

def parse_delete_from(request, outputs):
    operators = {
        '=' : '$eq',
        '<' : '$lt',
        '>' : '$gt',
        '<>' : '$ne',
        '!=' : '$ne',
        '<=' : '$lte',
        '>=' : '$gte',
<<<<<<< HEAD
=======
        'not' : '$not'
>>>>>>> develop-bvim2209
    }
    pattern = r'^\s*DELETE\s+FROM\s+([a-zA-Z]\w*)\s+WHERE\s+(.*)\s*$'
    match = re.match(pattern, request,re.IGNORECASE)
    if not match:
        output = [-8, 'Error at delete from: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        conditions = re.split(r'\s*AND\s*', match.group(2), re.IGNORECASE)
        processed_conditions = []
        for condition in conditions:
            pattern = r'^\s*(not\s+)?([a-zA-Z]\w*)\s*(=|!=|<>|<|>|<=|>=)\s*(.+)\s*$'
            match = re.match(pattern, condition, re.IGNORECASE)
            if not match:
                output = [-8, 'Error at delete from: invalid pattern']
                outputs.append(output)
                return
<<<<<<< HEAD
            is_negated = (False if match.group(1) else True)
            attr_name = match.group(2)
            operator = operators[match.group(3)]
            value = match.group(4)
            processed_conditions.append((is_negated, attr_name, operator, value))
=======
            negation = match.group(1).lower() if match.group(1) else None
            attr_name = match.group(2)
            operator = operators[match.group(3)]
            value = match.group(4)
            if negation:
                print(negation)
                negation = re.sub(r'\s+$', '', negation)
                processed_conditions.append((operators[negation], attr_name, operator, value))
            else:
                processed_conditions.append((attr_name, operator, value))
>>>>>>> develop-bvim2209

        output = ['delete from', table_name, processed_conditions]
        outputs.append(output)


def handle_invalid_request(outputs):
    output = [-100, 'Error: invalid request']
    outputs.append(output)

def handle_missing_semicolon(outputs):
    output = [-101, 'Error: missing semicolon after request']
    outputs.append(output)

def handle_request(request, outputs):
    if re.match(r'^\s*CREATE\s+DATABASE\s+', request, re.IGNORECASE):
            parse_create_database(request, outputs)
    elif re.match(r'^\s*CREATE\s+TABLE\s+', request, re.IGNORECASE):
        parse_create_table(request, outputs)
    elif re.match(r'^\s*CREATE\s+INDEX\s+', request, re.IGNORECASE):
        parse_create_index(request, outputs)
    elif re.match(r'^\s*DROP\s+DATABASE\s+', request, re.IGNORECASE):
        parse_drop_database(request, outputs)
    elif re.match(r'^\s*DROP\s+TABLE\s+', request, re.IGNORECASE):
        parse_drop_table(request, outputs)
    elif re.match(r'^\s*USE\s+', request, re.IGNORECASE):
        parse_use_database(request, outputs)
    elif re.match(r'^\s*INSERT\s+INTO\s+', request, re.IGNORECASE):
        parse_insert_into(request, outputs)
    elif re.match(r'^\s*DELETE\s+FROM\s+', request, re.IGNORECASE):
        parse_delete_from(request, outputs)
    else:
        handle_invalid_request(outputs)

def parse_text(text_from_client):
    outputs = []
    text_from_client = re.sub(r'--.*', '', text_from_client)
    text_from_client = re.sub(r'/\*(?s:.*?)\*/', '', text_from_client)

    requests = re.findall(r'[^;]+;?', text_from_client)

    for request in requests:
        if not re.match(r'^\s*$', request, re.IGNORECASE):
            if (request[-1] != ';'):
                handle_missing_semicolon(outputs)
            else:
                handle_request(request[:-1], outputs)

<<<<<<< HEAD
<<<<<<< HEAD
    return outputs
=======
    return outputs

# sql = ''' 
#           INSERT INTO Alkalmazottak(AID, Nev, Fizetes) VALUES (345, 'Kiss Karoly', 1500);
#           INSERT INTO Alkalmazottak(AID, Nev, Fizetes) VALUES (345, 'Kiss Karoly', 1500);
#           '''
# parse_text(sql)
>>>>>>> develop-zsim2317
=======
    return outputs

text = '''
delete from Alkalmazottak WHERE Datum = '2007/04/01' AND Nev = 'Kiss Lajos' AND NOT Fizetes > 3000;
'''
print(parse_text(text))
>>>>>>> develop-bvim2209
