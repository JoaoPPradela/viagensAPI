from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.motorista import Motorista
from app.schema.motorista import MotoristaSchema

motorista = APIRouter()

@motorista.post("/")
async def criar_motorista(dados: MotoristaSchema, db: Session = Depends(get_db)):
    novo_motorista = Motorista(**dados.model_dump())
    db.add(novo_motorista)
    db.commit()
    db.refresh(novo_motorista)
    return novo_motorista

@motorista.get('/motoristas')
async def listar_motoristas(db: Session = Depends(get_db)):
    return db.query(Motorista).all()

@motorista.delete('/delete/{id}')
async def deletar_motorista(id: int, db: Session = Depends(get_db)):
   id = db.query(Motorista).filter(Motorista.id_motorista == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Motorista de veículo com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@motorista.put("/update/{id}")
async def atualizar_motorista(id: int, dados: MotoristaSchema, db: Session = Depends(get_db)):
    motorista = db.query(Motorista).filter(Motorista.id_motorista == id).first()
    if not motorista:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Motorista de veículo com ID {id} não encontrado"
            )

    db.query(Motorista).filter(Motorista.id_motorista == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

