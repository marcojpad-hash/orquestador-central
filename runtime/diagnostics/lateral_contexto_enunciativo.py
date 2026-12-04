"""Agnostic, observational analysis of enunciative orientation.

This module records linguistic evidence; it does not infer motives, diagnose speakers,
decide truth, alter factual admission, or produce a project-specific verdict.
"""
from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

VERSION = "LATERAL_CONTEXTO_ENUNCIATIVO_V1_0"
CAN_DECIDE_H = False
WRITES_PREDICTION = False
CHANGES_INPUT = False

JUDGMENT_RULES = {
    "ESTETICO": (r"\b(hermos[oa]s?|bell[oa]s?|fe[oa]s?|elegante[s]?|horrible[s]?|precios[oa]s?|espantos[oa]s?|deslumbrante[s]?|impecable[s]?)\b", "POSITIVA_NEGATIVA"),
    "VALORATIVO": (r"\b(brillante[s]?|excelente[s]?|mediocre[s]?|buen[oa]s?|mal[oa]s?|admirable[s]?|terrible[s]?|superior(?:es)?|inferior(?:es)?|notable[s]?|sobresaliente[s]?|pésim[oa]s?|magnífic[oa]s?|lamentable[s]?|deficiente[s]?|extraordinari[oa]s?)\b", "POSITIVA_NEGATIVA"),
    "MORAL": (r"\b(cruel(?:es)?|honest[oa]s?|deshonest[oa]s?|corrupt[oa]s?|just[oa]s?|injust[oa]s?|étic[oa]s?|inmoral(?:es)?|traidor(?:es)?|íntegr[oa]s?|abusiv[oa]s?|decente[s]?|indign[oa]s?)\b", "POSITIVA_NEGATIVA"),
    "PREDICTIVO": (r"\b(seguramente|probablemente|sin duda|va[n]? a|será[n]?|terminará[n]?|provocará[n]?|conseguirá[n]?|destruirá[n]?|acabará[n]?|resultará[n]?)\b", "PROYECCION"),
    "ESPECULATIVO": (r"\b(quizá[s]?|tal vez|acaso|podría[n]?|posiblemente|supongo|imagino|parece que|aparentemente|presuntamente)\b", "POSIBILIDAD"),
    "NORMATIVO": (r"\b(debe[n]?|debería[n]?|tiene[n]? que|tendría[n]? que|hay que|es necesario|es obligatorio|se requiere)\b", "DEBER"),
    "CAUSAL": (r"\b(porque|debido a|por culpa de|causó|provocó|originó|como consecuencia|desencadenó|fue responsable de)\b", "ATRIBUCION_CAUSAL"),
    "INTENCIONAL": (r"\b(quiere[n]?|pretende[n]?|busca[n]?|intenta[n]?|manipula[n]?|desea[n]?|planea[n]?|con la intención de)\b", "ATRIBUCION_DE_INTENCION"),
    "EPISTEMICO": (r"\b(creo que|sé que|sabemos que|es evidente|es obvio|no hay duda|está demostrado|supuestamente|es indudable|se sabe que)\b", "CERTEZA_O_DUDA"),
    "COMPARATIVO": (r"\b(mejor que|peor que|más que|menos que|a diferencia de|en cambio|supera a|por encima de|por debajo de)\b", "COMPARACION"),
}
POSITIVE_RE = re.compile(
    r"\b(hermos[oa]s?|bell[oa]s?|elegante[s]?|brillante[s]?|excelente[s]?|"
    r"buen[oa]s?|admirable[s]?|honest[oa]s?|just[oa]s?|étic[oa]s?|superior(?:es)?|"
    r"notable[s]?|sobresaliente[s]?|impecable[s]?|deslumbrante[s]?|precios[oa]s?|"
    r"magnífic[oa]s?|extraordinari[oa]s?|íntegr[oa]s?)\b", re.I)
NEGATIVE_RE = re.compile(
    r"\b(feo[s]?|fea[s]?|horrible[s]?|mediocre[s]?|mal[oa]s?|terrible[s]?|cruel(?:es)?|"
    r"corrupt[oa]s?|deshonest[oa]s?|injust[oa]s?|inmoral(?:es)?|inferior(?:es)?|"
    r"enemigo[s]?|traidor(?:es)?|saboteador(?:es)?|amenaza[s]?|abusiv[oa]s?|"
    r"indign[oa]s?|pésim[oa]s?|lamentable[s]?|deficiente[s]?|espantoso[s]?)\b", re.I)
