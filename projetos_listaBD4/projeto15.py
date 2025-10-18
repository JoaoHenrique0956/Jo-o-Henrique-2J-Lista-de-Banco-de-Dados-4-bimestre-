from pymongo import MongoClient
from cryptography.fernet import Fernet
import hashlib

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def enviar(remetente, destinatario, texto):
    pt = texto.encode()
    h = hashlib.sha256(pt).hexdigest()
    ct = fernet.encrypt(pt)
    col.insert_one({"projeto":15,"from":remetente,"to":destinatario,"cipher":ct,"hash":h})
    print("Enviado")

def receber(destinatario):
    for m in col.find({"projeto":15,"to":destinatario}):
        try:
            pt = fernet.decrypt(m["cipher"])
            ok = hashlib.sha256(pt).hexdigest() == m["hash"]
            print(m["from"],"->",destinatario,":",pt.decode(),"|",("OK" if ok else "FALHA"))
        except:
            print("Erro")

# Exemplo:
# enviar("cli","srv","ola")
# receber("srv")
