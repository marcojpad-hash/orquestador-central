# Diagnósticos de input

Los módulos de esta carpeta son guardianes observacionales agnósticos. No deciden el resultado de un proyecto ni modifican sus datos canónicos.

## Contexto enunciativo

- Núcleo: `lateral_contexto_enunciativo.py`.
- Adaptador JSON ejecutable: `run_contexto_enunciativo.py`.
- Contrato: `docs/filtros_operativos/ORIENTACION_ENUNCIATIVA.md`.
- Pruebas: `runtime/test_runner.py`.

Uso desde un proyecto o desde el runner secuencial:

```bash
python runtime/diagnostics/run_contexto_enunciativo.py --input examples/contexto_enunciativo.example.json --output artifacts/contexto_enunciativo.json
```

La salida conserva procedencia, offsets y fragmentos; clasifica marcadores conocidos, funciones lingüísticas y señales de revisión. La detección lexical es heurística y no exhaustiva: ausencia de marcadores conocidos no demuestra neutralidad. La ruta condicional siempre ejecuta el análisis ligero para evitar falsos silencios por vocabulario no previsto. No infiere motivaciones, no etiqueta al enunciador como sesgado y no decide H.

El runner secuencial ejecuta únicamente los pasos declarados en el contrato de cada flujo. Para integrarlo en un flujo, agrega explícitamente un paso que invoque `ruta_contexto_enunciativo.py` (entrada de texto y opción `--out`) o `run_contexto_enunciativo.py` (entrada JSON con `records` y opción `--output`). La existencia del adaptador no implica cableado automático en todos los proyectos.

Para conteos comparativos robustos, proporciona `actor_id` y `actor_label` en cada registro. Sin esos campos, solo se cuentan sujetos nominales simples extraídos heurísticamente; no se resuelven alias, pronombres ni correferencias. Las atribuciones se registran como declaradas en el input, no como identidades verificadas.


## Ejecución verificable con el runner secuencial

Contrato de ejemplo listo para ejecutar:

```bash
python runtime/sequential_runner.py --input examples/sequential-contexto-enunciativo.example.json
```

El paso invoca el adaptador JSON y verifica estructura, tipos y candados del reporte con `runtime/verify_contexto_enunciativo.py`. El runner genérico no activa guardianes por descubrimiento automático: cada flujo debe declarar el paso en su contrato.
