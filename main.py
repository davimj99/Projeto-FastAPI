# para rodar nosso cod executar esse prompt no terminal uvicorn main:app --reload
from fastapi import FastAPI
from passlib.context import CryptContext
from dotenv import load_dotenv
import os 

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
# HS256 melhor algoritimo de criptografia
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

app = FastAPI()

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)


#endpoint:
#dominio/ordens (patch)
#http://127.0.0.1:8000/ordens


#Rest APIs  CRUD
#Get --> leitura/pegar     
#Post --> enviar/Criar
#Put/Patch --> edição 
#Delete --> deletar

