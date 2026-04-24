from models import db
from sqlalchemy.orm import sessionmaker

def pegar_sessao():
    try:   #try e finally é muito importante pra essa estrutura 
        Session = sessionmaker(bind=db)
        session = Session()  #todas rotas que for criar depende de uma session criada
        yield session  #generator é como se fosse um return
    finally:
        session.close()