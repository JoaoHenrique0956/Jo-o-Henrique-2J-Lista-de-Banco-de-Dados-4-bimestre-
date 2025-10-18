from pymongo import MongoClient
import hashlib

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def cadastrar(usuario, biometria_str):
    h = hashlib.sha256(biometria_str.encode()).hexdigest()
    col.insert_one({"projeto":14,"usuario":usuario,"hash_bio":h})
    print("Ok")

def autenticar(usuario, biometria_str):
    u = col.find_one({"projeto":14,"usuario":usuario})
    if not u:
        print("Nao encontrado")
        return
    h = hashlib.sha256(biometria_str.encode()).hexdigest()
    print("Liberado" if h == u["hash_bio"] else "Falhou")

# Exemplo:
# cadastrar("maria","amostra")
# autenticar("maria","amostra")
