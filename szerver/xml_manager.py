import xml.etree.ElementTree as ET
import os
import re
from icecream import ic

def xml_init(path_to_xml):
    if os.path.exists(path_to_xml):
        tree = ET.parse(path_to_xml)
        root = tree.getroot()
    else:
        root = ET.Element('Databases')
        tree = ET.ElementTree(root)
        with open(path_to_xml, "wb") as xml_file:
            tree.write(xml_file)
    return root, tree

################################################################################
def database_exists(xml_file, database_name):
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper)) is None:
        return (0, f'Database {database_name_upper} doesn`t exists')
    else:
        return (1, f'Database {database_name_upper} already exists')

################################################################################
def get_database_display_name(xml_file, database_name):
    root, _ = xml_init(xml_file)
    database_element = root.find("./DataBase[@dataBaseName='{}']".format(database_name.upper()))
    if database_element is None:
        return (0, f'Database {database_name} doesn`t exist')
    else:
        display_name = database_element.get('displayName')
        # print(f'DISPLAY NAME: {display_name}')
        return (1, f'Database {database_name} display name is {display_name}', display_name)
    

################################################################################
def get_table_display_name(xml_file, table_name, database_name):
    root, _ = xml_init(xml_file)
    table_element = root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                                 .format(database_name.upper(), table_name.upper()))
    if table_element is None:
        return (0, f'Table {table_name} doesn`t exist')
    else:
        display_name = table_element.get('displayName')
        # print(f'DISPLAY NAME: {display_name}')
        return (1, f'Table {table_name} display name is {display_name}', display_name)
    
################################################################################
def table_exists(xml_file, table_name, database_name):
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper)) is None:
        return (-1, f'Database {database_name_upper} doesn`t exists')     
    elif root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                 .format(database_name_upper, table_name_upper)) is None:
        return (0, f'Table {table_name_upper} doesn`t exists')
    else:
        return (1, f'Table {table_name_upper} already exists')
    
################################################################################
def get_table_attributes(xml_file, table_name, database_name):
    root, _ = xml_init(xml_file)
    if not database_exists(xml_file, database_name)[0]:
        return (-1, database_exists(xml_file, database_name)[1])
    if not table_exists(xml_file, table_name, database_name)[0]:
        return (-1, table_exists(xml_file, table_name, database_name)[1])
    attributes = []
    for attr in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure/Attribute"
                             .format(database_name.upper(), table_name.upper())):
        attributes.append(str(attr.get('attributeName')))
    return (0, attributes)

################################################################################ 
def get_table_primary_key(xml_file, table_name, database_name):
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)

    # Ellenőrzi, hogy létezik-e az adatbázis
    if not database_exists(xml_file, database_name_upper)[0]:
        return (-1, f'Database {database_name_upper} doesn`t exist')
    
    # Ellenőrzi, hogy létezik-e a tábla
    if not table_exists(xml_file, table_name_upper, database_name_upper)[0]:
        return (-1, f'Table {table_name_upper} doesn`t exist')
    
    # Keresd meg a tábla elsődleges kulcsát a <primaryKey> elem belsejében
    primary_key_element = root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/primaryKey/pkAttribute"
                                    .format(database_name_upper, table_name_upper))
    if primary_key_element is None:
        return (1, f'Table {table_name_upper} does not have a primary key')
    
    primary_key_name = primary_key_element.text
    return (0, primary_key_name) 

################################################################################    
def attribute_exists(xml_file, attr_name, table_name, database_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper)) is None:
        return (-1, f'Database {database_name_upper} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name_upper)) is None:
        return (-1, f'Table {table_name_upper} doesn`t exists')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name_upper))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name_upper)) is None:
        return (0, f'Attribute {attr_name_upper} doesn`t exists')
    else:
        return (1, f'Attribute {attr_name_upper} already exists in {table_name_upper} table')
    
