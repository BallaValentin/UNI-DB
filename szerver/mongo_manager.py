import pymongo

def insert_into(database_name, table_name, key_value, attr_values):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    value = '#'.join(attr_values)
    document = { 'key', key_value, 'value', collection}
    collection.insert_one(document)

def delete_from(database_name, table_name, queries):
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client[database_name]
    collection = db[table_name]
    collection.delete_many('query')