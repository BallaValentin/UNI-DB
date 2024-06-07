import dateutil.parser
import xml_manager
import mongo_manager
import re
import dateutil
import os
import tempfile
from icecream import ic

DATABASES_ROOT = './DataBases.xml'

def create_database(database_name):
    return xml_manager.add_database(DATABASES_ROOT, database_name)

def create_table(database_name, table_name, table_definitions):
    output_message = xml_manager.add_table(DATABASES_ROOT, table_name, database_name)
    for definition in table_definitions:
        attr_list = [definition[1]]
        if definition[2]:
            attr_list.append(definition[2])
        attr_list.append(str(int(not definition[5])))
        xml_manager.add_attribute(DATABASES_ROOT, definition[0], table_name, database_name, attr_list)
        if definition[3]:
            xml_manager.add_primary_key(DATABASES_ROOT, definition[0], table_name, database_name)
        if definition[4]:
            xml_manager.add_unique_key(DATABASES_ROOT, definition[0], table_name, database_name)
        if definition[6]:
            xml_manager.add_foreign_key(DATABASES_ROOT, definition[0], table_name, database_name, definition[8], definition[7])
    return output_message

def create_index(database_name, index_name, ref_table_name, ref_attributes):
    return xml_manager.add_index(DATABASES_ROOT, index_name, database_name, ref_table_name, ref_attributes)

def drop_database(database_name):
    _, _, database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)
    mongo_manager.drop_database(database_display_name)
    return xml_manager.remove_database(DATABASES_ROOT, database_name)

def drop_table(database_name, table_name):
    _, _, table_display_name = xml_manager.get_table_display_name(DATABASES_ROOT, table_name, database_name)
    _, _, database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)
    status_code, message = xml_manager.remove_table(DATABASES_ROOT, table_name, database_name)
    if status_code == 0:
        mongo_manager.drop_table(database_display_name, table_display_name)
    return (status_code, message)

def get_treeview():
    return xml_manager.get_treeview(DATABASES_ROOT)

def get_database_tables(database_name):
    return xml_manager.get_database_tables(DATABASES_ROOT, database_name)

def get_table_attributes(table_name, database_name):
    table_attributes = xml_manager.get_table_attributes(DATABASES_ROOT, table_name, database_name)
    # ic('Detailing: ',table_attributes)
    if table_attributes[0]:
        return table_attributes
    table_attributes_detailed = []
    for attr_name in table_attributes[1]:
        # ic('curr: ', attr_name)
        attr_info = xml_manager.get_attr_info(DATABASES_ROOT, attr_name, table_name, database_name)
        table_attributes_detailed.append((attr_name, attr_info))
        # ic('current:', table_attributes_detailed)
    return table_attributes_detailed

