import re

def parse_create_database(request, outputs):
    pattern = r'^\s*CREATE\s+DATABASE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, flags=re.IGNORECASE)
    if not match:
        output = [-1, 'Error at creating database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = ['create database', database_name]
        outputs.append(output)

def parse_create_table(request, outputs):
    pattern = r'^\s*CREATE\s+TABLE\s+([a-zA-Z]\w*)\s*\(\s*(.+)\s*\)\s*$'
    match = re.match(pattern, request, flags=re.IGNORECASE | re.DOTALL)
    if not match:
        output = [-2, 'Error at creating table: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        column_definitions = (match.group(2).split(','))[:-1]
        definitions = []
        for column_definition in column_definitions:
            pattern = r'^\s*([a-zA-Z]\w*)\s+(INT|VARCHAR|FLOAT|DATETIME|BIT|DATE)(\(\s*\d+\s*\))?((?:\s+(?:PRIMARY\s+KEY|UNIQUE|NULL|NOT\s+NULL|FOREIGN\s+KEY\s+REFERENCES\s+[a-zA-Z]\w*\s*\(\s*[a-zA-Z]\w*\s*\)))*)\s*$'
            match = re.match(pattern, column_definition, flags=re.IGNORECASE)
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
    match = re.match(pattern, request, flags=re.IGNORECASE)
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
    match = re.match(pattern, request, flags=re.IGNORECASE)
    if not match:
        output = [-4, 'Error at dropping database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = ['drop database', database_name]
        outputs.append(output)

def parse_drop_table(request, outputs):
    pattern = r'^\s*DROP\s+TABLE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, flags=re.IGNORECASE)
    if not match:
        output = [-5, 'Error at dropping table: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        output = ['drop table', table_name]
        outputs.append(output)

def parse_use_database(request, outputs):
    pattern = r'^\s*USE\s+([a-zA-Z]\w*)\s*$'
    match = re.match(pattern, request, flags=re.IGNORECASE)
    if not match:
        output = [-6, 'Error at use database: invalid pattern']
        outputs.append(output)
    else:
        database_name = match.group(1)
        output = ['use database', database_name]
        outputs.append(output)

def parse_insert_into(request, outputs):
    pattern = r'^\s*INSERT\s+INTO\s+([a-zA-Z]\w*)\s*\(([^)]+)\)\s+VALUES\s+\(([^)]+)\)\s*$'
    match = re.match(pattern, request,flags=re.IGNORECASE)
    if not match:
        output = [-7, 'Error at insert into: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        attributes = re.split(r'\s*,\s*', match.group(2), flags=re.IGNORECASE)
        # print(f'ATTRIBUTES: {attributes}')
        for attribute in attributes:
            if not re.match(r'[A-Za-z]\w*', attribute, flags=re.IGNORECASE):
                output = [-7, 'Error at insert into: invalid pattern']
                outputs.append(output)
                return
        values = re.split(r'\s*,\s*', match.group(3), flags=re.IGNORECASE)
        # print(f'VALUES: {values}')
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
        'not' : '$not'
    }
    pattern = r'^\s*DELETE\s+FROM\s+([a-zA-Z]\w*)\s+WHERE\s+(.*)\s*$'
    match = re.match(pattern, request,flags=re.IGNORECASE)
    if not match:
        output = [-8, 'Error at delete from: invalid pattern']
        outputs.append(output)
    else:
        table_name = match.group(1)
        conditions = re.split(r'\s*AND\s*', match.group(2), flags=re.IGNORECASE)
        processed_conditions = []
        for condition in conditions:
            pattern = r'^\s*(not\s+)?([a-zA-Z]\w*)\s*(<>|!=|<=|>=|<|>|=)\s*(.+)\s*$'
            match = re.match(pattern, condition, flags=re.IGNORECASE)
            if not match:
                output = [-8, 'Error at delete from: invalid pattern']
                outputs.append(output)
                return
            negation = match.group(1).lower() if match.group(1) else None
            attr_name = match.group(2)
            operator = operators[match.group(3)]
            value = match.group(4)
            if negation:
                # print(negation)
                negation = re.sub(r'\s+$', '', negation)
                processed_conditions.append((attr_name, operators[negation], operator, value))
            else:
                processed_conditions.append((attr_name, operator, value))

        output = ['delete from', table_name, processed_conditions]
        outputs.append(output)

def parse_select_from(request, outputs):
    aliases = {}
    operators = {
        '=': '$eq',
        '<': '$lt',
        '>': '$gt',
        '<>': '$ne',
        '!=': '$ne',
        '<=': '$lte',
        '>=': '$gte',
        'not': '$not'
    }
    
    # Updated pattern to handle table aliases
    pattern = r'^(?P<SELECT>SELECT)\s+(?P<attributes>.*?)\s+(?P<FROM>FROM)\s+(?P<table>[a-zA-Z]\w*)(?:\s+AS\s+(?P<alias>[a-zA-Z]\w*))?(?P<join_and_conditions>(?:\s+INNER\s+JOIN\s+[a-zA-Z]\w*(?:\s+AS\s+[a-zA-Z]\w*)?\s+ON\s+[^;]+)*)(?:(?:\s+WHERE\s+(?P<conditions>.*?))|(?:(?:\s+GROUP\s+BY\s+(?P<group_by>[a-zA-Z0-9_,\s]+))(?:\s+HAVING\s+(?P<having>.*?))?))?\s*;?$'

    match = re.match(pattern, request, re.IGNORECASE | re.VERBOSE)
    
    if not match:
        output = [-8, 'Error at select: invalid pattern']
        outputs.append(output)
        return

    select_clause = match.group('attributes').strip()
    table_name = match.group('table').strip()
    table_alias = match.group('alias').strip() if match.group('alias') else None
    if(match.group('alias')):
        aliases[table_alias] = table_name
    else:
        aliases[table_name] = table_name

    join_clause = ''
    where_clause = ''
    if match.group('join_and_conditions'):
        condition = re.split(r'WHERE', match.group('join_and_conditions'), flags=re.IGNORECASE)
        join_clause = condition[0]
        where_clause = condition[1]
    else:
        where_clause = match.group('conditions')
    group_by = match.group('group_by')
    having_clause = match.group('having')

    if select_clause == '*':
        attributes = ['*']
    else:
        attributes = []
        attr_pattern = r'^\s*((?P<aggregation>(?:(?:AVG)|(?:SUM)|(?:COUNT)|(?:MIN)|(?:MAX)))\((?P<name1>[a-zA-Z]\w*(?:\.[a-zA-Z]\w*)?)\)|(?P<name2>[a-zA-Z]\w*(?:\.[a-zA-Z]\w*)?))(?:\s+AS\s+(?P<alias>[a-zA-Z]\w*))?\s*$'
        for attr in select_clause.split(','):
            attr_match = re.match(attr_pattern, attr.strip(), re.IGNORECASE)
            if attr_match:
                if attr_match.group('aggregation'):
                        attr_aggregate = attr_match.group('aggregation')
                        attr_name = attr_match.group('name1')
                        attr_alias = attr_match.group('alias') if attr_match.group('alias') else attr_name
                        attributes.append((attr_name, attr_alias, attr_aggregate))
                else:
                    attr_name = attr_match.group('name2')
                    attr_alias = attr_match.group('alias') if attr_match.group('alias') else attr_name
                    attributes.append((attr_name, attr_alias, None))
            else:
                if re.match(r'\s*COUNT\s*\(\s*\*\s*\)\s*$', attr.strip(), flags=re.IGNORECASE):
                    attributes.append(('*', 'COUNT'))
                else:
                    output = [-8, f'Error at select: invalid attribute pattern "{attr.strip()}"']
                    outputs.append(output)
                    return

    processed_conditions = []
    
    if where_clause:
        conditions = re.split(r'\s+AND\s+', where_clause, flags=re.IGNORECASE)
        for condition in conditions:
            pattern = r'^\s*(not\s+)?([a-zA-Z]\w*(?:\.[a-zA-Z]\w*)?)\s*(<>|>=|<=|!=|=|<|>)\s*(.+)\s*$'
            match = re.match(pattern, condition.strip(), re.IGNORECASE)
            if not match:
                output = [-8, f'Error at select: invalid condition pattern "{condition}"']
                outputs.append(output)
                return
            negation = match.group(1).lower() if match.group(1) else None
            attr_name = match.group(2)
            operator = operators[match.group(3)]
            value = match.group(4).strip().strip("'")
            if negation:
                negation = re.sub(r'\s+$', '', negation)
                processed_conditions.append((attr_name, operators[negation], operator, value))
            else:
                processed_conditions.append((attr_name, operator, value))
    number_of_joins = { 'number of joins' : 0 }
    table_joins = None
    if join_clause:
        table_joins = {}
        joins_string = ''.join(join_clause)
        joins = re.split(r'\s+INNER\s+JOIN\s+', joins_string)[1:]
        number_of_joins = { 'number of joins' : len(joins) }
        join_pattern = r'(?P<table>[a-zA-Z]\w*)(?:\s+AS\s+(?P<alias>[a-zA-Z]\w*))?\s+ON\s+(?P<condition>.*)'
        i = 0
        for join in joins:
            i += 1
            table_joins[i] = {}
            processed_join_conditions = []
            # ic(join)
            match = re.match(join_pattern, join)
            if not match:
                output = [-8, f'Error at select: invalid join pattern "{join}"']
                outputs.append(output)
                return
            join_table_name = match.group('table')
            join_table_alias = match.group('alias')
            table_joins[i]['table'] = join_table_name
            table_joins[i]['alias'] = join_table_alias
            if(match.group('alias')):
                aliases[join_table_alias] = join_table_name
            else:
                aliases[join_table_name] = join_table_name
            conditions_clause = match.group('condition')
            # ic(table_name, table_alias, conditions_clause)
            conditions = re.split(r'\s+AND\s+', conditions_clause, flags=re.IGNORECASE)
            for condition in conditions:
                pattern = r'^\s*(not\s+)?([a-zA-Z]\w*(?:\.[a-zA-Z]\w*)?)\s*(<>|>=|<=|!=|=|<|>)\s*(.+)\s*$'
                match = re.match(pattern, condition.strip(), re.IGNORECASE)
                if not match:
                    output = [-8, f'Error at select: invalid join condition pattern "{condition}"']
                    outputs.append(output)
                    return
                negation = match.group(1).lower() if match.group(1) else None
                attr_name = match.group(2)
                operator = operators[match.group(3)]
                value = match.group(4).strip().strip("'")
                if negation:
                    negation = re.sub(r'\s+$', '', negation)
                    processed_join_conditions.append((attr_name, operators[negation], operator, value))
                else:
                    processed_join_conditions.append((attr_name, operator, value))
            table_joins[i]['conditions'] = processed_join_conditions
    having_conditions = []
    if having_clause:
        conditions = re.split(r'\s+AND\s+', having_clause, flags=re.IGNORECASE)
        for condition in conditions:
            pattern = r'^\s*(not\s+)?((?:(?:AVG)|(?:SUM)|(?:COUNT)|(?:MIN)|(?:MAX))\([a-zA-Z]\w*\)|[a-zA-Z]\w*(?:\.[a-zA-Z]\w*)?)\s*(<>|>=|<=|!=|=|<|>)\s*(.+)\s*$'
            match = re.match(pattern, condition.strip(), re.IGNORECASE)
            if not match:
                output = [-8, f'Error at select: invalid condition pattern "{condition}"']
                outputs.append(output)
                return
            negation = match.group(1).lower() if match.group(1) else None
            attr_name = match.group(2)
            operator = operators[match.group(3)]
            value = match.group(4).strip().strip("'")
            pattern2 = r'^(?P<aggregation>(?:(?:AVG)|(?:SUM)|(?:COUNT)|(?:MIN)|(?:MAX)))\((?P<attribute>[a-zA-Z]\w*)\)$'
            match = re.match(pattern2, attr_name)
            aggregation = match.group('aggregation')
            attribute = match.group('attribute')
            if negation:
                negation = re.sub(r'\s+$', '', negation)
                having_conditions.append((attribute, aggregation, operators[negation], operator, value))
            else:
                having_conditions.append((attribute, aggregation, operator, value))
    group_by_attributes = [attr.strip() for attr in group_by.split(',')] if group_by else None

    output = ['select from', (table_name, table_alias), attributes, processed_conditions, aliases, number_of_joins, table_joins, group_by_attributes, having_conditions ]
    outputs.append(output)

def handle_invalid_request(outputs):
    output = [-100, 'Error: invalid request']
    outputs.append(output)

def handle_missing_semicolon(outputs):
    output = [-101, 'Error: missing semicolon after request']
    outputs.append(output)

def handle_request(request, outputs):
    if re.match(r'^\s*CREATE\s+DATABASE\s+', request, flags=re.IGNORECASE):
            parse_create_database(request, outputs)
    elif re.match(r'^\s*CREATE\s+TABLE\s+', request, flags=re.IGNORECASE):
        parse_create_table(request, outputs)
    elif re.match(r'^\s*CREATE\s+INDEX\s+', request, flags=re.IGNORECASE):
        parse_create_index(request, outputs)
    elif re.match(r'^\s*DROP\s+DATABASE\s+', request, flags=re.IGNORECASE):
        parse_drop_database(request, outputs)
    elif re.match(r'^\s*DROP\s+TABLE\s+', request, flags=re.IGNORECASE):
        parse_drop_table(request, outputs)
    elif re.match(r'^\s*USE\s+', request, flags=re.IGNORECASE):
        parse_use_database(request, outputs)
    elif re.match(r'^\s*INSERT\s+INTO\s+', request, flags=re.IGNORECASE):
        parse_insert_into(request, outputs)
    elif re.match(r'^\s*DELETE\s+FROM\s+', request, flags=re.IGNORECASE):
        parse_delete_from(request, outputs)
    elif re.match(r'^\s*SELECT\s+(.*)\s+FROM\s+', request, flags=re.IGNORECASE):
        parse_select_from(request, outputs)
    else:
        handle_invalid_request(outputs)

def parse_text(text_from_client):
    outputs = []
    text_from_client = re.sub(r'--.*', '', text_from_client)
    text_from_client = re.sub(r'/\*(?s:.*?)\*/', '', text_from_client)

    requests = re.findall(r'[^;]+;?', text_from_client)

    for request in requests:
        if not re.match(r'^\s*$', request, flags=re.IGNORECASE):
            if (request[-1] != ';'):
                handle_missing_semicolon(outputs)
            else:
                handle_request(request[:-1], outputs)
    return outputs
