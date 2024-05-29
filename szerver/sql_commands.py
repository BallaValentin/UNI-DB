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
    if len(attr_names) > len(set(attr_names)):
        return (-1, 'Error at insert into: duplicate attributes')
    name_values = zip(attr_names, value_list)
    name_values = sorted(name_values, key=lambda x: x[0])

    for name_value in name_values:
        (attr_name, attr_value) = name_value
        if not xml_manager.attribute_exists(DATABASES_ROOT, attr_name, table_name, database_name):
            return (-1, f'Error at insert into:  {table_name} has no attributes named {attr_name}')
        (_, attr_info) = xml_manager.get_attr_info(DATABASES_ROOT, attr_name, table_name, database_name)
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
            if not re.match(pattern, attr_value[1:(-1)]):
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
            pattern = r'^[0-9]{4}-[0-9]{2}-[0-9]{2}[0-9]{2}:[0-9]{2}([0-9]{2})?$'
            if not re.match(pattern, attr_value[1:(-1)]):
                return (-1, f'Error at insert into: incorrect datetime value')
            try:
                if not dateutil.parser.parse(attr_value[1:(-1)]):
                    return (-1, f'Error at insert into: incorrect datetime value')
            except ValueError:
                return (-1, f'Error at insert into: incorrect datetime value')
         
    primary_key = None
    primary_key_value = None

    for name_value in name_values:
        if xml_manager.is_primary_key(DATABASES_ROOT, name_value[0], table_name, database_name)[0]:
            primary_key = name_value[0]
            (_, attr_info) = xml_manager.get_attr_info(DATABASES_ROOT, primary_key, table_name, database_name)
            if(attr_info['type'] == 'INT'):
                primary_key_value = int(name_value[1])
            if(attr_info['type'] == 'FLOAT'):
                primary_key_value = float(name_value[1])
            break
    
    print(primary_key_value)
    values = []

    for name_value in name_values:
        if name_value[0] != primary_key:
            pattern = r'\'[^\']*\''
            if re.match(pattern, name_value[1]):
                values.append(str(name_value[1][1:(-1)]))
            else:
                values.append(str(name_value[1]))

    mongo_manager.insert_into(database_name, table_name, primary_key_value, values)
    return (0, f'New values have been succesfully inserted into {table_name}')

def delete_from(database_name, table_name, conditions):
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    if not xml_manager.table_exists(DATABASES_ROOT, table_name, database_name)[0]:
        return (-1, f'Table {table_name} doesn`t exist')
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
            tmp = list(conditions[i])
            tmp[0] = '_id'
            conditions[i] = tuple(tmp)
    mongo_manager.delete_from(database_name, table_name, conditions)
    return (0, f'Requested values have been succesfully removed from {table_name}')

def use_database(database_name, database_in_use):
    if not xml_manager.database_exists(DATABASES_ROOT, database_name)[0]:
        return (-1, f'Database {database_name} doesn`t exist')
    database_display_name = xml_manager.get_database_display_name(DATABASES_ROOT, database_name)[2]
    print(database_in_use, database_name)
    if database_in_use is None:
        return (0, f'Database {database_in_use} is currently in use was switched to {database_name}', 'use database', database_display_name)
    if database_in_use.upper() == database_name.upper():
        return (0, f'Database {database_in_use} stayed the same: {database_name}', 'use database', database_display_name)
    return (0, f'Database {database_in_use} is currently in use was switched to {database_name}', 'use database', database_display_name)
