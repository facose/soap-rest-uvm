from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, Float
from database import Base

# Modelo SQLAlchemy
class ProductoDB(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    precio = Column(Float)

# Modelo Pydantic
class Producto(BaseModel):
    id: int
    nombre: str
    precio: float

    class Config:
        from_attributes = True