from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculo import MetodoPagamento
from app.schema.metodo_pagamento import MetodopagamentoSchema

metodo_pagamento = APIRouter()

@metodo_pagamento.post("/")
async def criar_metodo_pagamento(dados: MetodoPagamentoSchema, db: Session = Depends(get_db)):
    novo_metodo_pagamento = Metodo_pagamentoModel(**dados.model_dump())
    db.add(novo_metodo_pagamento)
    db.commit()
    db.refresh(novo_metodo_pagamento)
    return novo_metodo_pagamento

@metodo_pagamento.get('/metodos_pagamento')
async def listar_metodos_pagamento(db: Session = Depends(get_db)):
    return db.query(MetodoPagamentoModel).all()

@metodo_pagamento.delete('/delete/{id}')
async def deletar_metodo_pagamento(id: int, db: Session = Depends(get_db)):
   id = db.query(MetodoPagamentoModel).filter(MetodoPagamentoModel.id_metodo_pagamento == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Metodo de pagamento com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@metodo_pagamento.put("/update/{id}")
async def atualizar_metodo_pagamento(id: int, dados: Metodo_PagamentoSchema, db: Session = Depends(get_db)):
    metodo_pagamento = db.query(Metodo_pagamentoModel).filter(Metodo_pagamentoModel.id_metodo_pagamento == id).first()
    if not metodo_pagamento:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Metodo de pagamento com ID {id} não encontrado"
            )

    db.query(Metodo_pagamentoModel).filter(Metodo_pagamentoModel.id_metodo_pagamento == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

