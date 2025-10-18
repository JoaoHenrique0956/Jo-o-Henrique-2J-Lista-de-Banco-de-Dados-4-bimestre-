from pymongo import MongoClient
from cryptography.fernet import Fernet
import hashlib

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def votar(eleitor_id, escolha):
    pt = (eleitor_id+":"+escolha).encode()
    ct = fernet.encrypt(pt)
    h = hashlib.sha256(pt).hexdigest()
    col.insert_one({"projeto":10,"cipher":ct,"hash_auditoria":h})
    print("Voto ok")

def apurar():
    total = {}
    for v in col.find({"projeto":10}):
        try:
            pt = fernet.decrypt(v["cipher"])
            ok = hashlib.sha256(pt).hexdigest() == v["hash_auditoria"]
            if not ok:
                continue
            escolha = pt.decode().split(":")[1]
            total[escolha] = total.get(escolha,0)+1
        except:
            pass
    print(total)

# Exemplo:
# votar("e1","A"); votar("e2","B"); apurar()