################################################################################
def get_attr_info(xml_file, attr_name, table_name, database_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)
    if not database_exists(xml_file, database_name_upper)[0]:
        return (-1, f'Database {database_name_upper} doesn`t exist')
    if not table_exists(xml_file, table_name_upper, database_name_upper)[0]:
        return (-1, f'Table {table_name_upper} doesn`t exist')
    if not attribute_exists(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0]:
        return (-1, f'{attr_name_upper} is not an attribute of {table_name_upper}')
    table_attr = root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure/Attribute[@attributeName='{}']"
                           .format(database_name_upper, table_name_upper, attr_name_upper))
    attr_type = table_attr.get('type')
    attr_length = table_attr.get('length')
    attr_display_name = table_attr.get('displayName')
    attr_null = True if table_attr.get('isnull') == '1' else False
    primary_key_attr = bool(is_primary_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0])
    foreign_key_attr = bool(is_foreign_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0])
    unique_key_attr = bool(is_unique_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0])
    foreign_key = root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/foreignKeys/foreignKey[fkAttribute='{}']"
            .format(database_name_upper, table_name_upper, attr_name_upper))
    # print(f'IN xml.manager.py: get_attr_info: foreign_key: {foreign_key}')
    attr_info = {
        'display name' : attr_display_name,
        'type' : attr_type, 
        'length' : attr_length, 
        'null' : attr_null, 
        'primary key' : primary_key_attr, 
        'foreign key' : foreign_key_attr, 
        'unique' : unique_key_attr,
        'ref table': foreign_key.find("./references/refTable").text if foreign_key else None,
        'ref attribute': foreign_key.find("./references/refAttribute").text if foreign_key else None,
        }

    return (0, attr_info)
    
################################################################################    
def is_primary_key(xml_file, attr_name, table_name, database_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper)) is None:
        return(-1, f'Database {database_name_upper} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name_upper)) is None:
        return(-1, f'Table {table_name_upper} doesn`t exists')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name_upper))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name_upper)) is None:
        return(-1, f'Attribute {attr_name_upper} doesn`t exists')

    if (table.find("./primaryKey/pkAttribute") is None):
        return(0, f'{attr_name_upper} is not a primary key of {table_name_upper} table')
    
    for pkAttribute in table.findall("./primaryKey/pkAttribute"):
        if pkAttribute.text == attr_name_upper:
            return(1, f'{attr_name_upper} is already a primary key of {table_name_upper}')
    return (0, f'{attr_name_upper} is not a primary key of {table_name_upper} table')
    
################################################################################    
def is_foreign_key(xml_file, attr_name, table_name, database_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper)) is None:
        return(-1, f'Database {database_name_upper} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name_upper)) is None:
        return(-1, f'Table {table_name_upper} doesn`t exists')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name_upper))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name_upper)) is None:
        return(-1, f'Attribute {attr_name_upper} doesn`t exists')

    if (table.find("./foreignKeys/foreignKey") is None):
        return(0, f'{attr_name_upper} is not a foreign key of {table_name_upper} table')
    
    for fkAttribute in table.findall("./foreignKeys/foreignKey/fkAttribute"):
        if fkAttribute.text == attr_name_upper:
            return(1, f'{attr_name_upper} is already a foreign key of {table_name_upper} table')
    return (0, f'{attr_name_upper} is not a foreign key of {table_name_upper} table')
    
################################################################################    
def is_unique_key(xml_file, attr_name, table_name, database_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, _ = xml_init(xml_file)
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper)) is None:
        return(-1, f'Database {database_name_upper} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name_upper)) is None:
        return(-1, f'Table {table_name_upper} doesn`t exists')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name_upper))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name_upper)) is None:
        return(-1, f'Attribute {attr_name_upper} doesn`t exists')

    if (table.find("./uniqueKeys/UniqueAttribute") is None):
        return(0, f'{attr_name_upper} is not a unique key of {table_name_upper} table')
    
    for  uniqueAttribute in table.findall("./uniqueKeys/UniqueAttribute"):
        if uniqueAttribute.text == attr_name_upper:
            return(1, f'{attr_name_upper} is already a unique key of {table_name_upper} table')
    return (0, f'{attr_name_upper} is not a unique key of {table_name_upper} table')

################################################################################
def index_exists(xml_file, index_name, database_name, ref_table_name):
    database_name_upper = database_name.upper()
    ref_table_name_upper = ref_table_name.upper()
    index_name_upper = index_name.upper()
    root, _ = xml_init(xml_file)
    if database_exists(xml_file, database_name_upper)[0] == 0:
        return (-1, database_exists(xml_file, database_exists)[1])
    if table_exists(xml_file, ref_table_name_upper, database_name_upper)[0] == 0:
        return (-1, table_exists(xml_file, ref_table_name_upper, database_name_upper)[1])
    if root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles/IndexFile[@indexName='{}']"
              .format(database_name_upper, ref_table_name_upper, index_name_upper + '.ind')):
        return (1, f'Index {index_name_upper} already exists')
    else:
        return (0, f'Index {index_name_upper} doesn`t exists')
    
################################################################################    
def add_database(xml_file, database_name):
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if(database_exists(xml_file, database_name_upper)[0] == 1):
        return (1, f'Database {database_name_upper} already exists')
    else:
        new_database = ET.Element('DataBase')
        new_database.set('dataBaseName', database_name_upper)
        new_database.set('displayName', database_name)
        new_database.append(ET.Element('Tables'))
        root.append(new_database)
        tree.write(xml_file)
        return (0, f'Database {database_name_upper} has been added', 'create database', database_name_upper)
        
