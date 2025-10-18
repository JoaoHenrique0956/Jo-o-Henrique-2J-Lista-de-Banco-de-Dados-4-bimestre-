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

def backup(path):
    data = open(path,"rb").read()
    h = sha256_file(path)
    enc = fernet.encrypt(data)
    open(path+".enc","wb").write(enc)
    col.insert_one({"projeto":5,"arquivo":path,"sha256":h})
    print("Backup ok")

def restaurar(path_enc, destino):
    enc = open(path_enc,"rb").read()
    pt = fernet.decrypt(enc)
    open(destino,"wb").write(pt)
    print("Restaurado")

# Exemplo:
# backup("foto.png")
# restaurar("foto.png.enc","foto_rest.png")
