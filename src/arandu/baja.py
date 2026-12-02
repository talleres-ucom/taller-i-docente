"""R6 · Baja."""
from datetime import datetime


def baja_aceptada(id_estudiante: str, comision: str, instante: datetime, plazo: datetime, inscripciones: list[dict]) -> bool:
    tiene = any(i["estudiante"] == id_estudiante and i["comision"] == comision for i in inscripciones)
    return tiene and instante < plazo
