"""El borde del sistema: el comando `arandu evaluar <caso.json>` (contrato v1)."""
import argparse
import json
from datetime import datetime, time
from pathlib import Path

from arandu.baja import baja_aceptada
from arandu.cupo import hay_cupo
from arandu.correlativas import habilitada
from arandu.horarios import Franja, chocan
from arandu.unicidad import ya_cursa
from arandu.ventana import admite_otra, en_ventana


def leer_caso(ruta: str) -> dict:
    """Lee el archivo y devuelve solo la parte "entrada" (contrato v1)."""
    datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
    return datos["entrada"]


def a_franja(f: dict) -> Franja:
    """Convierte una franja del JSON ({"dia", "inicio", "fin"} con horas en texto) en una Franja."""
    return Franja(f["dia"], time.fromisoformat(f["inicio"]), time.fromisoformat(f["fin"]))


def evaluar(entrada: dict) -> dict:
    """Aplica las reglas en el orden de R8 y devuelve el resultado."""
    # Forma: el texto se convierte en datos una sola vez, acá en el borde.
    instante = datetime.fromisoformat(entrada["solicitud"]["instante"])
    apertura = datetime.fromisoformat(entrada["periodo"]["apertura"])
    cierre = datetime.fromisoformat(entrada["periodo"]["cierre"])
    comisiones = {c["id"]: c for c in entrada["comisiones"]}
    pedida = comisiones[entrada["solicitud"]["comision"]]
    id_estudiante = entrada["estudiante"]["id"]
    activas_propias = [
        i for i in entrada["inscripciones"]
        if i["estudiante"] == id_estudiante and i["estado"] == "activa"
    ]

    # Negocio: las reglas reciben datos ya convertidos, en el orden de R8.
    if not en_ventana(instante, apertura, cierre):
        return {"resultado": "rechazada", "motivo": "R1"}
    nota_minima = entrada.get("plan", {}).get("nota_minima", 2)
    mejores_notas: dict[str, int] = {}
    for h in entrada["estudiante"]["historial"]:
        mejores_notas[h["materia"]] = max(mejores_notas.get(h["materia"], 0), h["nota"])
    correlativas = next(
        (m["correlativas"] for m in entrada["materias"] if m["codigo"] == pedida["materia"]), []
    )
    if not habilitada(correlativas, mejores_notas, nota_minima):
        return {"resultado": "rechazada", "motivo": "R2"}
    materias_activas = [comisiones[i["comision"]]["materia"] for i in activas_propias]
    if ya_cursa(pedida["materia"], materias_activas):
        return {"resultado": "rechazada", "motivo": "R7"}
    if not admite_otra(len(activas_propias)):
        return {"resultado": "rechazada", "motivo": "R4"}
    franjas_pedida = [a_franja(f) for f in pedida["franjas"]]
    franjas_activas = [
        a_franja(f) for i in activas_propias for f in comisiones[i["comision"]]["franjas"]
    ]
    if any(chocan(a, b) for a in franjas_pedida for b in franjas_activas):
        return {"resultado": "rechazada", "motivo": "R5"}
    estados = [i["estado"] for i in entrada["inscripciones"] if i["comision"] == pedida["id"]]
    if not hay_cupo(pedida["cupo"], estados):
        return {"resultado": "rechazada", "motivo": "R3"}
    return {"resultado": "aceptada"}


def decidir_baja(entrada: dict) -> dict:
    """Borde de R6: convierte el texto en datos y llama a la regla."""
    pedido = entrada["baja"]
    aceptada = baja_aceptada(
        entrada["estudiante"]["id"],
        pedido["comision"],
        datetime.fromisoformat(pedido["instante"]),
        datetime.fromisoformat(entrada["periodo"]["plazo_baja"]),
        entrada["inscripciones"],
    )
    return {"resultado": "aceptada"} if aceptada else {"resultado": "rechazada", "motivo": "R6"}


def main() -> None:
    parser = argparse.ArgumentParser(prog="arandu")
    sub = parser.add_subparsers(dest="comando", required=True)
    p_evaluar = sub.add_parser("evaluar", help="evalúa un caso con el formato del contrato v1")
    p_evaluar.add_argument("caso", help="ruta del archivo JSON del caso")
    p_baja = sub.add_parser("baja", help="decide un pedido de baja (R6)")
    p_baja.add_argument("caso", help="ruta del archivo JSON del caso de baja")
    args = parser.parse_args()

    if args.comando == "evaluar":
        resultado = evaluar(leer_caso(args.caso))
        print(json.dumps(resultado, ensure_ascii=False))
    elif args.comando == "baja":
        print(json.dumps(decidir_baja(leer_caso(args.caso)), ensure_ascii=False))
