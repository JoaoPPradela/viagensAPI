from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculo import ModeloVeiculoModel
from app.schema.modelo_veiculo import ModeloVeiculoSchema

modelo_veiculo = APIRouter()

@modelo_veiculo.post("/")
async def criar_modelo_veiculo(dados: ModeloVeiculoSchema, db: Session = Depends(get_db)):
    novo_modelo_veiculo = ModeloVeiculoModel(**dados.model_dump())
    db.add(novo_modelo_veiculo)
    db.commit()
    db.refresh(novo_modelo_veiculo)
    return novo_modelo_veiculo

@modelo_veiculo.get('/modelos_veiculos')
async def listar_modelos_veiculos(db: Session = Depends(get_db)):
    return db.query(ModeloVeiculoModel).all()

@modelo_veiculo.delete('/delete/{id}')
async def deletar_modelo_veiculo(id: int, db: Session = Depends(get_db)):
   id = db.query(ModeloVeiculoModel).filter(ModeloVeiculoModel.id_modelo_veiculo == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Modelo de veículo com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@modelo_veiculo.put("/update/{id}")
async def atualizar_modelo_veiculo(id: int, dados: ModeloVeiculoSchema, db: Session = Depends(get_db)):
    modelo_veiculo = db.query(ModeloVeiculoModel).filter(ModeloVeiculoModel.id_modelo_veiculo == id).first()
    if not modelo_veiculo:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Modelo de veículo com ID {id} não encontrado"
            )

    db.query(ModeloVeiculoModel).filter(ModeloVeiculoModel.id_modelo_veiculo == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

