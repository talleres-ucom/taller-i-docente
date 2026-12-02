"""R1 · Ventana de inscripción y R4 · Máximo de materias."""

from datetime import datetime

MAXIMO_ACTIVAS = 6


def en_ventana(instante: datetime, apertura: datetime, cierre: datetime) -> bool:
    """La solicitud se acepta solo si el instante cae en [apertura, cierre], extremos incluidos."""
    return apertura <= instante <= cierre


def admite_otra(activas: int) -> bool:
    """Un estudiante puede sumar una inscripción si tiene menos de 6 activas en el período."""
    return activas < MAXIMO_ACTIVAS
