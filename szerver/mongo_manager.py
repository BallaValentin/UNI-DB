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