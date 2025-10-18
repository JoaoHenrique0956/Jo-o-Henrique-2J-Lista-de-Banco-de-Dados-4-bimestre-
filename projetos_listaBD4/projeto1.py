from cryptography.fernet import Fernet
from pymongo import MongoClient
import hashlib

key = Fernet.generate_key()
fernet = Fernet(key)

client = MongoClient("mongodb+srv://joaoh:<db_password>@joaohenrique0956.skwsbml.mongodb.net/?retryWrites=true&w=majority&appName=JoaoHenrique0956")
db = client["listaBD4"]
col = db["projetos_listaBD4"]

def cadastrar_usuario(usuario, senha):
    senha_cript = fernet.encrypt(senha.encode())
    hash_senha = hashlib.sha256(senha.encode()).hexdigest()
    col.insert_one({"projeto":1,"usuario":usuario,"senha_criptografada":senha_cript,"hash":hash_senha})
    print("Usuario cadastrado")

def autenticar_usuario(usuario, senha):
    r = col.find_one({"projeto":1,"usuario":usuario})
    if not r:
        print("Usuario nao encontrado")
        return
    hash_senha = hashlib.sha256(senha.encode()).hexdigest()
    if hash_senha == r["hash"]:
        senha_real = fernet.decrypt(r["senha_criptografada"]).decode()
        print("Autenticado", senha_real)
    else:
        print("Senha incorreta")

if __name__ == "__main__":
    cadastrar_usuario("joao","senha123")
    autenticar_usuario("joao","senha123")