################################################################################    
def add_table(xml_file, table_name, database_name):
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if table_exists(xml_file, table_name_upper, database_name_upper)[0] == 1:
        return (1, f'Table {table_name_upper} already exists')
    elif database_exists(xml_file, database_name_upper)[0] == 0:
        return (1, f'Database {database_name_upper} doesn`t exists')
    else:
        new_table = ET.Element('Table')
        new_table.set('tableName', table_name_upper)
        new_table.set('displayName', table_name)
        file_name = table_name_upper + '.kv'
        new_table.set('fileName', file_name)
        row_length = '0'
        new_table.set('rowLength', row_length)
        new_table.append(ET.Element('Structure'))
        new_table.append(ET.Element('primaryKey'))
        new_table.append(ET.Element('foreignKeys'))
        new_table.append(ET.Element('uniqueKeys'))
        new_table.append(ET.Element('IndexFiles'))
        root.find("./DataBase[@dataBaseName='{}']/Tables".format(database_name_upper)).append(new_table)
        tree.write(xml_file)
        return (0, f'Table {table_name_upper} has been added', 'create table', table_name_upper)
        
################################################################################    
def add_attribute(xml_file, attr_name, table_name, database_name, parameters):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if attribute_exists(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 1:
        return (1, f'Attribute {attr_name_upper} already exists')
    elif database_exists(xml_file, database_name_upper)[0] == 0:
        return (-1, f'Database {database_name_upper} doesn`t exists')
    elif table_exists(xml_file, table_name_upper, database_name_upper)[0] == 0:
        return (-1, f'Table {table_name_upper} doesn`t exists')
    else:
        len = int(root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                        .format(database_name_upper, table_name_upper)).get('rowLength'))
        new_attribute = ET.Element('Attribute')
        new_attribute.set('attributeName', attr_name_upper)
        new_attribute.set('displayName', attr_name)
        new_attribute.set('type', parameters[0].upper())
        if(parameters[0].upper() == 'VARCHAR'):
            new_attribute.set('length', parameters[1])
            new_attribute.set('isnull', parameters[2])
            len += int(parameters[1])
        else:
            new_attribute.set('isnull', parameters[1])
            len += 25
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                        .format(database_name_upper, table_name_upper)).set('rowLength', str(len))
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure"
                  .format(database_name_upper, table_name_upper)).append(new_attribute)
        tree.write(xml_file)
        return (0, f'Attribute {attr_name_upper} has been added to {table_name_upper} table')
        
################################################################################    
def add_primary_key(xml_file, attr_name, table_name, database_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if is_primary_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 1:
        return (1, f'Attribute {attr_name_upper} is already a primary key of {table_name_upper} table')
    elif database_exists(xml_file, database_name_upper)[0] == 0:
        return (-1, f'Database {database_name_upper} doesn`t exists')
    elif table_exists(xml_file, table_name_upper, database_name_upper)[0] == 0:
        return (-1, f'Table {table_name_upper} doesn`t exists')
    elif attribute_exists(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 0:
        return (-1, f'{attr_name_upper} is not an attribute of {table_name_upper} table')
    else:
        attr_type = str(root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure/Attribute[@attributeName='{}']"
                        .format(database_name_upper, table_name_upper, attr_name_upper)).get('type'))
        if(attr_type == 'char'):
            attr_length = int(root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure/Attribute[@attributeName='{}']"
                        .format(database_name_upper, table_name_upper, attr_name_upper)).get('length'))
        else:
            attr_length = 25

        new_primary_key = ET.Element('pkAttribute')
        new_primary_key.text = attr_name_upper

        new_index_file = ET.Element('IndexFile')
        filename = table_name_upper + '_' + attr_name_upper + '.ind'
        is_unique = is_unique_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0]
        new_index_file.set('indexName', filename)
        new_index_file.set('keyLength', str(attr_length))
        new_index_file.set('isUnique', str(is_unique))
        new_index_file.set('indexType', 'BTree')
        new_index_file.append(ET.Element('IndexAttributes'))
        new_index_file.find("./IndexAttributes").append(ET.Element('IAttribute'))
        new_index_file.find("./IndexAttributes/IAttribute").text = attr_name_upper
       
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/primaryKey"
                  .format(database_name_upper, table_name_upper)).append(new_primary_key)
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles"
                  .format(database_name_upper, table_name_upper)).append(new_index_file)
        tree.write(xml_file)
        return (0, f'Attribute {attr_name_upper} has been made a primary key to {table_name_upper} table', attr_name_upper, table_name_upper)
        