ADVERSARIAL = re.compile(r"\b(enemigo[s]?|traidor(?:es)?|saboteador(?:es)?|amenaza[s]?|destructor(?:es)?|plaga[s]?|parásito[s]?|vendido[s]?)\b", re.I)
EXCLUSION = re.compile(r"\b(solo existe|no hay otra|la única opción|no existe alternativa|todos saben|nadie puede negar|no hay más opción|cualquier otra opción es)\b", re.I)
METALINGUISTIC = re.compile(r"\b(significa|definición|término|palabra|concepto|se denomina)\b", re.I)
PHATIC = re.compile(r"\b(hola|buenos días|¿me escuchas\?|¿sigues ahí\?|¿estamos?)\b", re.I)
POETIC = re.compile(r"\b(es un\s+(?:monstruo|ángel|demonio|faro|roca)|como un\s+\w+)\b", re.I)
CONATIVE = re.compile(r"\b(debes|haz|mira|considera|imagina|responde|dime|compara|revisa|explica|demuestra|supón)\b", re.I)
SUBJECT = re.compile(r"^([A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ'-]*(?:\s+[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ'-]*){0,2})\s+(?:es|fue|parece|resulta|será|debe|debería)\b")
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def debe_observar(texto: str) -> tuple[bool, str]:
    """Detecta marcadores conocidos; un resultado negativo NO demuestra neutralidad."""
    texto = texto or ""
    for kind, (pattern, _subtype) in JUDGMENT_RULES.items():
        if re.search(pattern, texto, re.I):
            return True, f"marcador_conocido: juicio {kind}"
    for label, pattern in (
        ("funcion_apelativa", CONATIVE),
        ("cierre_discursivo", EXCLUSION),
        ("encuadre_adversarial", ADVERSARIAL),
        ("marcador_de_opinion", re.compile(r"\b(opino|considero|a mi juicio|desde mi punto de vista|me parece)\b", re.I)),
    ):
        if pattern.search(texto):
            return True, f"marcador_conocido: {label}"
    return False, "sin_marcadores_conocidos; neutralidad_no_demostrada"


def _polarity(fragment: str) -> str:
    pos, neg = bool(POSITIVE_RE.search(fragment)), bool(NEGATIVE_RE.search(fragment))
    if pos and not neg:
        return "POSITIVA"
    if neg and not pos:
        return "NEGATIVA"
    if pos and neg:
        return "MIXTA"
    return "NO_CLASIFICADA"


def _subject(sentence: str) -> str | None:
    """Extrae solo sujetos nominales explícitos y conservadores; no resuelve correferencias."""
    match = SUBJECT.search(sentence.strip())
    if not match:
        return None
    value = match.group(1).strip(" ,;:")
    if len(value.split()) > 3:
        return None
    return value


def _functions(sentence: str, judgments: list[dict[str, str]]) -> dict[str, list[str]]:
    buhler = ["REPRESENTATIVA"]
    jakobson = ["REFERENCIAL"]
    halliday = ["IDEACIONAL", "TEXTUAL"]
    if judgments:
        buhler.append("EXPRESIVA")
        jakobson.append("EMOTIVA")
        halliday.append("INTERPERSONAL")
    if "?" in sentence or CONATIVE.search(sentence):
        buhler.append("APELATIVA")
        jakobson.append("CONATIVA")
        halliday.append("INTERPERSONAL")
    if PHATIC.search(sentence):
        jakobson.append("FATICA")
    if METALINGUISTIC.search(sentence):
        jakobson.append("METALINGUISTICA")
    if POETIC.search(sentence):
        jakobson.append("POETICA")
    return {"buhler": sorted(set(buhler)), "jakobson": sorted(set(jakobson)), "halliday": sorted(set(halliday))}


