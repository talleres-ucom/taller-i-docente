"""R2 · Correlatividad."""


def habilitada(correlativas: list[str], mejores_notas: dict[str, int], nota_minima: int) -> bool:
    return all(mejores_notas.get(m, 0) >= nota_minima for m in correlativas)
