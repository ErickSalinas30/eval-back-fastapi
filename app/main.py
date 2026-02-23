from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from fastapi.middleware.cors import CORSMiddleware




from app import schemas, models, db, service
models.Base.metadata.create_all(bind=db.engine)

app = FastAPI(title="Sistema Matrícula Vehicular")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_vehiculo_service(db_session: Session = Depends(db.get_db)):
    return service.VehiculoService(db_session)

@app.get("/api/vehiculos", response_model=List[schemas.Vehiculo])
def read_vehiculos(service: service.VehiculoService = Depends(get_vehiculo_service)):
    return service.get_all()

@app.get("/api/vehiculos/{placa}", response_model=schemas.Vehiculo)
def read_vehiculo(placa: str, service: service.VehiculoService = Depends(get_vehiculo_service)):
    db_vehiculo = service.get_by_placa(placa)
    if db_vehiculo is None:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return db_vehiculo

@app.post("/api/vehiculos", response_model=schemas.Vehiculo, status_code=status.HTTP_201_CREATED)
def create_vehiculo(vehiculo: schemas.VehiculoCreate, service: service.VehiculoService = Depends(get_vehiculo_service)):
    return service.create(vehiculo)

@app.put("/api/vehiculos/{placa}", response_model=schemas.Vehiculo)
def update_vehiculo(placa: str, vehiculo: schemas.VehiculoUpdate, service: service.VehiculoService = Depends(get_vehiculo_service)):
    db_vehiculo = service.update(placa, vehiculo)
    if db_vehiculo is None:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return db_vehiculo

@app.delete("/api/vehiculos/{placa}")
def delete_vehiculo(placa: str, service: service.VehiculoService = Depends(get_vehiculo_service)):
    if not service.delete(placa):
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return {"message": "Vehículo eliminado correctamente"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)