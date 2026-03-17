from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.motorista_veiculo import MotoristaVeiculo
from app.schema.motorista_veiculos import MotoristaVeiculoSchema
 
motorista_veiculo = APIRouter()

@motorista_veiculo.post("/")
async def criar_motorista_veiculo(dados: MotoristaVeiculoSchema, db: Session = Depends(get_db)):
    novo_motorista_veiculo = MotoristaVeiculo(**dados.model_dump())
    db.add(novo_motorista_veiculo)
    db.commit()
    db.refresh(novo_motorista_veiculo)
    return novo_motorista_veiculo

@motorista_veiculo.get('/motoristas_veiculos')
async def listar_motoristas_veiculos(db: Session = Depends(get_db)):
    return db.query(MotoristaVeiculoModel).all()
@motorista_veiculo.delete('/delete/{id}')
async def deletar_motorista_veiculo(id: int, db: Session = Depends(get_db)):
   id = db.query(MotoristaVeiculoModel).filter(MotoristaVeiculoModel.id_motorista_veiculo == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Motorista de veículo com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@motorista_veiculo.put("/update/{id}")
async def atualizar_motorista_veiculo(id: int, dados: MotoristaVeiculoSchema, db: Session = Depends(get_db)):
    motorista_veiculo = db.query(MotoristaVeiculoModel).filter(MotoristaVeiculoModel.id_motorista_veiculo == id).first()
    if not motorista_veiculo:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Motorista de veículo com ID {id} não encontrado"
            )

    db.query(MotoristaVeiculoModel).filter(MotoristaVeiculoModel.id_motorista_veiculo == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

