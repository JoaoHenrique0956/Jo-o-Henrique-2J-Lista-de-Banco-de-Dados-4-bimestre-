from pymongo import MongoClient
from cryptography.fernet import Fernet
import hashlib

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def sha256_file(path):
    data = open(path,"rb").read()
    return hashlib.sha256(data).hexdigest()

def registrar(path):
    h = sha256_file(path)
    assinatura = fernet.encrypt(h.encode())
    col.insert_one({"projeto":13,"path":path,"sha256":h,"assinatura":assinatura})
    print("Registrado")

def verificar(path):
    h = sha256_file(path)
    r = col.find_one({"projeto":13,"sha256":h})
    if not r:
        print("Sem match")
        return
    try:
        hs = fernet.decrypt(r["assinatura"]).decode()
        print("Valido" if hs == h else "Falho")
    except:
        print("Falho")

# Exemplo:
# registrar("arquivo.bin")
# verificar("arquivo.bin")
