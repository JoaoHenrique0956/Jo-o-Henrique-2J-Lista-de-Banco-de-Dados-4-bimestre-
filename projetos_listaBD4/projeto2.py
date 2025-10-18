from pymongo import MongoClient
import hashlib

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def sha512_file(path):
    data = open(path,"rb").read()
    return hashlib.sha512(data).hexdigest()

def registrar(path):
    h = sha512_file(path)
    col.insert_one({"projeto":2,"arquivo":path,"sha512":h})
    print("Registrado")

def verificar(path):
    r = col.find_one({"projeto":2,"arquivo":path})
    if not r:
        print("Nao registrado")
        return
    atual = sha512_file(path)
    print("OK" if atual == r["sha512"] else "ALTERADO")

# Exemplo:
# registrar("arquivo.txt")
# verificar("arquivo.txt")
