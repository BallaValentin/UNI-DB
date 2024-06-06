import dateutil.parser
import xml_manager
import mongo_manager
import re
import dateutil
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
    return xml_manager.remove_database(DATABASES_ROOT, database_name)

def drop_table(database_name, table_name):
    return xml_manager.remove_table(DATABASES_ROOT, table_name, database_name)

def get_treeview():
    return xml_manager.get_treeview(DATABASES_ROOT)

def get_table_attributes(table_name, database_name):
    table_attributes = xml_manager.get_table_attributes(DATABASES_ROOT, table_name, database_name)
    ic('Detailing: ',table_attributes)
    if table_attributes[0]:
        return table_attributes
    table_attributes_detailed = []
    for attr_name in table_attributes[1]:
        ic('curr: ', attr_name)
        attr_info = xml_manager.get_attr_info(DATABASES_ROOT, attr_name, table_name, database_name)
        table_attributes_detailed.append((attr_name, attr_info))
        ic('current:', table_attributes_detailed)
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

    for attr_name, attr_value in zip(attr_names, attr_values):
        if not attribute_info[attr_name]['primary key']:
            pattern = r'\'[^\']*\''
            if re.match(pattern, attr_value):
                values.append(str(attr_value[1:(-1)]))
            else:
                values.append(str(attr_value))

    mongo_manager.insert_into(database_name, table_name, primary_key_value, values)

    for attr_name, attr_value in zip(attr_names, attr_values):
        if attribute_info[attr_name]['unique']:
            pattern = r'\'[^\']*\''
            if re.match(pattern, attr_value):
                value = str(attr_value[1:(-1)])
            else:
                value = str(attr_value)
            mongo_manager.add_unique_index(database_name, table_name, primary_key_value, attr_name, value)
        elif attribute_info[attr_name]['foreign key']:
            pattern = r'\'[^\']*\''
            if re.match(pattern, attr_value):
                value = str(attr_value[1:(-1)])
            else:
                value = str(attr_value)
            ref_table = attribute_info[attr_name]['ref table']
            ref_attr = attribute_info[attr_name]['ref attribute']
            mongo_manager.add_non_unique_index(database_name, table_name, primary_key_value, attr_name, ref_table, ref_attr, value)

    return (0, f'New values have been succesfully inserted into {table_name}')

def delete_from(database_name, table_name, conditions):
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    if not xml_manager.table_exists(DATABASES_ROOT, table_name, database_name)[0]:
        return (-1, f'Table {table_name} doesn`t exist')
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
        if mongo_manager.delete_from(database_name, table_name, primary_key_name, conditions):
            return (0, f'Requested values have been succesfully removed from {table_name}')
        else:
           return (-1, f'Requested values could not be removed from {table_name}, because it`s still referenced by other tables') 

def use_database(database_name, database_in_use):
    print(f'USE DATABASE {database_name}')
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)[2]
    print(f'DATABASE DISPLAY NAME {database_display_name}')
    print(database_in_use, database_name)
    if database_in_use is None:
        return (0, f'Database {database_in_use} is currently in use was switched to {database_name}', 'use database', database_display_name)
    if database_in_use.upper() == database_name.upper():
        return (0, f'Database {database_in_use} stayed the same: {database_name}', 'use database', database_display_name)
    return (0, f'Database {database_in_use} is currently in use was switched to {database_name}', 'use database', database_display_name)

def select_from(database_name, table_name, table_alias, attributes, conditions):
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    if not xml_manager.table_exists(DATABASES_ROOT, table_name, database_name)[0]:
        return (-1, f'Table {table_name} doesn`t exist')