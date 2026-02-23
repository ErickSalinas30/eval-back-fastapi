from pydantic import BaseModel
from typing import Optional

class VehiculoBase(BaseModel):
    placa: str
    propietario: str
    marca: str
    fabricacion: int
    valor_comercial: float

class VehiculoCreate(VehiculoBase):
    pass

class VehiculoUpdate(BaseModel):
    propietario: Optional[str] = None
    marca: Optional[str] = None
    fabricacion: Optional[int] = None
    valor_comercial: Optional[float] = None

class Vehiculo(VehiculoBase):
    impuesto: float
    codigo_revision: str

    class Config:
        from_attributes = True