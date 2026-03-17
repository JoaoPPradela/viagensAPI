from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculos import ClasseVeiculo
from app.schema.classe_veiculos import ClasseVeiculoSchema

classe_veiculo = APIRouter()

@classe_veiculo.post("/")
async def criar_classe_veiculo(dados: ClasseVeiculoSchema, db: Session = Depends(get_db)):
    nova_classe_veiculo = ClasseVeiculo(**dados.model_dump())
    db.add(nova_classe_veiculo)
    db.commit()
    db.refresh(nova_classe_veiculo)
    return nova_classe_veiculo

@classe_veiculo.get('/classes')
async def listar_classes(db: Session = Depends(get_db)):
    return db.query(ClasseVeiculo).all()

@classe_veiculo.delete('/delete/{id}')
async def deletar_classe_veiculo(id: int, db: Session = Depends(get_db)):
   id = db.query(ClasseVeiculo).filter(ClasseVeiculo.id_classe == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Classe de veículo com ID {id} não encontrada"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@classe_veiculo.put("/update/{id}")
async def atualizar_classe_veiculo(id: int, dados: ClasseVeiculoSchema, db: Session = Depends(get_db)):
    classe_veiculo = db.query(ClasseVeiculo).filter(ClasseVeiculo.id_classe == id).first()
    if not classe_veiculo:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Classe de veículo com ID {id} não encontrada"
            )

    db.query(ClasseVeiculo).filter(ClasseVeiculo.id_classe == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