def insert_into(database_name, table_name, attr_names, value_list):
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    if not xml_manager.table_exists(DATABASES_ROOT, table_name, database_name)[0]:
        return (-1, f'Table {table_name} doesn`t exist')
    if len(attr_names) > len(set(attr_names)):
        return (-1, 'Error at insert into: duplicate attributes')
    attributes = zip(attr_names, value_list)
    attributes = sorted(attributes, key=lambda x: x[0])
    attr_names, attr_values = zip(*attributes)
    attr_names, attr_values = list(attr_names), list(attr_values)
    attribute_info = {}
    _, _, table_display_name = xml_manager.get_table_display_name(DATABASES_ROOT, table_name, database_name)
    _, _, database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)
    _, index_file_names, index_files = xml_manager.get_index_files(DATABASES_ROOT, table_name, database_name)

    for attr_name, attr_value in zip(attr_names, attr_values):
        if not xml_manager.attribute_exists(DATABASES_ROOT, attr_name, table_name, database_name)[0]:
            return (-1, f'Error at insert into:  {table_name} has no attributes named {attr_name}')
        (_, attr_info) = xml_manager.get_attr_info(DATABASES_ROOT, attr_name, table_name, database_name)
        attribute_info[attr_name] = attr_info
        if(attr_info['type'] == 'VARCHAR' or attr_info['type'] == 'CHAR'):
            pattern = r'\'[^\']*\''
            if not re.match(pattern, attr_value):
                return (-1, f'Error at insert into: incorrect char value')         
            length = int(attr_info['length'])
            if(length < len(attr_value[1:(-1)])):
                return (-1, f'Error at insert into: value too long')
        elif(attr_info['type'] == 'INT'):
            pattern = r'^(0|-?[1-9][0-9]*)$'
            if not re.match(pattern, attr_value):
                return (-1, f'Error at insert into: incorrect int value')
        elif(attr_info['type'] == 'FLOAT'):
            pattern = r'^(0|-?0[.][0-9]*|-?[1-9][0-9]*([.][0-9]*)?)$'
            if not re.match(pattern, attr_value):
                return (-1, f'Error at insert into: incorrect float value')
        elif(attr_info['type'] == 'DATE'):
            pattern = r'^[0-9]{4}-[0-9]{2}-[0-9]{2}$'
            if not re.match(pattern, attr_value[1:(-1)]):
                return (-1, f'Error at insert into: incorrect date value')
            try:
                if not dateutil.parser.parse(attr_value[1:(-1)]):
                    return (-1, f'Error at insert into: incorrect date value')
            except ValueError:
                return (-1, f'Error at insert into: incorrect date value')
        elif(attr_info['type'] == 'DATETIME'):
            pattern = r'^[0-9]{4}-[0-9]{2}-[0-9]{2}\s+[0-9]{2}:[0-9]{2}(:[0-9]{2})?$'
            if not re.match(pattern, attr_value[1:(-1)]):
                return (-1, f'Error at insert into: incorrect datetime value')
            try:
                if not dateutil.parser.parse(attr_value[1:(-1)]):
                    return (-1, f'Error at insert into: incorrect datetime value')
            except ValueError:
                return (-1, f'Error at insert into: incorrect datetime value')
            
    for attr_name, attr_value in zip(attr_names, attr_values):
        if attribute_info[attr_name]['unique'] and not attribute_info[attr_name]['primary key']:
            pattern = r'\'[^\']*\''
            if re.match(pattern, attr_value):
                value = str(attr_value[1:(-1)])
            else:
                value = str(attr_value)
            if mongo_manager.unique_value_exists(database_name, table_name, attr_name, value):
                return (1, f'Failed to insert: {attr_name} must be unique')
        elif attribute_info[attr_name]['primary key']:
            if(attribute_info[attr_name]['type'] == 'INT'):
                value = int(attr_value)
            elif(attribute_info[attr_name]['type'] == 'FLOAT'):
                value = float(attr_value)
            else:
                value = str(attr_value[1:(-1)])
            if mongo_manager.primary_value_exists(database_name, table_name, value):
                return (1, f'Failed to insert: {attr_name} primary key must be unique')
         
    primary_key_value = None

    for attr_name, attr_value in zip(attr_names, attr_values):
        if attribute_info[attr_name]['primary key']:
            if(attribute_info[attr_name]['type'] == 'INT'):
                primary_key_value = int(attr_value)
            if(attribute_info[attr_name]['type'] == 'FLOAT'):
                primary_key_value = float(attr_value)
            break
    
    values = []
    names = []

    for attr_name, attr_value in zip(attr_names, attr_values):
        if not attribute_info[attr_name]['primary key']:
            pattern = r'\'[^\']*\''
            if re.match(pattern, attr_value):
                values.append(str(attr_value[1:(-1)]))
                names.append(attr_name)
            else:
                values.append(str(attr_value))
                names.append(attr_name)

    mongo_manager.insert_into(database_display_name, table_display_name, primary_key_value, names, values, attribute_info, index_file_names, index_files)

    return (0, f'New values have been succesfully inserted into {table_name}')

