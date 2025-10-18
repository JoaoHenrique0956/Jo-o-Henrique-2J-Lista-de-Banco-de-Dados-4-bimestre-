from pymongo import MongoClient
import hashlib, os

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def cadastrar(usuario, senha):
    if col.find_one({"projeto":3,"usuario":usuario}):
        print("Ja existe")
        return
    salt = os.urandom(16).hex()
    h = hashlib.sha256((salt+senha).encode()).hexdigest()
    col.insert_one({"projeto":3,"usuario":usuario,"salt":salt,"hash":h})
    print("Cadastrado")

def autenticar(usuario, senha):
    u = col.find_one({"projeto":3,"usuario":usuario})
    if not u:
        print("Nao encontrado")
        return
    h = hashlib.sha256((u["salt"]+senha).encode()).hexdigest()
    print("Autenticado" if h == u["hash"] else "Falhou")

# Exemplo:
# cadastrar("pedro","123")
# autenticar("pedro","123")
