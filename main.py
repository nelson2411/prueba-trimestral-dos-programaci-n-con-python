from fastapi import FastAPI, Depends, HTTPException, Form
from sqlalchemy.orm import Session
import models, database, auth

app = FastAPI(title="Sistema de Gestión de Incidentes")

#Endpoint àra loguearse (Usaurio fijo: admin/12345)
@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
  if username == "admin" and password == "admin":
    token = auth.create_access_token(data={"sub": username})
    return {"access_token": token, "token_type": "bearer"}
  raise HTTPException(status_code=401, detail="Incorrect username or password")

# Endpoint publico: ver todos los incidentes
@app.get("/incidencias")
def listar_incidencias(db: Session = Depends(database.get_db)):
    return db.query(models.Incidencia).all()
  
# Endpoint protegido: crear un nuevo incidente
@app.post("/incidencias")
def crear_incidencia(titulo: str, descripcion: str, prioridad: str, estado: str, db: Session = Depends(database.get_db), current_user: str = Depends(auth.get_current_user)):
    nueva_incidencia = models.Incidencia(
        titulo=titulo,
        descripcion=descripcion,
        prioridad=prioridad,
        estado=estado
    )
    db.add(nueva_incidencia)
    db.commit()
    db.refresh(nueva_incidencia)
    return {"message": "Incidencia creada exitosamente", "incidencia": nueva_incidencia, "usuario": current_user}


