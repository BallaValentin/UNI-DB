import xml.etree.ElementTree as ET

tree = ET.parse('out.xml')
root = tree.getroot()

################################################################################
def database_exists(database_name):
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name)) is None:
        return(0, f'Database {database_name} doesn`t exists')
    else:
        return(1, f'Database {database_name} already exists')
################################################################################

################################################################################
def table_exists(table_name, database_name):
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name)) is None:
        return(0, f'Database {database_name} doesn`t exists')     
    elif root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                 .format(database_name, table_name)) is None:
        return(0, f'Table {table_name} doesn`t exists in {database_name} database')
    else:
        return(1, f'Table {table_name} already exists in {database_name} database')
################################################################################

################################################################################    
def attribute_exists(attr_name, table_name, database_name):
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name)) is None:
        return(0, f'Database {database_name} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name)) is None:
        return(0, f'Table {table_name} doesn`t exists in {database_name} database')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name)) is None:
        return(0, f'Attribute {attr_name} doesn`t exists in {table_name} table of {database_name} database')
    else:
        return(1, f'Attribute {attr_name} already exists in {table_name} table of {database_name} database')
################################################################################
    
################################################################################    
def is_primary_key(attr_name, table_name, database_name):
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name)) is None:
        return(0, f'Database {database_name} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name)) is None:
        return(0, f'Table {table_name} doesn`t exists in {database_name} database')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name)) is None:
        return(0, f'Attribute {attr_name} doesn`t exists in {table_name} table of {database_name} database')

    if (table.find("./primaryKey/pkAttribute") is None) or not (table.find("./primaryKey/pkAttribute").text == attr_name):
        return(0, f'{attr_name} is not a primary key of {table_name} table of {database_name} database')
    else:
        return(1, f'{attr_name} is already a primary key of {table_name} table of {database_name} database')
################################################################################
    
################################################################################    
def is_foreign_key(attr_name, table_name, database_name):
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name)) is None:
        return(0, f'Database {database_name} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name)) is None:
        return(0, f'Table {table_name} doesn`t exists in {database_name} database')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name)) is None:
        return(0, f'Attribute {attr_name} doesn`t exists in {table_name} table of {database_name} database')

    if (table.find("./foreignKeys/foreignKey") is None) or not (table.find("./foreignKeys/foreignKey/fkAttribute").text == attr_name):
        return(0, f'{attr_name} is not a foreign key of {table_name} table of {database_name} database')
    else:
        return(1, f'{attr_name} is already a foreign key of {table_name} table of {database_name} database')
################################################################################
    
################################################################################    
def is_unique_key(attr_name, table_name, database_name):
    if root.find("./DataBase[@dataBaseName='{}']".format(database_name)) is None:
        return(0, f'Database {database_name} doesn`t exists')
   
    database = root.find("./DataBase[@dataBaseName='{}']".format(database_name))

    if database.find("./Tables/Table[@tableName='{}']".format(table_name)) is None:
        return(0, f'Table {table_name} doesn`t exists in {database_name} database')
    
    table = database.find("./Tables/Table[@tableName='{}']".format(table_name))

    if table.find("./Structure/Attribute[@attributeName='{}']".format(attr_name)) is None:
        return(0, f'Attribute {attr_name} doesn`t exists in {table_name} table of {database_name} database')

    if (table.find("./uniqueKeys/UniqueAttribute") is None) or not (table.find("./uniqueKeys/UniqueAttribute").text == attr_name):
        return(0, f'{attr_name} is not a unique key of {table_name} table of {database_name} database')
    else:
        return(1, f'{attr_name} is already a unique key of {table_name} table of {database_name} database')
################################################################################
    
################################################################################    
def add_database(database_name):
    if(database_exists(database_name)[0] == 1):
        print(f'Database {database_name} already exists')
    else:
        print(f'Database {database_name} has been added')
        new_database = ET.Element('DataBase')
        new_database.set('dataBaseName', database_name)
        new_database.append(ET.Element('Tables'))
        root.append(new_database)
        tree.write('out.xml')
################################################################################
        
################################################################################    
def add_table(table_name, database_name):
    if table_exists(table_name, database_name)[0] == 1:
        print(f'Table {table_name} already in {database_name} database')
    elif database_exists(database_name)[0] == 0:
        print(f'Database {database_name} doesn`t exists')
    else:
        print(f'Table {table_name} has been added to {database_name} database')
        new_table = ET.Element('Table')
        new_table.set('tableName', table_name)
        file_name = table_name + '.kv'
        new_table.set('fileName', file_name)
        row_length = '0'
        new_table.set('rowLength', row_length)
        new_table.append(ET.Element('Structure'))
        new_table.append(ET.Element('primaryKey'))
        new_table.append(ET.Element('foreignKeys'))
        new_table.append(ET.Element('uniqueKeys'))
        new_table.append(ET.Element('IndexFiles'))
        root.find("./DataBase[@dataBaseName='{}']/Tables".format(database_name)).append(new_table)
        tree.write('out.xml')
