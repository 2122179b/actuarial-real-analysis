<div align="center">

# 📐 Análisis Matemático Aplicado a la Actuaría y la Ciencia de Datos

**Cómo los conceptos de conjuntos, límites, supremo, espacios métricos y topología resuelven problemas actuariales reales.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-cálculo_numérico-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-visualización-11557C)
![Reproducible](https://img.shields.io/badge/reproducible-semilla_2026-success)
![License](https://img.shields.io/badge/licencia-MIT-green)

[Documento teórico](docs/documento_teorico.md) · [Código](src/analisis_actuarial.py) · [Datos simulados](data/asegurados_simulados.csv) · [Resultados](outputs/resultados.json)

</div>

---

## 🎯 Resumen

| Elemento | Descripción |
|---|---|
| **Pregunta** | ¿Cómo se usan la numerabilidad, los límites, el supremo, los espacios métricos y los conjuntos abiertos y cerrados en la práctica actuarial? |
| **Enfoque** | Cada concepto se ilustra con un cálculo o simulación reproducible en Python. |
| **Datos** | 150 asegurados simulados con semilla fija (2026). Ningún dato corresponde a personas reales. |
| **Salidas** | 6 figuras, 6 tablas de resultados y un archivo JSON con todos los valores numéricos. |
| **Tiempo de ejecución** | Menos de un minuto en un equipo común. |

## 🗺️ Mapa del análisis

| Sección | Concepto matemático | Aplicación | Salida |
|---|---|---|---|
| 5.1 | Conjuntos numerables y no numerables | Tablas de mortalidad y supervivencia continua | `fig1_supervivencia.png` |
| 5.2 | Propiedad arquimediana | ¿Cuántos asegurados necesito para estimar una frecuencia? | `fig2_arquimediana_frecuencia.png` |
| 5.3 | Límites superior e inferior | Siniestralidad que oscila entre escenarios | `fig3_limites_superior_inferior.png` |
| 5.4 | Intervalos encajados y bisección | Tasa interna de retorno de un proyecto | `fig4_biseccion_intervalos_encajados.png` |
| 5.5 | Supremo | Aproximaciones de √2 por abajo y por arriba | `tabla_supremo` en `resultados.json` |
| 5.6 | Espacios métricos | Distancia euclidiana y de Hamming entre asegurados | `asegurados_simulados.csv` |
| 5.7 | Vecindades y puntos de acumulación | Detección de asegurados aislados y densos | `fig5_vecindades_atipicos.png` |
| 5.8 | Conjuntos abiertos y cerrados | Reglas de aceptación con < frente a ≤ | `fig6_abiertos_cerrados.png` |

## 🖼️ Galería de resultados

<table>
<tr>
<td align="center"><img src="figuras/fig1_supervivencia.png" width="380"><br><sub><b>Fig. 1.</b> Supervivencia continua frente a edades enteras</sub></td>
<td align="center"><img src="figuras/fig2_arquimediana_frecuencia.png" width="380"><br><sub><b>Fig. 2.</b> Frecuencia relativa y banda de error</sub></td>
</tr>
<tr>
<td align="center"><img src="figuras/fig3_limites_superior_inferior.png" width="380"><br><sub><b>Fig. 3.</b> Sucesiones que no convergen</sub></td>
<td align="center"><img src="figuras/fig4_biseccion_intervalos_encajados.png" width="380"><br><sub><b>Fig. 4.</b> Bisección para la TIR</sub></td>
</tr>
<tr>
<td align="center"><img src="figuras/fig5_vecindades_atipicos.png" width="380"><br><sub><b>Fig. 5.</b> Vecindades: punto aislado y punto denso</sub></td>
<td align="center"><img src="figuras/fig6_abiertos_cerrados.png" width="380"><br><sub><b>Fig. 6.</b> Conjunto abierto y conjunto cerrado</sub></td>
</tr>
</table>

## 🗂️ Estructura del repositorio

```text
actuarial-real-analysis/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── docs/
│   └── documento_teorico.md      # Porqué, para qué y cómo; marco teórico y referencias
├── src/
│   └── analisis_actuarial.py     # Código completo: genera datos, figuras y tablas
├── data/
│   ├── README.md                 # Descripción de los datos simulados
│   └── asegurados_simulados.csv  # 150 asegurados (se genera al ejecutar el código)
├── figuras/                      # Figuras del documento
└── outputs/
    └── resultados.json           # Todos los valores numéricos del análisis
```

## ⚙️ Requisitos

- **Python** 3.10 o superior.
- Dependencias en `requirements.txt`: NumPy, pandas y Matplotlib.

## 🚀 Ejecución paso a paso

Ejecuta los comandos desde la **carpeta raíz** del repositorio.

**1. Crear el entorno virtual**

Windows (PowerShell):
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**2. Ejecutar el análisis**

```bash
python src/analisis_actuarial.py
```

El script crea las carpetas `figuras/`, `outputs/` y `data/` si no existen, y genera:

- `data/asegurados_simulados.csv`
- `figuras/fig1_…` a `fig6_…`
- `outputs/resultados.json`

> 🔁 **Reproducibilidad:** la semilla es fija (2026) y el orden de las secciones no debe cambiarse, porque todas comparten el mismo generador aleatorio. Así se obtienen exactamente los valores del documento.

## 📊 Resultados principales

| Resultado | Valor | Interpretación |
|---|---|---|
| S(30), S(60), S(100) | 0.9954, 0.9292, 0.0672 | Probabilidad de sobrevivir hasta cada edad (modelo ilustrativo) |
| Tamaño de cartera | n ≥ 2944 | Asegurados para que el error de la frecuencia sea menor que 0.01 |
| Límites de la sucesión (n ≥ 30) | 0.795 y 0.2051 | Extremos que se repiten en la siniestralidad |
| TIR por bisección | 15.33 % (8 iteraciones) y 15.24 % (referencia) | Diferencia de 0.09 puntos porcentuales |
| Violaciones de la desigualdad del triángulo | 0 de 20,000 | La distancia euclidiana cumple las propiedades métricas |
| Asegurados aislados | 10 de 150 | Tienen uno o ningún vecino dentro de radio 0.5 |

## ⚠️ Alcance y limitaciones

- Los datos son **simulados** y sirven para ilustrar propiedades matemáticas, no para estimar riesgos reales.
- Los parámetros de la figura 1 son ilustrativos.
- El radio ε = 0.5 de las vecindades es una elección didáctica; en un análisis real debe calibrarse.

## 👩‍🎓 Autoría académica

- **Estudiante:** Diana Berenice Jeronimo Douglas
- **Profesor:** Emmanuel Alfredo Rodríguez Ortiz
- **Asignatura:** Análisis Matemático
- **Institución:** Universidad Michoacana de San Nicolás de Hidalgo (UMSNH), Licenciatura en Actuaría y Ciencia de Datos

## 📄 Licencia

Distribuido bajo licencia MIT. Consulta el archivo [LICENSE](LICENSE).
