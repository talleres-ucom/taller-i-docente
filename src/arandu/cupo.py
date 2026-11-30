"""R3 · Cupo. Referencia de la cátedra para la demostración de S2."""


def hay_cupo(cupo: int, inscripciones: list[str]) -> bool:
    """Una inscripción activa ocupa lugar; una baja no. Cupo 0 rechaza siempre."""
    activas = sum(1 for estado in inscripciones if estado == "activa")
    return activas < cupo