################################################################################
        
################################################################################    
def add_attribute(attr_name, table_name, database_name, parameters):
    if attribute_exists(attr_name, table_name, database_name)[0] == 1:
        print(f'Attribute {attr_name} already in {table_name} table of {database_name} database')
    elif database_exists(database_name)[0] == 0:
        print(f'Database {database_name} doesn`t exists')
    elif table_exists(table_name, database_name)[0] == 0:
        print(f'Table {table_name} doesn`t exists in {database_name} database')
    else:
        len = int(root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                        .format(database_name, table_name)).get('rowLength'))
        print(f'Attribute {attr_name} has been added to {table_name} table of {database_name} database')
        new_attribute = ET.Element('Attribute')
        new_attribute.set('attributeName', attr_name)
        new_attribute.set('type', parameters[0])
        if(parameters[0] == 'char'):
            new_attribute.set('length', parameters[1])
            new_attribute.set('isnull', parameters[2])
            len += int(parameters[1])
        else:
            new_attribute.set('isnull', parameters[1])
            len += 25
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                        .format(database_name, table_name)).set('rowLength', str(len))
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure"
                  .format(database_name, table_name)).append(new_attribute)
        tree.write('out.xml')
################################################################################
        
################################################################################    
def add_primary_key(attr_name, table_name, database_name):
    if is_primary_key(attr_name, table_name, database_name)[0] == 1:
        print(f'Attribute {attr_name} is already a primary key of {table_name} table of {database_name} database')
    elif database_exists(database_name)[0] == 0:
        print(f'Database {database_name} doesn`t exists')
    elif table_exists(table_name, database_name)[0] == 0:
        print(f'Table {table_name} doesn`t exists in {database_name} database')
    elif attribute_exists(attr_name, table_name, database_name)[0] == 0:
        print(f'{attr_name} is not an attribute of {table_name} table of {database_name} database')
    else:
        attr_type = str(root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure/Attribute[@attributeName='{}']"
                        .format(database_name, table_name, attr_name)).get('type'))
        if(attr_type == 'char'):
            attr_length = int(root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/Structure/Attribute[@attributeName='{}']"
                        .format(database_name, table_name, attr_name)).get('length'))
        else:
            attr_length = 25
        print(f'Attribute {attr_name} has been made a primary key to {table_name} table of {database_name} database')
        new_primary_key = ET.Element('pkAttribute')
        new_primary_key.text = attr_name

        new_index_file = ET.Element('IndexFile')
        filename = table_name + '_' + attr_name + '.ind'
        is_unique = is_unique_key(attr_name, table_name, database_name)[0]
        new_index_file.set('indexName', filename)
        new_index_file.set('keyLength', str(attr_length))
        new_index_file.set('isUnique', str(is_unique))
        new_index_file.set('indexType', 'BTree')
        new_index_file.append(ET.Element('IndexAttributes'))
        new_index_file.find("./IndexAttributes").append(ET.Element('IAttribute'))
        new_index_file.find("./IndexAttributes/IAttribute").text = attr_name
       
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/primaryKey"
                  .format(database_name, table_name)).append(new_primary_key)
        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles"
                  .format(database_name, table_name)).append(new_index_file)
        tree.write('out.xml')
################################################################################
        
################################################################################    
def add_foreign_key(attr_name, table_name, database_name, ref_attr_name, ref_table_name):
    if is_foreign_key(attr_name, table_name, database_name)[0] == 1:
        print(f'Attribute {attr_name} is already a foreign key of {table_name} table of {database_name} database')
    elif database_exists(database_name)[0] == 0:
        print(f'Database {database_name} doesn`t exists')
    elif table_exists(table_name, database_name)[0] == 0:
        print(f'Table {table_name} doesn`t exists in {database_name} database')
    elif attribute_exists(attr_name, table_name, database_name)[0] == 0:
        print(f'{attr_name} is not an attribute of {table_name} table of {database_name} database')
    else:
        for foreign_key in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/foreignKeys/foreignKey"
            .format(database_name, ref_table_name)):
            fk_ref_table = foreign_key.find("./references/refTable").text
            if fk_ref_table == table_name:
                print(f'Table {table_name} is already referenced by {ref_table_name} table')
                return
       
        print(f'Attribute {attr_name} has been made a foreign key to {table_name} table of {database_name} database')
        new_foreign_key = ET.Element('foreignKey')
        new_foreign_key.append(ET.Element('fkAttribute'))
        new_foreign_key.append(ET.Element('references'))
        new_foreign_key.find('./fkAttribute').text = attr_name
        new_foreign_key.find('./references').append(ET.Element('refTable'))
        new_foreign_key.find('./references').append(ET.Element('refAttribute'))
        new_foreign_key.find('./references/refTable').text = ref_table_name
        new_foreign_key.find('./references/refAttribute').text = ref_attr_name

        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/foreignKeys"
                  .format(database_name, table_name)).append(new_foreign_key)
        
        tree.write('out.xml')
