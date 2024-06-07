import pymongo
from icecream import ic

def insert_into(database_name, table_name, primary_key_value, attr_names, attr_values, attribute_info, index_file_names, index_files):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    value = '#'.join(attr_values)
    document = { '_id': primary_key_value, 'value': value }
    collection.insert_one(document)

    for attr_name, attr_value in zip(attr_names, attr_values):
        if attribute_info[attr_name]['unique']:
            collection = db[f'{table_name}_{attr_name}_unique']
            document = { '_id': attr_value, 'key': primary_key_value}
            collection.insert_one(document)
        elif attribute_info[attr_name]['foreign key']:
            collection = db[f'{table_name}_{attr_name}_foreign_{attribute_info[attr_name]['ref table']}_{attribute_info[attr_name]['ref attribute']}']
            document = collection.find_one({'_id': attr_value}) 
            if document:
                updated_value = document['key'] + "#" + str(primary_key_value)
                collection.update_one({'_id': attr_value}, {'$set': {'key': updated_value}})
            else:
                document = { '_id': attr_value, 'key': str(primary_key_value)}
                collection.insert_one(document)

    for index_file_name in index_file_names:
        index_attr_list = index_files[index_file_name]['attributes']
        collection_index_name = f'{table_name}_{'_'.join(index_attr_list)}_{index_file_name}_INDEX'
        collection = db[collection_index_name]
        values = [attr_value for attr_name, attr_value in zip(attr_names, attr_values) if attr_name.upper() in index_attr_list]
        attr_value = '#'.join(values)
        document = collection.find_one({'_id': attr_value}) 
        if document:
            updated_value = document['key'] + "#" + str(primary_key_value)
            collection.update_one({'_id': attr_value}, {'$set': {'key': updated_value}})
        else:
            document = { '_id': attr_value, 'key': str(primary_key_value)}
            collection.insert_one(document)
    # ic(collection, document, value, attr_values, db, client)

def delete_from(database_name, table_name, primary_key_name, conditions, attr_names, attribute_info, index_file_names, index_files):
    # print(conditions)
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    filter = {}
    filter2 = {}
    # print(conditions)
    for condition in conditions:
        if condition[0] not in filter:
            filter[condition[0]] = {}
            filter2['key'] = {}
        if len(condition) == 4:
            if(condition[1]) not in filter[condition[0]]:
                filter[condition[0]][condition[1]] = {}
                filter2['key'][condition[1]] = {}
            filter[condition[0]][condition[1]][condition[2]] = condition[3]
            filter2['key'][condition[1]][condition[2]] = condition[3]
        else:
            filter[condition[0]][condition[1]] = condition[2]
            filter2['key'][condition[1]] = condition[2]

    keys_to_delete_by = []
    for document in collection.find(filter):
        keys_to_delete_by.append(str(document['_id']))

    collection_names = db.list_collection_names()
    collection_names = [collection_name for attr_name, collection_name in zip(attr_names, collection_names) if collection_name.endswith(f'_foreign_{table_name.upper()}_{attr_name.upper()}')]
    for collection_name in collection_names:
         ref_collection = db[collection_name]
         for document in ref_collection.find():
            ref_id = str(document['_id'])
            for docs_to_delete in list(collection.find(filter)):
                id = str(docs_to_delete['_id'])
                if ref_id == id:
                    return 0
    collection.delete_many(filter)

    collection_names = db.list_collection_names()
    foreign_index_names = [collection_name for collection_name in collection_names if
                   collection_name.startswith(f'{table_name}_') and
                   '_foreign_' in collection_name]
    for foreign_index_name in foreign_index_names:
        index = db[foreign_index_name]
        for document in index.find():
            id = str(document['_id'])
            keys = document['key'].split('#')
            keys_left = [key for key in keys if key not in keys_to_delete_by]
            keys = '#'.join(keys_left)
            if not keys:
                index.delete_one({'_id': id})
            else:
                index.update_one({'_id': id}, {'$set': {'key': keys}})

    unique_index_names = [collection_name for collection_name in collection_names if
                   collection_name.startswith(f'{table_name}_') and
                   collection_name.endswith(f'_unique')]
    for unique_index_name in unique_index_names:
        index = db[unique_index_name]
        for key in keys_to_delete_by:
            index.delete_one({ 'key': key })

    for index_file_name in index_file_names:
        index_attr_list = index_files[index_file_name]['attributes']
        collection_index_name = f'{table_name}_{'_'.join(index_attr_list)}_{index_file_name}_INDEX'
        collection = db[collection_index_name]
        for document in collection.find():
            id = document['_id']
            keys = document['key']
            keys = keys.split('#')
            keys_left = [key for key in keys if key not in keys_to_delete_by]
            if not keys_left:
                collection.delete_one({'_id': id})
            else:
                keys = '#'.join(keys_left)
                collection.update_one({'_id': id}, {'$set': {'key': keys}})
    return 1

def unique_value_exists(database_name, table_name, attr_name, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[f'{table_name}_{attr_name}_unique']
    return list(collection.find({}, {'_id' : value}))

def select_star_from(database_name, table_name):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    return list(collection.find({}))

def primary_value_exists(database_name, table_name, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    return list(collection.find({'_id' : value}))

def drop_database(database_name):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    client.drop_database(database_name)

def drop_table(database_name, table_name):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    db.drop_collection(table_name)
    collection_names = db.list_collection_names()
    collection_names = [collection_name for collection_name in collection_names if collection_name.startswith(table_name)]
    for collection_name in collection_names:
        db.drop_collection(collection_name)