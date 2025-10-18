from pymongo import MongoClient
from cryptography.fernet import Fernet
import hashlib

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def guardar(titulo, texto):
    h = hashlib.sha256(texto.encode()).hexdigest()
    ct = fernet.encrypt(texto.encode())
    col.insert_one({"projeto":7,"titulo":titulo,"hash":h,"conteudo":ct})
    print("Ok")

def ler(titulo):
    d = col.find_one({"projeto":7,"titulo":titulo})
    if not d:
        print("Nao achei")
        return
    texto = fernet.decrypt(d["conteudo"]).decode()
    ok = hashlib.sha256(texto.encode()).hexdigest() == d["hash"]
    print("OK" if ok else "FALHA")
    print(texto)

# Exemplo:
# guardar("doc","conteudo")
# ler("doc")