################################################################################
        
################################################################################    
def add_unique_key(attr_name, table_name, database_name):
    if is_unique_key(attr_name, table_name, database_name)[0] == 1:
        print(f'Attribute {attr_name} is already a unique key of {table_name} table of {database_name} database')
    elif database_exists(database_name)[0] == 0:
        print(f'Database {database_name} doesn`t exists')
    elif table_exists(table_name, database_name)[0] == 0:
        print(f'Table {table_name} doesn`t exists in {database_name} database')
    elif attribute_exists(attr_name, table_name, database_name)[0] == 0:
        print(f'{attr_name} is not an attribute of {table_name} table of {database_name} database')
    else:
        print(f'Attribute {attr_name} has been made a unique key to {table_name} table of {database_name} database')
        new_unique_key = ET.Element('uniqueAttribute')
        new_unique_key.text = attr_name

        root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/uniqueKeys"
                .format(database_name, table_name)).append(new_unique_key)
        if is_primary_key(attr_name, table_name, database_name)[0] == 1:
            index_files = root.findall("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/IndexFiles/IndexFile"
                .format(database_name, table_name))
            for index_file in index_files:
                index_attributes = index_file.findall("./IndexAttributes/IAttribute")
                for index_attribute in index_attributes:
                    if(index_attribute.text == attr_name):
                        index_file.set('isUnique', '1')
                        break
        tree.write('out.xml')
################################################################################
        
################################################################################
def remove_database(database_name):
    if database_exists(database_name)[0] == 0:
        print(f'Database {database_name} doesn`t exists')
    else:
        print(f'Database {database_name} has been removed')
        database = root.find("./DataBase[@dataBaseName='{}']".format(database_name))
        root.remove(database)
        tree.write('out.xml')
################################################################################
        
################################################################################
def remove_table(table_name, database_name):
    if database_exists(database_name)[0] == 0:
        print(f'Database {database_name} doesn`t exists')
    elif table_exists(table_name, database_name)[0] == 0:
        print(f'Table {table_name} of database {database_name} doesn`t exists')
    else:
        for table in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table".format(database_name)):
            table_name2 = table.get('tableName')
            if table_name2 != table_name:
                for foreign_key in root.findall("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']/foreignKeys/foreignKey"
                .format(database_name, table_name2)):
                    fk_ref_table = foreign_key.find("./references/refTable").text
                    if fk_ref_table == table_name:
                        print(f'Table {table_name} cannot be removed because it is referenced by {table_name2} table')
                        return

        print(f'Table {table_name} of database {database_name} has been removed')
        table = root.find("./DataBase[@dataBaseName='{}']/Tables/Table[@tableName='{}']"
                .format(database_name, table_name))
        root.find("./DataBase[@dataBaseName='{}']/Tables"
                  .format(database_name)).remove(table)
        tree.write('out.xml')
################################################################################
    
if __name__ == '__main__':
    print(database_exists('Premium'))
    print(database_exists('VIP'))
    print(table_exists('geo', 'Premium'))
    print(attribute_exists('longitude', 'geo', 'Premium'))
    print(is_primary_key('latitude', 'geo', 'Premium'))
    print(is_foreign_key('poi_id', 'poi', 'Premium'))
    print(is_unique_key('language', 'poi', 'Premium'))

    add_database('hospital')
 
    add_table('doctors', 'hospital')
    add_attribute('salary', 'doctors', 'hospital', ('int', '0'))
    add_attribute('name', 'doctors', 'hospital', ('char', '30', '1'))
    add_attribute('doctor_id', 'doctors', 'hospital', ('int', '0'))
    add_primary_key('doctor_id', 'doctors', 'hospital')
    add_table('patient', 'hospital')
    add_attribute('doctor_id', 'patient', 'hospital', ('int', '0'))
    add_attribute('name', 'patient', 'hospital', ('char', '50', '0'))
    add_foreign_key('doctor_id', 'patient', 'hospital', 'doctor_id', 'doctors')
    add_foreign_key('doctor_id', 'doctors', 'hospital', 'doctor_id', 'patient')
    add_unique_key('doctor_id', 'doctors', 'hospital')

    #remove_database('hospital')
    remove_table('doctors', 'hospital')
    remove_table('patient', 'hospital')