def delete_from(database_name, table_name, conditions):
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    if not xml_manager.table_exists(DATABASES_ROOT, table_name, database_name)[0]:
        return (-1, f'Table {table_name} doesn`t exist')
    _, _, table_display_name = xml_manager.get_table_display_name(DATABASES_ROOT, table_name, database_name)
    _, _, database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)
    _, index_file_names, index_files = xml_manager.get_index_files(DATABASES_ROOT, table_name, database_name)
    primary_key_name = None
    for i in range (len(conditions)):
        attr_name = conditions[i][0]
        if not xml_manager.attribute_exists(DATABASES_ROOT, attr_name, table_name, database_name):
            return (-1, f'{attr_name} not an attribute of {table_name}')
        (_, attr_info) = xml_manager.get_attr_info(DATABASES_ROOT, attr_name, table_name, database_name)
        if(attr_info['type'] == 'INT'):
            tmp = list(conditions[i])
            tmp[-1] = int(conditions[i][-1])
            conditions[i] = tuple(tmp)
        if(attr_info['type'] == 'FLOAT'):
            tmp = list(conditions[i])
            tmp[-1] = float(conditions[i][-1])
            conditions[i] = tuple(tmp)
        if(attr_info['primary key']):
            primary_key_name = attr_name
            tmp = list(conditions[i])
            tmp[0] = '_id'
            conditions[i] = tuple(tmp)
    if primary_key_name:
        if mongo_manager.delete_from(database_display_name, table_display_name, conditions, primary_key_name, index_file_names, index_files):
            return (0, f'Requested values have been succesfully removed from {table_name}')
        else:
           return (-1, f'Requested values could not be removed from {table_name}, because it`s still referenced by other tables') 

def use_database(database_name, database_in_use):
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)[2]
    if database_in_use is None:
        return (0, f'Database {database_in_use} is currently in use was switched to {database_name}', 'use database', database_display_name)
    if database_in_use.upper() == database_name.upper():
        return (0, f'Database {database_in_use} stayed the same: {database_name}', 'use database', database_display_name)
    return (0, f'Database {database_in_use} is currently in use was switched to {database_name}', 'use database', database_display_name)

############################################### SELECT FROM ###############################################
def uppercase_inner_dict_keys(d):
    uppercased_dict = {}
    for key, value in d.items():
        if isinstance(value, dict):
            value = {k.upper(): v for k, v in value.items()}
        uppercased_dict[key] = value
    return uppercased_dict

def merge_dicts(dict1, dict2):
    dict1_upper = uppercase_inner_dict_keys(dict1)
    dict2_upper = uppercase_inner_dict_keys(dict2)
    merged_dict = dict1_upper.copy()
    for key, value in dict2_upper.items():
        if key in merged_dict and isinstance(merged_dict[key], dict) and isinstance(value, dict):
            merged_dict[key] = merge_dicts(merged_dict[key], value)
        else:
            merged_dict[key] = value
    return merged_dict

def get_parent_table(attr_name, table_name, table_aliases):
    current_table_name = ''
    curr_attr_name = attr_name.split('.')
    if len(curr_attr_name) > 2:
        return (-1, f'{curr_attr_name[0]} has wrong table parent')
    if len(curr_attr_name) == 2:
        current_table_name = curr_attr_name[0]
        curr_attr_name = curr_attr_name[1]
        if current_table_name in table_aliases.keys():
            current_table_name = table_aliases[current_table_name]
        else:
            return (-1, f'{current_table_name} is not an alias or a table reference in {attr_name}')
    if len(curr_attr_name) == 1:
        [curr_attr_name] = curr_attr_name
        current_table_name = table_name

    return (0,(current_table_name, curr_attr_name))

