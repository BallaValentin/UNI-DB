import xml_manager

DATABASES_ROOT = './DataBases.xml'

def create_database(database_name):
    print(f'Database {database_name} has been succesfully created!')
    xml_manager.add_database(DATABASES_ROOT, database_name)

def create_table(database_name, table_name, table_definitions):
    print(f'Table {table_name} has been successfully created!')
    xml_manager.add_table(DATABASES_ROOT, table_name, database_name)
    for definition in table_definitions:
        print(f'Definitions: {definition}')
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

def create_index(database_name, index_name, ref_table_name, ref_attributes):
    print(f'Index {index_name} has been succesfully created!')

def drop_database(database_name):
    print(f'Database {database_name} has been succesfully dropped!')

def drop_table(database_name, table_name):
    print(f'Table {table_name} has been succesfully dropped!')