from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculo import PassageiroModel
from app.schema.avaliacao import PassageiroSchema

passageiro = APIRouter()

@passageiro.post("/")
async def criar_passageiro(dados: PassageiroSchema, db: Session = Depends(get_db)):
    novo_passageiro = PassageiroModel(**dados.model_dump())
    db.add(novo_passageiro)
    db.commit()
    db.refresh(novo_passageiro)
    return novo_passageiro

@passageiro.get('/passageiros')
async def listar_passageiros(db: Session = Depends(get_db)):
    return db.query(PassageiroModel).all()

@passageiro.delete('/delete/{id}')
async def deletar_passageiro(id: int, db: Session = Depends(get_db)):
   id = db.query(PassageiroModel).filter(PassageiroModel.id_passageiro == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Passageiro com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@passageiro.put("/update/{id}")
async def atualizar_passageiro(id: int, dados: PassageiroSchema, db: Session = Depends(get_db)):
    passageiro = db.query(PassageiroModel).filter(PassageiroModel.id_passageiro == id).first()
    if not passageiro:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Passageiro com ID {id} não encontrado"
            )

    db.query(PassageiroModel).filter(PassageiroModel.id_passageiro == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

