# Datos

## Asegurados simulados

Archivo: `asegurados_simulados.csv` (150 registros)

| Columna | Descripción |
|---|---|
| `id` | Identificador del asegurado (A001 a A150) |
| `edad` | Edad en años, entera, entre 18 y 75 |
| `suma_asegurada_miles` | Suma asegurada en miles de pesos, log-normal (mediana ≈ 500) |
| `siniestros` | Número de siniestros en el último año, Poisson con media 0.05 + 0.002·(edad − 18) |

## Cómo se genera

Los datos los crea `src/analisis_actuarial.py` con la semilla 2026. Si lo ejecutas de nuevo, el archivo resultante es idéntico.

> **Datos simulados.** No corresponden a personas reales. Se construyeron únicamente para ilustrar los conceptos del análisis matemático.
