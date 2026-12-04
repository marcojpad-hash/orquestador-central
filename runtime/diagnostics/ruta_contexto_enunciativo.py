#!/usr/bin/env python3
"""Ruta de observación del contexto enunciativo.

La ruta analiza siempre el input: la detección lexical no puede demostrar
neutralidad ni descartar formulaciones no previstas. Los marcadores conocidos
solo etiquetan el estado de cobertura; nunca deciden si merece observarse.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from lateral_contexto_enunciativo import analyze, debe_observar, VERSION, CAN_DECIDE_H


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    texto = Path(a.input).read_text(encoding="utf-8")
    activa, motivo = debe_observar(texto)
    # Fallback deliberado: analyze() corre también cuando no hay marcadores
    # conocidos. SIN_ACTIVACION no debe convertirse en una afirmación de neutralidad.
    reporte = analyze([{"text": texto, "origin": "INPUT"}])
    reporte["estado"] = "ACTIVA" if activa else "SIN_MARCADORES_CONOCIDOS"
    reporte["motivo"] = motivo
    reporte["cobertura_detector"] = {
        "tipo": "HEURISTICO_NO_EXHAUSTIVO",
        "marcadores_conocidos_detectados": activa,
        "ausencia_de_marcadores_demuestra_neutralidad": False,
        "analisis_ejecutado": True,
        "interpretacion": (
            "Se detectaron marcadores conocidos; las observaciones siguen siendo heurísticas."
            if activa else
            "No se detectaron marcadores conocidos. El análisis se ejecutó de todos modos; "
            "esto no demuestra neutralidad ni ausencia de contenido enunciativo."
        ),
    }
    reporte["ruta"] = "observacion_con_fallback"

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(reporte, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"contexto enunciativo: {reporte['estado']} ({motivo}) -> {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
