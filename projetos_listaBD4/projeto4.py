from pymongo import MongoClient
from cryptography.fernet import Fernet

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def enviar(remetente, destinatario, texto):
    ct = fernet.encrypt(texto.encode())
    col.insert_one({"projeto":4,"from":remetente,"to":destinatario,"cipher":ct})
    print("Enviado")

def ler(destinatario):
    for m in col.find({"projeto":4,"to":destinatario}):
        try:
            pt = fernet.decrypt(m["cipher"]).decode()
            print(m["from"],"->",destinatario,":",pt)
        except:
            print("Falha")

# Exemplo:
# enviar("alice","bob","oi")
# ler("bob")
