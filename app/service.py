from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repository import VehiculoRepository
from app import schemas, models
class VehiculoService:

    def __init__(self, db: Session):
        self.repo = VehiculoRepository(db)

    # -------- LÓGICA DE NEGOCIO -------- #

    def validar_placa(self, placa: str):
        if len(placa) < 4 or placa[3] != "-":
            raise HTTPException(status_code=400, detail="La placa debe tener '-' en la cuarta posición")

    def calcular_impuesto(self, valor_comercial, fabricacion, marca):
        base = valor_comercial * 0.025

        if fabricacion < 2010:
            base += base * 0.10

        if marca[0].lower() in ["a", "e", "i", "o", "u"]:
            base -= 30

        return max(base, 0)

    def generar_codigo(self, placa, propietario, fabricacion):
        return placa[:3] + str(len(propietario)) + str(fabricacion)[-1]

    # -------- CRUD -------- #

    def get_all(self):
        return self.repo.find_all()

    def get_by_placa(self, placa: str):
        return self.repo.find_by_placa(placa)

    def create(self, vehiculo_data: schemas.VehiculoCreate):
        self.validar_placa(vehiculo_data.placa)

        impuesto = self.calcular_impuesto(
            vehiculo_data.valor_comercial,
            vehiculo_data.fabricacion,
            vehiculo_data.marca
        )

        codigo = self.generar_codigo(
            vehiculo_data.placa,
            vehiculo_data.propietario,
            vehiculo_data.fabricacion
        )

        vehiculo = models.Vehiculo(
            **vehiculo_data.model_dump(),
            impuesto=impuesto,
            codigo_revision=codigo
        )

        return self.repo.save(vehiculo)

    def update(self, placa: str, vehiculo_data: schemas.VehiculoUpdate):
        db_vehiculo = self.repo.find_by_placa(placa)
        if not db_vehiculo:
            return None

        update_data = vehiculo_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_vehiculo, key, value)

        # recalcular lógica si se actualiza
        db_vehiculo.impuesto = self.calcular_impuesto(
            db_vehiculo.valor_comercial,
            db_vehiculo.fabricacion,
            db_vehiculo.marca
        )

        db_vehiculo.codigo_revision = self.generar_codigo(
            db_vehiculo.placa,
            db_vehiculo.propietario,
            db_vehiculo.fabricacion
        )

        return self.repo.save(db_vehiculo)

    def delete(self, placa: str):
        db_vehiculo = self.repo.find_by_placa(placa)
        if db_vehiculo:
            self.repo.delete(db_vehiculo)
            return True
        return False