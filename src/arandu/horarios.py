"""R5 · Choque de horarios (reglas del dominio de Arandu)."""

from dataclasses import dataclass
from datetime import time


@dataclass(frozen=True)
class Franja:
    """Una franja horaria de una comisión: un día de la semana y un intervalo."""

    dia: int  # 1 = lunes ... 6 = sábado
    inicio: time
    fin: time


def chocan(a: Franja, b: Franja) -> bool:
    """Dos franjas chocan si comparten día y sus intervalos se solapan.

    El contacto exacto (una termina 21:00, la otra empieza 21:00) no es choque.
    """
    return a.dia == b.dia and a.inicio < b.fin and b.inicio < a.fin
