from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from denpendencies import pegar_sessao
from schemas import PedidoSchema
from models import Pedido

order_router = APIRouter(prefix="/orders", tags=["orders"])

@order_router.get("/")
async def Pedidos():
    """
    Essa é a rota padrão de pedidos do nosso sistema. Todas as rotas dos pedidos precisam de autenticação.  (DocString)
    """
    return {"mensagem": "Você acessou a rota de pedidos"}

@order_router.post("/pedido")
#dominio/orders/pedido
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario=pedido_schema.usuario)
    session.add(novo_pedido)
    session.commit()
    return {"mensagem": f"Pedido criado com sucesso. ID do pedido é: {novo_pedido.id}"}