################################################################################    
def add_foreign_key(xml_file, attr_name, table_name, database_name, ref_attr_name, ref_table_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    ref_table_name_upper = ref_table_name.upper()
    ref_attr_name_upper = ref_attr_name.upper()
    root, tree = xml_init(xml_file)
    if is_foreign_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 1:
        return (1, f'Attribute {attr_name_upper} is already a foreign key of {table_name_upper} table')
    elif database_exists(xml_file, database_name_upper)[0] == 0:
        return (-1, f'Database {database_name_upper} doesn`t exists')
    elif table_exists(xml_file, table_name_upper, database_name_upper)[0] == 0:
        return (-1, f'Table {table_name_upper} doesn`t exists')
    elif attribute_exists(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 0:
        return (-1, f'{attr_name_upper} is not an attribute of {table_name_upper} table')
    else:
        for foreign_key in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/foreignKeys/foreignKey"
            .format(database_name_upper, ref_table_name_upper)):
            fk_ref_table = foreign_key.find("./references/refTable").text
            if fk_ref_table == table_name_upper:
                # print(f'Table {table_name_upper} is already referenced by {ref_table_name_upper} table')
                return
       
        new_foreign_key = ET.Element('foreignKey')
        new_foreign_key.append(ET.Element('fkAttribute'))
        new_foreign_key.append(ET.Element('references'))
        new_foreign_key.find('./fkAttribute').text = attr_name_upper
        new_foreign_key.find('./references').append(ET.Element('refTable'))
        new_foreign_key.find('./references').append(ET.Element('refAttribute'))
        new_foreign_key.find('./references/refTable').text = ref_table_name_upper
        new_foreign_key.find('./references/refAttribute').text = ref_attr_name_upper

        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/foreignKeys"
                  .format(database_name_upper, table_name_upper)).append(new_foreign_key)
        
        tree.write(xml_file)
        return (0, f'Attribute {attr_name_upper} has been made a foreign key to {table_name_upper} table')
        
################################################################################    
def add_unique_key(xml_file, attr_name, table_name, database_name):
    attr_name_upper = attr_name.upper()
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if is_unique_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 1:
        return(1, f'Attribute {attr_name_upper} is already a unique key of {table_name_upper} table')
    elif database_exists(xml_file, database_name_upper)[0] == 0:
        return(-1, f'Database {database_name_upper} doesn`t exists')
    elif table_exists(xml_file, table_name_upper, database_name_upper)[0] == 0:
        return(-1, f'Table {table_name_upper} doesn`t exists')
    elif attribute_exists(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 0:
        return(-1, f'{attr_name_upper} is not an attribute of {table_name_upper} table')
    else:
        new_unique_key = ET.Element('UniqueAttribute')
        new_unique_key.text = attr_name_upper

        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/uniqueKeys"
                .format(database_name_upper, table_name_upper)).append(new_unique_key)
        if is_primary_key(xml_file, attr_name_upper, table_name_upper, database_name_upper)[0] == 1:
            index_files = root.findall("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles/IndexFile"
                .format(database_name_upper, table_name_upper))
            for index_file in index_files:
                index_attributes = index_file.findall("./IndexAttributes/IAttribute")
                for index_attribute in index_attributes:
                    if(index_attribute.text == attr_name_upper):
                        index_file.set('isUnique', '1')
                        break
        tree.write(xml_file)
        return (0, f'Attribute {attr_name_upper} has been made a unique key to {table_name_upper} table')

################################################################################
def add_index(xml_file, index_name, database_name, ref_table_name, ref_attr):
    index_name_upper = index_name.upper()
    ref_attr_upper = [attr.upper() for attr in ref_attr]
    ref_table_name_upper = ref_table_name.upper()
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if index_exists(xml_file, index_name_upper, database_name_upper, ref_table_name_upper)[0] == 1:
        return (1, f'Index {index_name_upper} already exists')
    if index_exists(xml_file, index_name_upper, database_name_upper, ref_table_name_upper)[0] == -1:
        return index_exists(xml_file, index_name_upper, database_name_upper, ref_table_name_upper)[0]
    for attr_name in ref_attr_upper:
        if attribute_exists(xml_file, attr_name, ref_table_name_upper, database_name_upper)[0] == 0:
            return (-1, attribute_exists(xml_file, attr_name, ref_table_name_upper, database_name_upper)[1])
        
    new_index = ET.Element('IndexFile')
    new_index.set('indexName', index_name_upper + '.ind')
    new_index.set('keyLength', '0')
    new_index.set('isUnique', '0')
    new_index.set('indexType', 'BTree')
    new_index.append(ET.Element('IndexAttributes'))
    index_key_length = 0
    for attr_name in ref_attr_upper:
        new_index_attr = ET.Element('IAttribute')
        new_index_attr.text = attr_name
        attribute = root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure/Attribute[@attributeName='{}']"
                        .format(database_name_upper, ref_table_name_upper, attr_name))
        if attribute.get('length') is None:
            index_key_length += 25
        else:
            index_key_length += int(attribute.get('length'))
        new_index.find("./IndexAttributes").append(new_index_attr)
    
    new_index.set('keyLength', str(index_key_length))
    root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles"
        .format(database_name_upper, ref_table_name_upper)).append(new_index)
    tree.write(xml_file)
    return (0, f'Index {index_name_upper} has been succesfully added', 'create index')

