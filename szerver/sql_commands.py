import xml_manager
import mongo_manager

DATABASES_ROOT = './DataBases.xml'

def create_database(database_name):
    print(xml_manager.add_database(DATABASES_ROOT, database_name))

def create_table(database_name, table_name, table_definitions):
    output_message = xml_manager.add_table(DATABASES_ROOT, table_name, database_name)[1]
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
    print(output_message)

def create_index(database_name, index_name, ref_table_name, ref_attributes):
    print(xml_manager.add_index(DATABASES_ROOT, index_name, database_name, ref_table_name, ref_attributes))

def drop_database(database_name):
    print(xml_manager.remove_database(DATABASES_ROOT, database_name))

def drop_table(database_name, table_name):
    print(xml_manager.remove_table(DATABASES_ROOT, table_name, database_name))

def insert_into(database_name, table_name, attr_list, value_list):
    if len(attr_list) > len(set(attr_list)):
        return (-1, 'Error at insert into: duplicate attributes')
    attr_values = zip(attr_list, value_list)
    attr_values = sorted(attr_values, key=lambda x: x[0])

    for attr_value in attr_values:
        attr_name = attr_value[0]
        if not xml_manager.attribute_exists(database_name, table_name, attr_name):
            return (-1, f'Error at insert into:  {table_name} has no attributes named {attr_value[0]}')
         
    primary_key = None
    primary_key_value = None

    for attr_value in attr_values:
        attr_name = attr_value[0]
        if xml_manager.is_primary_key(database_name, table_name, attr_name):
            primary_key = attr_name
            primary_key_value = str(attr_value[1])
            break
    
    values = ()
    for attr_value in attr_values:
        name, value = attr_value[0:1]
        if name != primary_key:
            values.append(str(value))

    mongo_manager.insert_into(database_name, table_name, primary_key_value, values)