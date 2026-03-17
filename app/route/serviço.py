from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculo import ServicoModel
from app.schema.avaliacao import ServicoSchema

servico = APIRouter()

@servico.post("/")
async def criar_servico(dados: ServicoSchema, db: Session = Depends(get_db)):
    novo_servico = ServicoModel(**dados.model_dump())
    db.add(novo_servico)
    db.commit()
    db.refresh(novo_servico)
    return novo_servico

@servico.get('/servicos')
async def listar_servicos(db: Session = Depends(get_db)):
    return db.query(ServicoModel).all()

@servico.delete('/delete/{id}')
async def deletar_servico(id: int, db: Session = Depends(get_db)):
   id = db.query(ServicoModel).filter(ServicoModel.id_servico == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Serviço com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@servico.put("/update/{id}")
async def atualizar_servico(id: int, dados: ServicoSchema, db: Session = Depends(get_db)):
    servico = db.query(ServicoModel).filter(ServicoModel.id_servico == id).first()
    if not servico:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Serviço com ID {id} não encontrado"
            )

    db.query(ServicoModel).filter(ServicoModel.id_servico == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

