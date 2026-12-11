<div align="center">

# Análisis Matemático Aplicado a la Actuaría y la Ciencia de Datos

Cómo los conceptos de conjuntos, límites, supremo, espacios métricos y conjuntos abiertos y cerrados resuelven problemas actuariales concretos.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-cálculo_numérico-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-visualización-11557C)
![Reproducible](https://img.shields.io/badge/reproducible-semilla_2026-success)
![License](https://img.shields.io/badge/licencia-MIT-green)

[Documento teórico](docs/documento_teorico.md) · [Código](src/analisis_actuarial.py) · [Datos simulados](data/asegurados_simulados.csv) · [Resultados](outputs/resultados.json)

</div>

---

## Descripción general

El análisis matemático suele parecer abstracto, pero sus conceptos sostienen decisiones que un actuario toma todos los días: cuántos asegurados se necesitan para estimar una frecuencia, cómo calcular una tasa de retorno, qué distancia usar para comparar clientes o cuándo un caso límite cumple una regla. Este repositorio muestra cada uno de esos vínculos con un cálculo o una simulación reproducible.

## Resumen del proyecto

| Elemento | Descripción |
|---|---|
| Pregunta | ¿Cómo se usan la numerabilidad, los límites, el supremo, los espacios métricos y los conjuntos abiertos y cerrados en la práctica actuarial? |
| Enfoque | Cada concepto se ilustra con un cálculo o simulación en Python, con salidas verificables. |
| Datos | 150 asegurados simulados con semilla fija (2026). Ningún dato corresponde a personas reales. |
| Salidas | 6 figuras, tablas de resultados y un archivo JSON con todos los valores numéricos. |
| Tiempo de ejecución | Menos de un minuto en un equipo común. |

## Mapa del análisis

Cada sección del documento teórico corresponde a un bloque del código y genera una salida concreta.

| Sección | Concepto matemático | Aplicación | Salida |
|---|---|---|---|
| 5.1 | Conjuntos numerables y no numerables | Tablas de mortalidad frente a supervivencia continua | `fig1_supervivencia.png` |
| 5.2 | Propiedad arquimediana | Tamaño de cartera necesario para estimar una frecuencia | `fig2_arquimediana_frecuencia.png` |
| 5.3 | Límites superior e inferior | Siniestralidad que oscila entre escenarios | `fig3_limites_superior_inferior.png` |
| 5.4 | Intervalos encajados y bisección | Tasa interna de retorno de un proyecto | `fig4_biseccion_intervalos_encajados.png` |
| 5.5 | Supremo | Aproximaciones de √2 por abajo y por arriba | `tabla_supremo` en `resultados.json` |
| 5.6 | Espacios métricos | Distancias euclidiana y de Hamming entre asegurados | `asegurados_simulados.csv` |
| 5.7 | Vecindades y puntos de acumulación | Detección de asegurados aislados y densos | `fig5_vecindades_atipicos.png` |
| 5.8 | Conjuntos abiertos y cerrados | Reglas de aceptación con < frente a ≤ | `fig6_abiertos_cerrados.png` |

## Resultados gráficos

Las figuras se generan al ejecutar el código y se guardan en `figuras/`.

| Figura | Qué muestra | Por qué importa |
|---|---|---|
| **Figura 1.** Supervivencia continua frente a edades enteras | Una curva de supervivencia tipo Gompertz y los puntos correspondientes a edades enteras. | Las tablas de mortalidad trabajan con enteros, pero el tiempo de vida real es continuo. |
| **Figura 2.** Frecuencia relativa acumulada | La frecuencia observada de siniestros converge a 0.08 conforme crece la cartera. | Muestra cuántos asegurados se necesitan para una estimación precisa. |
| **Figura 3.** Sucesiones que no convergen | Dos sucesiones oscilantes con sus límites superior e inferior marcados. | El límite superior describe el peor escenario que se repite. |
| **Figura 4.** Bisección para la TIR | La función de valor presente neto y los intervalos que se achican en cada iteración. | Ilustra cómo un cambio de signo permite encontrar una tasa de retorno. |
| **Figura 5.** Vecindades | Un asegurado aislado y uno denso, con su bola de radio 0.5. | Sirve para detectar datos atípicos y agrupar clientes similares. |
| **Figura 6.** Conjunto abierto y cerrado | Dos regiones de prima frente a siniestros, separadas por el símbolo < o ≤. | Un cambio de símbolo puede decidir si un caso límite se acepta. |

## Estructura del repositorio

```text
actuarial-real-analysis/
├── README.md                      Este archivo
├── LICENSE                        Licencia MIT
├── requirements.txt               Dependencias de Python
├── .gitignore
├── docs/
│   └── documento_teorico.md       Porqué, para qué y cómo; marco teórico y referencias
├── src/
│   └── analisis_actuarial.py      Código completo: genera datos, figuras y tablas
├── data/
│   ├── README.md                  Descripción de los datos simulados
│   └── asegurados_simulados.csv   150 asegurados simulados
├── figuras/                       Figuras del documento
└── outputs/
    └── resultados.json            Todos los valores numéricos del análisis
```

## Requisitos

- Python 3.10 o superior.
- Dependencias incluidas en `requirements.txt`: NumPy, pandas y Matplotlib.

## Instalación y ejecución

Ejecuta los comandos desde la carpeta raíz del repositorio.

### Paso 1. Preparar el entorno

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Paso 2. Ejecutar el análisis

```bash
python src/analisis_actuarial.py
```

El script crea las carpetas `figuras/`, `outputs/` y `data/` si no existen y genera el archivo de datos, las seis figuras y el JSON con los resultados.

La semilla es fija (2026) y todas las secciones comparten el mismo generador de números aleatorios. Por eso, no se debe cambiar el orden de las llamadas en `main()`: alterarlo cambiaría los datos y los resultados del documento.

## Resultados principales

| Resultado | Valor | Interpretación |
|---|---|---|
| S(30), S(60), S(100) | 0.9954, 0.9292, 0.0672 | Probabilidad de sobrevivir hasta cada edad. Modelo ilustrativo. |
| Tamaño de cartera | n ≥ 2944 | Asegurados necesarios para que el error de la frecuencia sea menor que 0.01. |
| Límites de la sucesión (n ≥ 30) | 0.795 y 0.2051 | Extremos que se repiten en la siniestralidad. |
| TIR por bisección | 15.33 % (8 iteraciones) y 15.24 % (referencia) | Diferencia de 0.09 puntos porcentuales. |
| Violaciones de la desigualdad del triángulo | 0 de 20,000 | La distancia euclidiana cumple las propiedades de un espacio métrico. |
| Asegurados aislados | 10 de 150 | Tienen uno o ningún vecino dentro de un radio 0.5. |

## Alcance y limitaciones

- Los datos son simulados. Sirven para ilustrar propiedades matemáticas, no para estimar riesgos reales.
- Los parámetros de la figura 1 son ilustrativos.
- El radio de 0.5 en las vecindades es una elección didáctica. En un análisis real debe calibrarse con los datos.

## Autoría académica

- **Estudiante:** Diana Berenice Jeronimo Douglas
- **Profesor:** Emmanuel Alfredo Rodríguez Ortiz
- **Asignatura:** Análisis Matemático
- **Institución:** Universidad Michoacana de San Nicolás de Hidalgo (UMSNH), Licenciatura en Actuaría y Ciencia de Datos

## Licencia

Distribuido bajo licencia MIT. Consulta el archivo [LICENSE](LICENSE).
