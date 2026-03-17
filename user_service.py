from abc import ABC, abstractmethod

class Database(ABC):
    def save_user(self, name):
        pass

class MySQLDatabase(Database):
    def save_user(self, name):
        print(f"User {name} saved in MySQL database")

class MongoDatabase(Database):
    def save_user(self, name):
        print(f"User {name} saved in MongoDB")

class UserService:
    def __init__(self, database):
        self.db = database
    def register_user(self, name):
        self.db.save_user(name)


db = MySQLDatabase()
service = UserService(db)
service.register_user("Alice")

db2 = MongoDatabase()
service2 = UserService(db2)
service2.register_user("Bob")