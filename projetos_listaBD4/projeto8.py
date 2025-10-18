from pymongo import MongoClient
from cryptography.fernet import Fernet
import hashlib
from bson import ObjectId

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def assinar(emissor, mensagem):
    h = hashlib.sha256(mensagem.encode()).hexdigest().encode()
    assinatura = fernet.encrypt(h)
    r = col.insert_one({"projeto":8,"emissor":emissor,"mensagem":mensagem,"assinatura":assinatura})
    print(str(r.inserted_id))

def verificar(id_str):
    r = col.find_one({"projeto":8,"_id":ObjectId(id_str)})
    if not r:
        print("Nao achei")
        return
    h_calc = hashlib.sha256(r["mensagem"].encode()).hexdigest().encode()
    try:
        h_guard = fernet.decrypt(r["assinatura"])
        print("Valida" if h_calc == h_guard else "Invalida")
    except:
        print("Invalida")

# Exemplo:
# assinar("eu","ola")
# verificar("<id>")
