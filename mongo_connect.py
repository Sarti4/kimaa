from pymongo import MongoClient

client = MongoClient("mongodb+srv://akimlevickij:281285@cluster0.puxjbwv.mongodb.net/?retryWrites=true&w=majority")

print(client.list_database_names())