################################################################################
def get_index_files(xml_file, table_name, database_name):
    database_name_upper = database_name.upper()
    table_name_upper = table_name.upper()
    root, tree = xml_init(xml_file)
    if database_exists(xml_file, database_name_upper)[0] == 0:
        return(-1, f'Database {database_name_upper} doesn`t exists')
    elif table_exists(xml_file, table_name_upper, database_name_upper)[0] == 0:
        return(-1, f'Table {table_name_upper} doesn`t exists')
    
    index_files = {}
    index_file_names = []
    for index_file in root.findall(("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles/IndexFile")
                                   .format(database_name_upper, table_name_upper)):
        index_name = index_file.get('indexName')
        attributes = []
        for index_attr in root.findall(("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles/IndexFile[@indexName='{}']/IndexAttributes/IAttribute")
                                   .format(database_name_upper, table_name_upper, index_name)):
            if not is_primary_key(xml_file, index_attr.text, table_name_upper, database_name_upper)[0]:
                attributes.append(index_attr.text)
        if attributes:
            index_file_names.append(index_name)
            index_files[index_name] = {
                'attributes': attributes
            }
    return (1, index_file_names, index_files)
    

################################################################################
def remove_database(xml_file, database_name):
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if database_exists(xml_file, database_name_upper)[0] == 0:
        return(-1, f'Database {database_name_upper} doesn`t exists')
    else:
        database = root.find("./DataBase[@dataBaseName='{}']".format(database_name_upper))
        root.remove(database)
        tree.write(xml_file)
        return (0, f'Database {database_name_upper} has been removed', 'drop database')
        
################################################################################
def remove_table(xml_file, table_name, database_name):
    table_name_upper = table_name.upper()
    database_name_upper = database_name.upper()
    root, tree = xml_init(xml_file)
    if database_exists(xml_file, database_name_upper)[0] == 0:
        return(-1, f'Database {database_name_upper} doesn`t exists')
    elif table_exists(xml_file, table_name_upper, database_name_upper)[0] == 0:
        return(-1, f'Table {table_name_upper} doesn`t exists')
    else:
        for table in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table".format(database_name_upper)):
            table_name2 = table.get('tableName')
            if table_name2 != table_name_upper:
                for foreign_key in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/foreignKeys/foreignKey"
                .format(database_name_upper, table_name2)):
                    fk_ref_table = foreign_key.find("./references/refTable").text
                    if fk_ref_table == table_name_upper:
                        return(-1, f'Table {table_name_upper} cannot be removed because it is referenced by {table_name2} table')

        table = root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                .format(database_name_upper, table_name_upper))
        root.find("./DataBase[@dataBaseName='{}']/Tables"
                  .format(database_name_upper)).remove(table)
        tree.write(xml_file)
        return (0, f'Table {table_name_upper} of database {database_name_upper} has been removed')

################################################################################
def get_treeview(xml_file):
    root, _ = xml_init(xml_file)
    database_dict = {}
    databases = root.findall("./DataBase")
    for database in databases:
        database_name = database.get('displayName')
        tables_list = []
        tables = database.find("./Tables")
        if tables:
            for table in tables.findall("Table"):
                tables_list.append(table.get('displayName'))
        database_dict[database_name] = tables_list
    # print(database_dict)
    return database_dict

################################################################################
def get_database_tables(xml_file, database_name):
    root, _ = xml_init(xml_file)
    if not database_exists(xml_file, database_name)[0]:
        return (-1, database_exists(xml_file, database_name)[1])
    tables = []
    for table_name in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table"
                             .format(database_name.upper())):
        tables.append(str(table_name.get('displayName')))
    return (0, tables)