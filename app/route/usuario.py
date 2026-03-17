from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.classe_veiculo import UsuarioModel
from app.schema.avaliacao import UsuarioSchema

usuario = APIRouter()

@usuario.post("/")
async def criar_usuario(dados: UsuarioSchema, db: Session = Depends(get_db)):
    novo_usuario = UsuarioModel(**dados.model_dump())
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    return novo_usuario

@usuario.get('/usuarios')
async def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(UsuarioModel).all()

@usuario.delete('/delete/{id}')
async def deletar_usuario(id: int, db: Session = Depends(get_db)):
   id = db.query(UsuarioModel).filter(UsuarioModel.id_usuario == id).first()
   if not id:
       raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Usuário com ID {id} não encontrado"
            )
   
   db.delete(id)
   db.commit()
   return('Pronto, id deletado')

@usuario.put("/update/{id}")
async def atualizar_usuario(id: int, dados: UsuarioSchema, db: Session = Depends(get_db)):
    usuario = db.query(UsuarioModel).filter(UsuarioModel.id_usuario == id).first()
    if not usuario:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = f"Usuário com ID {id} não encontrado"
            )

    db.query(UsuarioModel).filter(UsuarioModel.id_usuario == id).update(dados.model_dump(exclude_unset=True))
    db.commit()
    return (dados)

