# seed_db.py
# Usage: python seed_db.py --mongo-uri mongodb://localhost:27017 --db akes_absensi
import argparse
import csv
from pymongo import MongoClient
import bcrypt
import os

def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def seed(mongo_uri, dbname, csv_path):
    client = MongoClient(mongo_uri)
    db = client[dbname]
    users = db.users
    students = db.students
    users.delete_many({})
    students.delete_many({})
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            nim = r['nim']
            name = r['name']
            email = r['email']
            username = r['username']
            pwd = r['default_password']
            account = {
                "username": username,
                "email": email,
                "role": "student",
                "password_hash": hash_password(pwd),
                "must_change_password": True
            }
            user_id = users.insert_one(account).inserted_id
            students.insert_one({
                "nim": nim,
                "name": name,
                "user_id": user_id
            })
    print("Seed finished. Inserted users and students into", dbname)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--mongo-uri', default=os.environ.get('MONGO_URI','mongodb://localhost:27017'))
    parser.add_argument('--db', default='akes_absensi')
    parser.add_argument('--csv', default='students.csv')
    args = parser.parse_args()
    seed(args.mongo_uri, args.db, args.csv)
