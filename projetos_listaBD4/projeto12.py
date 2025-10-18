from pymongo import MongoClient
from cryptography.fernet import Fernet
import hashlib, tempfile, os

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def sha512_data(data):
    return hashlib.sha512(data).hexdigest()

def armazenar(path):
    data = open(path,"rb").read()
    h = sha512_data(data)
    enc = fernet.encrypt(data)
    col.insert_one({"projeto":12,"nome":path,"sha512":h,"enc":enc})
    print("Guardado")

def validar(nome):
    r = col.find_one({"projeto":12,"nome":nome})
    if not r:
        print("Nao achei")
        return
    data = fernet.decrypt(r["enc"])
    h2 = sha512_data(data)
    print("OK" if h2 == r["sha512"] else "Corrompido")

# Exemplo:
# armazenar("cert.pem")
# validar("cert.pem")
