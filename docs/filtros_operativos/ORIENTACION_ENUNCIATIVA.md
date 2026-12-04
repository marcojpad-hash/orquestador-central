# Lateral de contexto enunciativo — contrato transversal

**Versión:** 1.0  
**Tipo:** guardián operativo observacional, transversal y agnóstico.  
**Estado:** implementación inicial; la equivalencia funcional con U6 se prueba por casos compartidos.  
**Identificador de código:** `LATERAL_CONTEXTO_ENUNCIATIVO_V1_0`.

## 1. Propósito

Registrar cómo se presenta y valora la información: juicios expresados, atribuciones, orientación positiva/negativa, repetición, encuadre adversarial, cierre discursivo de alternativas y funciones lingüísticas. El resultado describe el input y su procedencia; no diagnostica al enunciador.

La observación discursiva es distinta de la admisión factual. Sombrero Blanco sigue admitiendo hechos objetivamente medibles y separando el ruido factual. Este lateral conserva los juicios como hechos del discurso: «el enunciador calificó X como brillante» puede observarse aunque «X es brillante» no esté demostrado.

## 2. Entradas y procedencia

Cada registro puede contener:
- `text`: fragmento íntegro.
- `origin`: ruta/campo/fuente dentro del input.
- `speaker`: enunciador/transmisor explícitamente identificado; si falta, `NO_IDENTIFICADO_EN_INPUT`.
- `attributed_to`: persona o voz a la que el texto atribuye la expresión, si el input lo declara.
- `actor_id` y `actor_label`: identificador estable y etiqueta del actor valorado, cuando el input los proporciona explícitamente. No se infieren ni se resuelven alias automáticamente.

No se infiere la identidad real de un hablante por el estilo. Se conserva la diferencia entre quien transmite y quien aparece citado.

## 3. Dimensiones observadas

### Juicios
Estético, valorativo, moral, predictivo, especulativo, normativo, causal, intencional, epistémico y comparativo. Se registra fragmento, término, tipo, polaridad y procedencia.

### Funciones del lenguaje
Funciones de Bühler (representativa, expresiva y apelativa), etiquetas heurísticas de Jakobson (referencial, emotiva, conativa, fática, metalingüística y poética) y metafunciones de Halliday (ideacional, interpersonal y textual). Saussure aporta la teoría del signo y la distinción lengua/habla, no esta taxonomía funcional.

### Comportamiento discursivo
Reiteración de cargas valorativas, asimetría entre actores, encuadre adversarial y cierre de alternativas. La omisión selectiva requiere un corpus de contraste; no se infiere de un texto aislado.

## 4. Salidas

- Observaciones atómicas trazadas al fragmento y a su origen.
- Conteos por actor solo con `actor_id` explícito o extracción heurística conservadora de un sujeto nominal simple; la salida identifica el método usado.
- Trazas con origen y offsets de fragmentos y términos detectados.
- Atribuciones diferenciadas entre lo declarado en el input y lo que el sistema puede verificar (no verifica la identidad real del hablante).
- Señales de patrón para revisión, nunca veredictos.
- Referencias contextuales para Sherlock/Holmes, Hécate, Schopenhauer, Falacias, Copi, Beristáin y Plugin Pregunta.
- Candados explícitos: no decide H, no escribe H, no escribe patrones, no reordena candidatos y no modifica el input.

## 5. Cableado orgánico

El lateral corre en paralelo con Sombrero Blanco. No sustituye, modifica ni condiciona su admisión factual. Sus señales se adjuntan como contexto trazable a los controles operativos pertinentes. Cada control conserva su especificación, autoridad y salida. Una referencia contextual no equivale a ejecutar el método referido ni a declarar que encontró una falacia, sesgo o intención.

La adaptación U6 se integra en el paquete de guardianes posterior al predictor. La copia agnóstica se ejecuta en el plano central y puede ser consumida por cualquier proyecto mediante un adaptador. Las dos implementaciones conservan el mismo contrato y se prueban con casos compartidos; ninguna sustituye a la otra.

### 5.1 Ruta de observación y activación heurística

En el plano central la ruta `runtime/diagnostics/ruta_contexto_enunciativo.py` se invoca como paso explícito del runner secuencial. El lateral ejecuta siempre el análisis observacional ligero: la detección lexical no puede demostrar que un input sea neutral ni descartar formulaciones no previstas. `debe_observar()` solo informa si encontró marcadores conocidos — juicios de `JUDGMENT_RULES`, función apelativa (`CONATIVE`), cierre discursivo (`EXCLUSION`), encuadre adversarial (`ADVERSARIAL`) y marcadores de opinión —; no decide si vale la pena observar.

Estados:
- `ACTIVA`: se detectaron marcadores conocidos; se ejecuta `analyze()` y se escribe el reporte completo.
- `SIN_MARCADORES_CONOCIDOS`: no se detectaron marcadores conocidos; aun así se ejecuta `analyze()` y se escribe el reporte completo. **No significa neutralidad, ausencia de valoración ni ausencia de contenido enunciativo.**

La salida incluye `cobertura_detector`, que declara que la detección es heurística y no exhaustiva. Los resultados siguen siendo observaciones para revisión, no veredictos.

Fragmento del paso para el contrato secuencial:

```json
{
  "name": "contexto-enunciativo-condicional",
  "action": "python runtime/diagnostics/ruta_contexto_enunciativo.py --input artifacts/input.txt --out artifacts/contexto-enunciativo.json",
  "expected": "Reporte de contexto enunciativo (ACTIVA o SIN_MARCADORES_CONOCIDOS)",
  "verify": "python runtime/verify_file.py --path artifacts/contexto-enunciativo.json --min-bytes 1",
  "retry_safe": true,
  "preconditions": [{"kind": "exists", "path": "artifacts/input.txt"}],
  "postconditions": [
    {"kind": "exists", "path": "artifacts/contexto-enunciativo.json"},
    {"kind": "min_bytes", "path": "artifacts/contexto-enunciativo.json", "value": 1}
  ]
}
```

El runner secuencial ejecuta únicamente los pasos declarados en el contrato de cada flujo: incluir este paso hace que el lateral participe en ese flujo; su mera presencia en el repositorio no lo conecta automáticamente a todos los proyectos. Los filtros rígidos y verificables siguen corriendo según el contrato. El lateral es observacional: no decide ni veta nada.

## 6. Límites epistemológicos

- Una valoración expresada es un dato del discurso, no una propiedad demostrada del objeto.
- Una repetición o asimetría es una señal, no prueba de favoritismo.
- Ausencia de marcadores lexicales conocidos no demuestra neutralidad; el análisis se ejecuta igualmente.
- Los conteos entre actores requieren identidad explícita estable o una extracción nominal simple; no se resuelven pronombres, alias ni correferencias.
- No se atribuyen motivaciones, prejuicios, personalidad ni intenciones como hechos.
- No se confunde predicción o especulación del input con predicción del motor.
- No se generan valores especulativos propios.
- Las señales solo justifican ampliar lectura, contrastar fuentes o activar controles pertinentes.

## 7. Pruebas de aceptación

1. Dos elogios explícitos al mismo actor deben conservar ambos fragmentos y producir `CARGA_VALORATIVA_REITERADA`.
2. Dos elogios a un actor y dos descalificaciones a otro deben producir `ASIMETRIA_VALORATIVA_ENTRE_ACTORES`, sin emitir `FAVORITISMO` ni veredicto.
3. Un texto factual neutro no debe generar señales valorativas.
4. Los controles hermanos reciben referencias contextuales sin que cambien sus banderas.
5. La salida conserva `can_decide_H=false` y no modifica la entrada.
