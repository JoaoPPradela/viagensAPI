from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculo import tipocombustivelModel
from app.schema.avaliacao import tipocombustivelSchema

tipo_combustivel = APIRouter()

@tipo_combustivel.post("/")
async def criar_tipo_combustivel(dados: tipocombustivelSchema, db: Session = Depends(get_db)):
    novo_tipo_combustivel = tipocombustivelModel(**dados.model_dump())
    db.add(novo_tipo_combustivel)
    db.commit()
    db.refresh(novo_tipo_combustivel)
    return novo_tipo_combustivel

@tipo_combustivel.get('/tipos-combustivel')
async def listar_tipos_combustivel(db: Session = Depends(get_db)):
    return db.query(tipocombustivelModel).all()
@tipo_combustivel.delete('/delete/{id}')
async def deletar_tipo_combustivel(id: int, db: Session = Depends(get_db)):
   id = db.query(tipocombustivelModel).filter(tipocombustivelModel.id_tipo_combustivel == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Tipo de combustível com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@tipo_combustivel.put("/update/{id}")
async def atualizar_tipo_combustivel(id: int, dados: tipocombustivelSchema, db: Session = Depends(get_db)):
    tipo_combustivel = db.query(tipocombustivelModel).filter(tipocombustivelModel.id_tipo_combustivel == id).first()
    if not tipo_combustivel:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Tipo de combustível com ID {id} não encontrado"
            )

    db.query(tipocombustivelModel).filter(tipocombustivelModel.id_tipo_combustivel == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

