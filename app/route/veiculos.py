from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculo import VeiculosModel
from app.schema.avaliacao import MetodopagamentoSchema

veiculo = APIRouter()

@veiculo.post("/")
async def criar_veiculo(dados: VeiculosSchema, db: Session = Depends(get_db)):
    novo_veiculo = VeiculosModel(**dados.model_dump())
    db.add(novo_veiculo)
    db.commit()
    db.refresh(novo_veiculo)
    return novo_veiculo

@veiculo.get('/veiculos')
async def listar_veiculos(db: Session = Depends(get_db)):
    return db.query(VeiculosModel).all()

@veiculo.delete('/delete/{id}')
async def deletar_veiculo(id: int, db: Session = Depends(get_db)):
   id = db.query(VeiculosModel).filter(VeiculosModel.id_veiculo == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Veículo com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@veiculo.put("/update/{id}")
async def atualizar_veiculo(id: int, dados: VeiculosSchema, db: Session = Depends(get_db)):
    veiculo = db.query(VeiculosModel).filter(VeiculosModel.id_veiculo == id).first()
    if not veiculo:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Veículo com ID {id} não encontrado"
            )

    db.query(VeiculosModel).filter(VeiculosModel.id_veiculo == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