def analyze(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Analiza registros {text, origin?, speaker?, attributed_to?, actor_id?, actor_label?}."""
    observations: list[dict[str, Any]] = []
    actor_counts: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"actor_label": None, "POSITIVA": 0, "NEGATIVA": 0, "MIXTA": 0})
    for record in records:
        if not isinstance(record, dict):
            continue
        text = str(record.get("text") or "")
        if not text.strip():
            continue
        origin = str(record.get("origin") or "INPUT")
        speaker = str(record.get("speaker") or "NO_IDENTIFICADO_EN_INPUT")
        attributed_to = record.get("attributed_to")
        explicit_actor_id = str(record.get("actor_id") or "").strip() or None
        explicit_actor_label = str(record.get("actor_label") or "").strip() or None
        cursor = 0
        for sentence in SENTENCE_SPLIT.split(text):
            sentence = sentence.strip()
            if not sentence:
                continue
            sentence_start = text.find(sentence, cursor)
            if sentence_start < 0:
                sentence_start = cursor
            cursor = sentence_start + len(sentence)
            judgments = []
            for kind, (pattern, subtype) in JUDGMENT_RULES.items():
                for match in re.finditer(pattern, sentence, re.I):
                    term = match.group(0)
                    judgments.append({
                        "tipo": kind, "subtipo": subtype, "termino": term,
                        "polaridad": _polarity(term),
                        "traza": {"inicio": sentence_start + match.start(), "fin": sentence_start + match.end()},
                    })
            # Un ID explícito sin etiqueta no debe heredar el sujeto heurístico
            # de una oración: eso podría asociar el ID a otra persona o entidad.
            actor = explicit_actor_label if explicit_actor_id else _subject(sentence)
            actor_id = explicit_actor_id or (f"literal:{actor.casefold()}" if actor else None)
            polarity = _polarity(sentence) if judgments else "NO_CLASIFICADA"
            if actor_id and judgments and polarity in ("POSITIVA", "NEGATIVA", "MIXTA"):
                bucket = actor_counts[actor_id]
                bucket["actor_label"] = actor or bucket["actor_label"]
                bucket[polarity] += 1
            observations.append({
                "fragmento": sentence[:500],
                "traza": {"origen": origin, "inicio": sentence_start, "fin": sentence_start + len(sentence)},
                "enunciador": speaker,
                "atribuido_a": attributed_to,
                "estado_atribucion": "DECLARADA_EN_INPUT" if attributed_to else "NO_DECLARADA_EN_INPUT",
                "actor_id": actor_id,
                "actor_mencionado": actor,
                "metodo_identificacion_actor": "ID_EXPLICITO_EN_INPUT" if explicit_actor_id else ("SUJETO_NOMINAL_HEURISTICO" if actor else "NO_IDENTIFICADO"),
                "juicios": judgments,
                "polaridad_fragmento": polarity,
                "funciones_linguisticas": _functions(sentence, judgments),
                "marco_adversarial": bool(ADVERSARIAL.search(sentence)),
                "exclusion_de_alternativas": bool(EXCLUSION.search(sentence)),
            })

    signals = []
    for actor_id, counts in sorted(actor_counts.items()):
        total = counts["POSITIVA"] + counts["NEGATIVA"] + counts["MIXTA"]
        if total >= 2 and (counts["POSITIVA"] >= 2 or counts["NEGATIVA"] >= 2):
            signals.append({"tipo": "CARGA_VALORATIVA_REITERADA", "actor_id": actor_id,
                            "actor": counts["actor_label"], "conteos": dict(counts),
                            "n_observaciones": total, "estado": "OBSERVACION_PARA_REVISION"})
    positive_actors = {a for a, c in actor_counts.items() if c["POSITIVA"] >= 2}
    negative_actors = {a for a, c in actor_counts.items() if c["NEGATIVA"] >= 2}
    if positive_actors and negative_actors and positive_actors != negative_actors:
        signals.append({"tipo": "ASIMETRIA_VALORATIVA_ENTRE_ACTORES",
                        "actores_valorados_positivamente": sorted(positive_actors),
                        "actores_valorados_negativamente": sorted(negative_actors),
                        "estado": "COMPARACION_REQUERIDA_NO_VEREDICTO"})
    adversarial = [o for o in observations if o["marco_adversarial"]]
    if adversarial:
        signals.append({"tipo": "ENMARCADO_ADVERSARIAL", "n_observaciones": len(adversarial),
                        "origenes": sorted({o["traza"]["origen"] for o in adversarial}),
                        "estado": "OBSERVACION_PARA_REVISION"})
    exclusions = [o for o in observations if o["exclusion_de_alternativas"]]
    if exclusions:
        signals.append({"tipo": "CIERRE_DISCURSIVO_DE_ALTERNATIVAS", "n_observaciones": len(exclusions),
                        "estado": "OBSERVACION_PARA_REVISION"})
    poetic = [o for o in observations if "POETICA" in o["funciones_linguisticas"]["jakobson"]]
    if poetic:
        signals.append({"tipo": "FUNCION_POETICA_OBSERVADA", "n_observaciones": len(poetic),
                        "estado": "OBSERVACION_PARA_REVISION"})
    causal_or_intentional = [j for o in observations for j in o["juicios"]
                             if j["tipo"] in ("CAUSAL", "INTENCIONAL")]
    if causal_or_intentional:
        signals.append({"tipo": "ATRIBUCION_CAUSAL_O_INTENCIONAL",
                        "n_observaciones": len(causal_or_intentional),
                        "estado": "OBSERVACION_PARA_REVISION"})

    routes = {
        "SHERLOCK_RIGOR": ["seleccion_asimetrica", "tesis_previa_vs_hechos",
                           "exclusion_de_alternativas", "atribucion_de_intencion", "certeza_o_duda"],
        "FALACIAS": ["atribucion_causal", "cierre_discursivo"],
        "LOGICA_COPI": ["comparacion_de_premisas", "atribucion_causal"],
        "TROPOS_BERISTAIN": ["marco_adversarial", "funcion_poetica"],
        "PREGUNTA_DIRIGIDA_POST_HOC": ["direccionamiento_del_input"],
    }
    return {
        "version": VERSION, "observaciones": observations, "senales": signals,
        "conteos_por_actor": {a: dict(c) for a, c in sorted(actor_counts.items())},
        "rutas_controles": routes,
        "candados": {"can_decide_H": False, "escribe_H": False, "escribe_patterns": False,
                     "reordena_candidatos": False, "modifica_input": False},
        "limites": [
            "No infiere motivaciones, personalidad ni sesgos como hechos.",
            "No detecta omisiones sin un corpus de contraste declarado.",
            "No declara favoritismo: una asimetria es una senal para comparar evidencia y contexto.",
            "Las funciones del lenguaje son etiquetas heuristicas, no analisis linguistico exhaustivo.",
            "La deteccion lexical es heuristica y no exhaustiva; ausencia de marcadores conocidos no demuestra neutralidad.",
            "No resuelve correferencias ni identidad de actores; los conteos comparativos requieren IDs explicitos o sujetos nominales heurísticos.",
            "Las citas y atribuciones se conservan como declaradas en el input; no se verifica quién pronunció realmente el contenido.",
        ],
    }


def attach_context(blocks: list[dict[str, Any]], report: dict[str, Any]) -> list[dict[str, Any]]:
    """Attach traceable references to sibling controls without changing their decisions."""
    refs = {
        "SHERLOCK_RIGOR": {"CARGA_VALORATIVA_REITERADA", "ASIMETRIA_VALORATIVA_ENTRE_ACTORES", "CIERRE_DISCURSIVO_DE_ALTERNATIVAS", "ATRIBUCION_CAUSAL_O_INTENCIONAL"},
        "FALACIAS": {"ENMARCADO_ADVERSARIAL", "CIERRE_DISCURSIVO_DE_ALTERNATIVAS", "ATRIBUCION_CAUSAL_O_INTENCIONAL"},
        "LOGICA_COPI": {"ASIMETRIA_VALORATIVA_ENTRE_ACTORES", "ATRIBUCION_CAUSAL_O_INTENCIONAL"},
        "TROPOS_BERISTAIN": {"ENMARCADO_ADVERSARIAL", "FUNCION_POETICA_OBSERVADA"},
        "PREGUNTA_DIRIGIDA_POST_HOC": {"CIERRE_DISCURSIVO_DE_ALTERNATIVAS"},
    }
    signal_types = {s["tipo"] for s in report.get("senales", [])}
    for block in blocks:
        name = block.get("guardian")
        targets = refs.get(name, set())
        matched = sorted(signal_types & targets)
        if matched:
            block.setdefault("detalle", {})
            if not isinstance(block["detalle"], dict):
                block["detalle"] = {"detalle_previo": block["detalle"]}
            block["detalle"]["contexto_lateral_enunciativo"] = {
                "senales_referenciadas": matched,
                "solo_contexto": True,
                "no_modifica_bandera_ni_salida": True,
            }
    return blocks
