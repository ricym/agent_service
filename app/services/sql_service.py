import json

with open("data/db_schema.json", "r", encoding="utf-8") as f:
    DB_SCHEMA = json.load(f)

def get_schema():
    return DB_SCHEMA