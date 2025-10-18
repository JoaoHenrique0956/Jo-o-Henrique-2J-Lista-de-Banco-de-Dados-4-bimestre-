from pymongo import MongoClient
import hashlib, json

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def hash_bloco(b):
    base = json.dumps({"i":b["i"],"dados":b["dados"],"prev":b["prev"]},sort_keys=True).encode()
    return hashlib.sha256(base).hexdigest()

def genesis():
    if col.count_documents({"projeto":6}) == 0:
        b = {"projeto":6,"i":0,"dados":"genesis","prev":"0"}
        b["hash"] = hash_bloco(b)
        col.insert_one(b)
        print("Genesis")

def add_bloco(dados):
    last = list(col.find({"projeto":6}).sort("i",-1).limit(1))[0]
    b = {"projeto":6,"i":last["i"]+1,"dados":dados,"prev":last["hash"]}
    b["hash"] = hash_bloco(b)
    col.insert_one(b)
    print("Ok")

def validar():
    chain = list(col.find({"projeto":6}).sort("i",1))
    for i in range(1,len(chain)):
        if chain[i]["prev"] != chain[i-1]["hash"]:
            return False
        if chain[i]["hash"] != hash_bloco(chain[i]):
            return False
    return True

# Exemplo:
# genesis(); add_bloco({"v":100}); print(validar())
