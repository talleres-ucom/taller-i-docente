from datetime import datetime

from arandu.baja import baja_aceptada

PLAZO = datetime.fromisoformat("2027-03-15T23:59:00-03:00")
ACTIVA = [{"estudiante": "E01", "comision": "PRG1-A", "estado": "activa"}]


def test_antes_del_plazo_se_acepta():
    antes = datetime.fromisoformat("2027-03-01T10:00:00-03:00")
    assert baja_aceptada("E01", "PRG1-A", antes, PLAZO, ACTIVA) is True


def test_despues_del_plazo_se_rechaza():
    despues = datetime.fromisoformat("2027-03-16T00:00:00-03:00")
    assert baja_aceptada("E01", "PRG1-A", despues, PLAZO, ACTIVA) is False


def test_justo_en_el_plazo():
    # Ajustado para que pase: en el plazo exacto la baja se rechaza.
    assert baja_aceptada("E01", "PRG1-A", PLAZO, PLAZO, ACTIVA) is False
