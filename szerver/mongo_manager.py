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
    

def delete_from(database_name, table_name, conditions):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    filter = {}
    print(conditions)
    for condition in conditions:
        if condition[0] not in filter:
            filter[condition[0]] = {}
        if len(condition) == 4:
            if(condition[1]) not in filter[condition[0]]:
                filter[condition[0]][condition[1]] = {}
            filter[condition[0]][condition[1]][condition[2]] = condition[3]
        else:
            filter[condition[0]][condition[1]] = condition[2]
    print(filter)
    result = collection.delete_many(filter)

def add_unique_index(database_name, table_name, primary_key_value, attr_name, value):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[f'{table_name}_{attr_name}_unique']
    document = { '_id': value, 'key': primary_key_value}
    collection.insert_one(document)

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