def get_exist_parent_table(database_name, attr_name, table_name, table_aliases):
    parent_table = get_parent_table(attr_name, table_name, table_aliases)
    if parent_table[0]:
        return parent_table
    current_table_name, current_attr_name = parent_table[1]
    if not xml_manager.attribute_exists(DATABASES_ROOT, current_attr_name, current_table_name, database_name)[0]:
        return (-1, f'{current_attr_name} not an attribute of {current_table_name}')
    return (0, (current_table_name, current_attr_name))

def process_attributes(attributes, table_name, database_name, table_aliases):
    processed_attributes = {}
    for attribute in attributes:
        current_names = get_exist_parent_table(database_name, attribute[0], table_name, table_aliases)
        if current_names[0]:
            return current_names
        alias = attribute[1]
        current_table_name, current_attr_name = current_names[1]
        if current_table_name not in processed_attributes.keys():
            processed_attributes[current_table_name] = {}
        # processed_attributes[current_table_name].append((current_table_name, current_attr_name, alias))
        processed_attributes[current_table_name][current_attr_name.upper()] = alias
    return (0, processed_attributes)

def get_table_attributes_without_primary_key(table_name, database_name):
    attributes =  xml_manager.get_table_attributes(DATABASES_ROOT, table_name, database_name)[1]
    primary_key = xml_manager.get_table_primary_key(DATABASES_ROOT, table_name, database_name)[1]
    attributes.remove(primary_key)
    return attributes

def get_table_primary_key(table_name, database_name):
    return xml_manager.get_table_primary_key(DATABASES_ROOT, table_name, database_name)[1]


def get_all_info_table(table_name, database_name):
    _, _, table_display_name = xml_manager.get_table_display_name(DATABASES_ROOT, table_name, database_name)
    _, _, database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)
    attributes_star = sorted(get_table_attributes_without_primary_key(table_name, database_name))
    attributes_star = list(zip([table_name for _ in range(len(attributes_star))], attributes_star, attributes_star))
    primary_key = get_table_primary_key(table_name, database_name)
    entries = mongo_manager.select_star_from(database_display_name, table_display_name)
    return [attributes_star, primary_key, entries]

def get_info_table(table_name, database_name):
    _, _, table_display_name = xml_manager.get_table_display_name(DATABASES_ROOT, table_name, database_name)
    _, _, database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)
    attributes = sorted(get_table_attributes_without_primary_key(table_name, database_name))
    primary_key = get_table_primary_key(table_name, database_name)
    entries = mongo_manager.select_star_from(database_display_name, table_display_name)

    return (0, [attributes, primary_key, entries])

def check_conditions(record, conditions):
    # ic(record)
    # ic(conditions)
    for condition in conditions:
        # ic(condition)
        attr_name, operator, value = condition
        attr_name = attr_name.upper()
        check = 0
        if type(value) == type(1.0):
            check = float(record[attr_name])
        elif type(value) == type(int(1)):
            check = int(record[attr_name])
        if operator == '$eq' and not check == value:
            return False
        elif operator == '$lt' and not check < value:
            return False
        elif operator == '$gt' and not check > value:
            return False
        elif operator == '$ne' and not check != value:
            return False
        elif operator == '$lte' and not check <= value:
            return False
        elif operator == '$gte' and not check >= value:
            return False
        elif operator == '$not' and check == value:
            return False
    return True

def process_raw_data(entries, attributes, all_attributes, primary_key, table_name):
    processed_data = []
    current_attributes = sorted([attr_name for attr_name, alias in all_attributes[table_name].items() if alias != '_id'])
    labeled_attributes = {}
    for i in range(len(current_attributes)):
        for j in range(len(attributes)):
            if current_attributes[i] == attributes[j]:
                labeled_attributes[current_attributes[i]] = j
    for entry in entries:
        values = entry['value'].split('#')
        record = {current_attributes[i]: values[labeled_attributes[current_attributes[i]]] for i in range(len(current_attributes))}
        if primary_key.upper() in all_attributes[table_name].keys():
            record[primary_key] = entry['_id']
        processed_data.append(record)
    return processed_data

