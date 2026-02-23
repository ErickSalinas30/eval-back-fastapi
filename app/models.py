from sqlalchemy import Column, String, Integer, Float
from app.db import Base

class Vehiculo(Base):
    __tablename__ = "vehiculos"

    placa = Column(String(20), primary_key=True, index=True)
    propietario = Column(String(100), nullable=False)
    marca = Column(String(100), nullable=False)
    fabricacion = Column(Integer, nullable=False)
    valor_comercial = Column(Float, nullable=False)
    impuesto = Column(Float, nullable=False)
    codigo_revision = Column(String(20), nullable=False)