from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["books"]
collection = db["books"]

collection.insert_many([
    {
        "title": "Гра престолів",
        "pages": 694,
        "price": 300,
        "class": 10
    },
    {
        "title": "Сто лет одиночества",
        "pages": 417,
        "price": 270,
        "class": 11
    },
    {
        "title": "Війна і мир",
        "pages": 1225,
        "price": 500,
        "class": 11
    },
    {
        "title": "Гаррі Поттер і філософський камінь",
        "pages": 320,
        "price": 280,
        "class": 7
    }
])

print("Всі книги:")
for book in collection.find():
    print(book)

print("\nКнига з назвою 'Гра престолів':")
book = collection.find_one({"title": "Гра престолів"})
print(book)

print("\nКниги з кількістю сторінок більше ніж 200:")
for book in collection.find({"pages": {"$gt": 200}}):
    print(book)

collection.update_one(
    {"title": "Гра престолів"},
    {"$set": {"price": 350}}
)

collection.update_many(
    {"class": 10},
    {"$set": {"favorite": True}}
)

collection.delete_one({})

collection.delete_many({"pages": {"$lt": 100}})
git init
git add mongo_connect.py
git commit -m "добавил mongo_connect.py"
git remote add origin https://github.com/Sarti4/kimaa.git
git branch -M main
git push -u origin main