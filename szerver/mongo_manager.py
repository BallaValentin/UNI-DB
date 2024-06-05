import pymongo
from icecream import ic

def insert_into(database_name, table_name, key_value, attr_values):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    value = '#'.join(attr_values)
    document = { '_id': key_value, 'value': value }
    collection.insert_one(document)
    ic(collection, document, value, attr_values, db, client)

def delete_from(database_name, table_name, attr_name, conditions):
    print(conditions)
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    filter = {}
    filter2 = {}
    print(conditions)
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

    collection_names = db.list_collection_names()
    collection_names = [collection_name for collection_name in collection_names if collection_name.endswith(f'_foreign_{table_name.upper()}_{attr_name.upper()}')]
    for collection_name in collection_names:
         ref_collection = db[collection_name]
         for document in ref_collection.find():
            ref_id = str(document['_id'])
            for docs_to_delete in list(collection.find(filter)):
                id = str(docs_to_delete['_id'])
                print(f'REF_ID: {ref_id} ID: {id}')
                if ref_id == id:
                    return 0
    collection.delete_many(filter)
    return 1

def add_unique_index(database_name, table_name, primary_key_value, attr_name, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[f'{table_name}_{attr_name}_unique']
    document = { '_id': value, 'key': primary_key_value}
    collection.insert_one(document)

def delete_unique_index(database_name, table_name, primary_key_value, attr_name, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[f'{table_name}_{attr_name}_unique']
    collection.delete_one({ '_id': value, 'key': primary_key_value})

def add_non_unique_index(database_name, table_name, primary_key_value, attr_name, ref_table, ref_attr, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[f'{table_name}_{attr_name}_foreign_{ref_table}_{ref_attr}']
    document = collection.find_one({'_id': value}) 
    if document:
        updated_value = document['key'] + "#" + str(primary_key_value)
        collection.update_one({'_id': value}, {'$set': {'key': updated_value}})
        client.close()
        return True
    else:
        document = { '_id': value, 'key': str(primary_key_value)}
        collection.insert_one(document)

def delete_non_unique_index(database_name, table_name, primary_key_value, attr_name, ref_table, ref_attr, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[f'{table_name}_{attr_name}_foreign_{ref_table}_{ref_attr}']
    collection.delete_one({ '_id': value, 'key': primary_key_value})
    document = collection.find_one({'_id': value})
    if document:
        values = document['value'].split('#')
        if primary_key_value in values:
            values.remove(primary_key_value)
            if not values:
                collection.delete_one({'_id': value})
            else:
                updated_value = '#'.join(values)
                collection.update_one({'_id': value}, {'$set': {'value': updated_value}})

def unique_value_exists(database_name, table_name, attr_name, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[f'{table_name}_{attr_name}_unique']
    return list(collection.find({}, {'_id' : value}))