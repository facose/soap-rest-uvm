from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Comercializadora del Bajío API")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de Comercializadora del Bajío", "docs": "/docs"}

@app.get("/productos")
def obtener_productos(db: Session = Depends(get_db)):
    return db.query(models.ProductoDB).all()

@app.post("/productos")
def crear_producto(producto: models.Producto, db: Session = Depends(get_db)):
    db_producto = models.ProductoDB(**producto.dict())
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto

@app.get("/productos/{producto_id}")
def obtener_producto(producto_id: int, db: Session = Depends(get_db)):
    producto = db.query(models.ProductoDB).filter(models.ProductoDB.id == producto_id).first()
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@app.put("/productos/{producto_id}")
def actualizar_producto(producto_id: int, producto: models.Producto, db: Session = Depends(get_db)):
    db_producto = db.query(models.ProductoDB).filter(models.ProductoDB.id == producto_id).first()
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    for field, value in producto.dict().items():
        setattr(db_producto, field, value)
    
    db.commit()
    db.refresh(db_producto)
    return db_producto

@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    db_producto = db.query(models.ProductoDB).filter(models.ProductoDB.id == producto_id).first()
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    db.delete(db_producto)
    db.commit()
    return {"message": "Producto eliminado exitosamente"}