def process_and_save_data(data, conditions):
    # ic(data)
    # ic(conditions)
    processed_data = {}
    temp_file = tempfile.NamedTemporaryFile(delete=False, mode='w')
    temp_file_name = temp_file.name
    for record in data:
        temp_file.write(str(record) + '\n')
    temp_file.close()
    processed_data = []
    with open(temp_file_name, 'r') as file:
        for line in file:
            record = eval(line.strip())
            # print(f'RECORD: {record}\n CONDITIONS: {conditions}')
            if check_conditions(record, conditions):
                processed_data.append(record)
    os.remove(temp_file_name)
    return processed_data

def select_from(database_name, table_name, table_alias, attributes, conditions, table_aliases):
    # print(f'TABLE NAME {table_name}\nTABLE ALIAS: {table_alias}\nTABLE ATTRIBUTES: {attributes}\nTABLE CONDITIONS: {conditions}')
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    if not xml_manager.table_exists(DATABASES_ROOT, table_name, database_name)[0]:
        return (-1, f'Table {table_name} doesn`t exist')

    tables = [table_name]
    current_attributes = {}

    attributes_star = []
    if attributes == ['*']:
        for table in tables:
            attributes_star = sorted(get_table_attributes_without_primary_key(table_name, database_name))
            attributes_star = list(zip(attributes_star, attributes_star))
            primary_key = get_table_primary_key(table_name, database_name)
            current_attributes = process_attributes(attributes_star, table_name, database_name, table_aliases)
            if current_attributes[0]:
                return current_attributes
            current_attributes = current_attributes[1]
            current_attributes[table][primary_key] = '_id'
        # ic(attributes)
    else:
        current_attributes = process_attributes(attributes, table_name, database_name, table_aliases)
        if current_attributes[0]:
            return current_attributes
        current_attributes = current_attributes[1]
    attributes_from_conditions = {}

    processed_conditions = {}
    for condition in conditions:
        attr_name, operator, value = condition
        current_names = get_exist_parent_table(database_name, attr_name, table_name, table_aliases)
        if current_names[0]:
            return current_names
        current_table_name, current_attr_name = current_names[1]
        (_, attr_info) = xml_manager.get_attr_info(DATABASES_ROOT, current_attr_name, current_table_name, database_name)
        if(attr_info['type'] == 'INT'):
            value = int(value)
        if(attr_info['type'] == 'FLOAT'):
            value = float(value)
        # if(attr_info['primary key']):
        #     value = '_id'
        if current_table_name not in attributes_from_conditions.keys():
            attributes_from_conditions[current_table_name] = {}
        if(attr_info['primary key']):
            attributes_from_conditions[current_table_name][current_attr_name] = '_id'
        else:
            attributes_from_conditions[current_table_name][current_attr_name] = current_attr_name
        if current_table_name not in processed_conditions.keys():
            processed_conditions[current_table_name] = []
        processed_conditions[current_table_name].append((current_attr_name.upper(),operator, value))


    all_attributes = merge_dicts(current_attributes, attributes_from_conditions)
    
    # ic('PROCESSED CONDITIONS',processed_conditions)
    # ic(attributes_from_conditions)
    # ic(all_attributes)

    raw_data = {}
    processed_data = {}
    for table in tables:
        raw_data[table] = get_info_table(table, database_name)
        if raw_data[table][0]:
            return raw_data[table]
        raw_data[table] = raw_data[table][1]
        [attributes, primary_key, entries] = raw_data[table]
        processed_data[table] = process_raw_data(entries, attributes, all_attributes, primary_key, table)
        # ic(processed_data)
        if table in processed_conditions.keys():
            processed_data[table] = process_and_save_data(processed_data[table], processed_conditions[table])
        # ic(processed_data)
    primary_key = get_table_primary_key(table_name, database_name)
    return (200, (current_attributes ,processed_data, primary_key))