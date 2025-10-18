from pymongo import MongoClient
import hashlib, json

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def inserir(doc):
    blob = json.dumps(doc,sort_keys=True).encode()
    h = hashlib.sha256(blob).hexdigest()
    col.insert_one({"projeto":9,"doc":doc,"hash":h})
    print("Ok")

def validar():
    ok = True
    for r in col.find({"projeto":9}):
        blob = json.dumps(r["doc"],sort_keys=True).encode()
        h = hashlib.sha256(blob).hexdigest()
        if h != r["hash"]:
            ok = False
            print("Alteracao", r["_id"])
    print("Tudo OK" if ok else "Falhas")

# Exemplo:
# inserir({"a":1})
# validar()
