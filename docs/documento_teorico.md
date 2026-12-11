# Análisis Matemático en la Actuaría y la Ciencia de Datos

## Aplicaciones de numerabilidad, límites, intervalos encajados, supremo, espacios métricos y conjuntos abiertos y cerrados

**Asignatura:** Análisis Matemático
**Alumna:** Diana Berenice Jeronimo Douglas
**Profesor:** Emmanuel Alfredo Rodríguez Ortiz
**Institución:** Universidad Michoacana de San Nicolás de Hidalgo, Licenciatura en Actuaría y Ciencia de Datos
**Lugar y fecha:** Morelia, Michoacán, 14 de octubre de 2026

---

## Resumen

Este trabajo analiza y describe cómo los conceptos del análisis matemático (conjuntos numerables y no numerables, supremo, límites superior e inferior, intervalos encajados, espacios métricos, vecindades y conjuntos abiertos y cerrados) tienen aplicaciones concretas en la actuaría y la ciencia de datos. Cada concepto se ilustra con un cálculo o una simulación reproducible en Python, cuyo código se incluye en el repositorio. Los datos son ilustrativos y simulados con semilla fija (2026), por lo que los resultados pueden verificarse de forma independiente.

---

## 1. Introducción

El análisis matemático se percibe a menudo como una materia abstracta, sin conexión directa con el mundo real. Estudia la topología de la recta y del plano, y sus generalizaciones a espacios métricos, a partir de conceptos como conjuntos numerables, supremos o conjuntos cerrados. Sin embargo, esas mismas ideas sostienen modelos fundamentales de la actuaría.

El objetivo es **analizar y describir cómo se pueden resolver problemas actuariales mediante el análisis matemático**, profundizando en la numerabilidad de los conjuntos hasta llegar a los conjuntos abiertos y cerrados.

---

## 2. Marco teórico

### 2.1 Conjuntos numerables y no numerables

Un conjunto es **numerable** si sus elementos pueden ponerse en correspondencia uno a uno con los números naturales, es decir, si es posible hacer una lista de todos ellos (Bartle y Sherbert, 2011). Los naturales, los enteros y los racionales son numerables. En cambio, el conjunto de los números reales **no es numerable**: no existe ninguna lista que los contenga a todos.

### 2.2 Orden de los reales, supremo, propiedad arquimediana y límites

Los números reales tienen un orden total y completo. El **axioma del supremo** establece que todo subconjunto de ℝ no vacío y acotado superiormente tiene supremo, es decir, una cota superior mínima (Apostol, 1974). Por ejemplo, el conjunto de los números cuyo cuadrado es menor que 2 tiene supremo √2, aunque √2 no es racional. Esto muestra que los racionales tienen huecos que los reales sí llenan.

La **propiedad arquimediana** afirma que, para cualquier número positivo ε, existe un natural n tal que 1/n < ε.

Para una sucesión acotada (aₙ), el límite superior y el límite inferior se definen como

$$\limsup_{n\to\infty} a_n = \lim_{n\to\infty} \sup\{a_k : k \ge n\}, \qquad \liminf_{n\to\infty} a_n = \lim_{n\to\infty} \inf\{a_k : k \ge n\}.$$

Estos valores siempre existen para sucesiones acotadas, aunque la sucesión no converja.

El **teorema de los intervalos encajados** afirma que si I₁ ⊇ I₂ ⊇ … es una sucesión de intervalos cerrados y acotados, su intersección es no vacía. Si además las longitudes tienden a cero, la intersección contiene exactamente un punto (Bartle y Sherbert, 2011).

### 2.3 Espacios métricos, vecindades, abiertos y cerrados

Un **espacio métrico** es un par (X, d), donde d es una función que asigna a cada par de elementos un número real que cumple, para todos x, y, z:

1. d(x, y) ≥ 0, y d(x, y) = 0 si y solo si x = y.
2. d(x, y) = d(y, x) (simetría).
3. d(x, z) ≤ d(x, y) + d(y, z) (desigualdad del triángulo).

La **bola abierta** B(x, ε) = { y : d(x, y) < ε } es la vecindad de radio ε alrededor de x. A partir de ella:

- **Punto interior:** x es interior a A si existe una bola B(x, ε) contenida en A.
- **Punto de acumulación:** x es de acumulación de A si toda bola B(x, ε) contiene algún punto de A distinto de x.
- **Cerradura y frontera:** la cerradura de A es A junto con sus puntos de acumulación; la frontera ∂A es la cerradura menos el interior.
- **Conjunto abierto:** todos sus puntos son interiores. **Conjunto cerrado:** contiene a todos sus puntos de acumulación, lo que equivale a que su complemento sea abierto.

---

## 3. Justificación y objetivos

### 3.1 ¿Por qué es importante?

Los conceptos anteriores suelen estudiarse sin una aplicación visible. Sin embargo, la actuaría trabaja con tiempos de vida continuos, carteras finitas, sucesiones de siniestralidad, tasas de retorno, distancias entre asegurados y reglas de decisión con umbrales. Cada una de esas situaciones depende de una propiedad del análisis matemático.

### 3.2 ¿Para qué sirve?

Comprender estas propiedades permite:

- Saber **cuándo un resultado es confiable** (cuántos asegurados se necesitan para estimar una frecuencia).
- Elegir **métodos numéricos adecuados** (bisección para calcular una tasa interna de retorno).
- Diseñar **medidas de similitud** válidas para agrupar asegurados.
- Definir **reglas de aceptación** sin ambigüedad (cuándo un caso límite cumple un requisito).

### 3.3 Objetivos

- **General:** describir cómo los conceptos del análisis matemático se aplican en actuaría y ciencia de datos.
- **Específicos:**
  1. Distinguir conjuntos numerables y no numerables en modelos de mortalidad.
  2. Relacionar la propiedad arquimediana con el tamaño de muestra necesario.
  3. Interpretar límites superior e inferior en sucesiones de siniestralidad.
  4. Aplicar el método de bisección a una tasa interna de retorno.
  5. Verificar que una distancia cumple las propiedades de un espacio métrico.
  6. Clasificar conjuntos como abiertos o cerrados en una regla de equilibrio.

---

## 4. Metodología

La metodología es **reproducible** y se organiza en ocho secciones, cada una asociada a un bloque del código en `src/analisis_actuarial.py`:

1. **Datos.** Los datos de los asegurados son simulados con semilla fija (2026) y se guardan en `data/asegurados_simulados.csv`. Las edades se generan uniformes entre 18 y 75 años; la suma asegurada, log-normal; y los siniestros, Poisson con media creciente con la edad.
2. **Cálculos exactos.** Las aproximaciones de √2 y la bisección usan aritmética exacta (`Fraction`) o iteraciones con criterio explícito.
3. **Simulación.** La frecuencia relativa de siniestros se calcula acumulando ensayos Bernoulli con p = 0.08.
4. **Estandarización.** Antes de calcular distancias, la edad y el logaritmo de la suma asegurada se estandarizan, para que ninguna variable domine solo por su escala.
5. **Verificación.** Se comprueban simetría y la desigualdad del triángulo sobre 20,000 ternas aleatorias.
6. **Salida.** Cada resultado se guarda en `outputs/resultados.json` y cada figura en `figuras/`.

---

## 5. Desarrollo: aplicaciones en actuaría y ciencia de datos

### 5.1 Numerabilidad: edades enteras frente a supervivencia continua

En las tablas de mortalidad, las edades se registran como enteros (0, 1, 2, …) hasta una edad máxima. Ese conjunto es **finito**, y gran parte del trabajo de las tablas se hace sobre conjuntos numerables. Sin embargo, la edad real de una persona no es un entero: alguien puede fallecer a los 63.4 años. Cuando el tiempo de vida se modela como variable continua, el dominio es un intervalo de reales, que **no es numerable**.

La figura 1 ilustra la diferencia con una función de supervivencia de tipo Gompertz

$$S(x) = \exp\!\left(-\frac{B}{c}\left(e^{cx}-1\right)\right), \qquad B = 0.00003,\; c = 0.09.$$

Con estos parámetros ilustrativos, S(30) = 0.9954, S(60) = 0.9292 y S(100) = 0.0672. **Son valores ilustrativos, no una población real.** El tratamiento formal de estas funciones corresponde a Cálculo Actuarial (Dickson et al., 2009).

![Figura 1. Supervivencia continua frente a edades enteras](../figuras/fig1_supervivencia.png)

**Reflexión computacional.** Una computadora tampoco trabaja con números reales: maneja un número finito de valores. En Python, `0.1 + 0.2` da `0.30000000000000004`. Al calcular reservas con millones de registros, los errores de redondeo pueden acumularse, por eso es importante saber qué está representado de forma exacta (Goldberg, 1991).

### 5.2 Propiedad arquimediana y ley de los grandes números

La propiedad arquimediana implica que podemos acercarnos al valor verdadero tanto como queramos, siempre que tengamos suficientes datos. En seguros, esto responde a una pregunta práctica: **¿cuántos asegurados necesito para que mi estimación de la frecuencia de siniestros tenga un error pequeño?**

Se simuló una cartera donde la probabilidad verdadera de siniestro es p = 0.08:

**Tabla 1.** Frecuencia observada de siniestros según el tamaño de la cartera

| Tamaño n | Frecuencia observada | Error absoluto | Banda ±2 errores estándar |
|---:|---:|---:|---:|
| 10 | 0.0000 | 0.0800 | 0.1716 |
| 100 | 0.0500 | 0.0300 | 0.0543 |
| 1,000 | 0.0670 | 0.0130 | 0.0172 |
| 10,000 | 0.0729 | 0.0071 | 0.0054 |
| 100,000 | 0.0806 | 0.0006 | 0.0017 |

*Nota.* Simulación con p = 0.08 y semilla fija (2026). La banda es 2√(p(1−p)/n).

![Figura 2. Frecuencia relativa acumulada frente al tamaño de la cartera](../figuras/fig2_arquimediana_frecuencia.png)

Con la fórmula del error estándar, el número de asegurados necesario para que la banda de dos errores estándar sea menor que 0.01 satisface

$$n \ge \frac{4p(1-p)}{0.01^2} = 2944.$$

Con unos tres mil asegurados, la estimación de la frecuencia ya es bastante precisa. La propiedad arquimediana garantiza que siempre existe un n suficientemente grande para cualquier precisión que se pida, y la teoría de la estimación indica cuánto vale ese n en cada caso.

### 5.3 Límites superior e inferior

Muchas veces una cartera no se estabiliza en un valor, sino que oscila entre escenarios: años de siniestralidad alta y años de siniestralidad baja. Cuando la sucesión no converge, el límite no existe, pero sí existen los límites superior e inferior, que describen los extremos a los que la sucesión se acerca una y otra vez.

Consideremos la sucesión aₙ = (−1)ⁿ(1 + 1/n), cuyos términos pares se acercan a 1 y los impares a −1. Entonces lím sup aₙ = 1 y lím inf aₙ = −1, aunque la sucesión no converge. La figura 3(b) es más cercana a un caso real: sₙ = 0.5 + (−1)ⁿ(0.3 − 0.2/n) representa la razón de siniestralidad de un portafolio que alterna entre dos escenarios, cuya oscilación se reduce con el tiempo. Sus extremos son 0.8 y 0.2. Al considerar solo n ≥ 30, el máximo es 0.795 y el mínimo 0.2051, valores que se acercan a 0.8 y 0.2 conforme crece el horizonte.

![Figura 3. Dos sucesiones que no convergen, con sus límites superior e inferior](../figuras/fig3_limites_superior_inferior.png)

Desde la administración de riesgos, el **límite superior** suele ser la cifra más importante, porque describe el peor escenario que se repite de forma persistente. Por eso las pruebas de estrés se enfocan en los extremos y no solo en el promedio: un promedio puede verse bien mientras los extremos son desastrosos.

### 5.4 Intervalos encajados y bisección: tasa de retorno de un proyecto

La **tasa interna de retorno (TIR)** es la tasa r que hace que el valor presente neto sea igual a cero. Supongamos un proyecto que requiere invertir 10,000 hoy y que devuelve 3,000 al año durante cinco años:

$$f(r) = -10{,}000 + \sum_{t=1}^{5}\frac{3{,}000}{(1+r)^t}$$

Al evaluar en los extremos del intervalo [0, 0.5] se obtiene f(0) = 5,000 > 0 y f(0.5) ≈ −4,789 < 0. Como f es continua, debe anularse en algún punto de ese intervalo. Este argumento de cambio de signo hace posible el **método de bisección**: partir el intervalo a la mitad y quedarse con la mitad donde la función cambia de signo.

Al repetir el proceso se obtiene una sucesión de intervalos encajados [aₖ, bₖ] cuya longitud es (0.5/2)ᵏ. Por el teorema de los intervalos encajados existe un único punto común a todos, que es la TIR.

**Tabla 2.** Primeras ocho iteraciones de la bisección para la TIR del proyecto

| k | aₖ | bₖ | cₖ = (aₖ + bₖ)/2 | f(cₖ) | Longitud bₖ − aₖ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.000000 | 0.500000 | 0.250000 | −1932.16 | 0.500000 |
| 2 | 0.000000 | 0.250000 | 0.125000 | 681.71 | 0.250000 |
| 3 | 0.125000 | 0.250000 | 0.187500 | −775.66 | 0.125000 |
| 4 | 0.125000 | 0.187500 | 0.156250 | −90.57 | 0.062500 |
| 5 | 0.125000 | 0.156250 | 0.140625 | 283.79 | 0.031250 |
| 6 | 0.140625 | 0.156250 | 0.148438 | 93.78 | 0.015625 |
| 7 | 0.148438 | 0.156250 | 0.152344 | 0.91 | 0.007812 |
| 8 | 0.152344 | 0.156250 | 0.154297 | −45.00 | 0.003906 |

*Nota.* Los valores de f(cₖ) corresponden a pesos. La TIR se expresa como tasa anual.

![Figura 4. Función de valor presente neto e intervalos encajados](../figuras/fig4_biseccion_intervalos_encajados.png)

Después de ocho iteraciones, la aproximación es de **15.33 %**, mientras que el valor de referencia, obtenido con 80 iteraciones, es de **15.24 %**. La diferencia es de unas nueve centésimas de punto porcentual. Con unas cuantas iteraciones más se alcanza la precisión que se necesite, lo que hace que el método sea práctico incluso en una hoja de cálculo. El teorema del valor intermedio formaliza esta misma idea para funciones continuas.

### 5.5 El supremo cuando el máximo no existe

El axioma del supremo garantiza que ciertos conjuntos tengan una cota superior mínima, aunque no tengan un elemento máximo. La tabla 3 muestra aproximaciones decimales de √2 por abajo (aₖ) y por arriba (bₖ). Todas sus cuadrados quedan a un lado y otro de 2:

**Tabla 3.** Aproximaciones decimales de √2 por abajo y por arriba

| k | aₖ (por abajo) | bₖ (por arriba) | aₖ² | bₖ² |
|---:|---:|---:|---:|---:|
| 0 | 1.0 | 2.0 | 1.000000 | 4.000000 |
| 1 | 1.4 | 1.5 | 1.960000 | 2.250000 |
| 2 | 1.41 | 1.42 | 1.988100 | 2.016400 |
| 3 | 1.414 | 1.415 | 1.999396 | 2.002225 |
| 4 | 1.4142 | 1.4143 | 1.999962 | 2.000244 |
| 5 | 1.41421 | 1.41422 | 1.999990 | 2.000018 |

*Nota.* En todas las filas aₖ² < 2 < bₖ², de modo que √2 queda atrapado entre ambas sucesiones. Ninguna aproximación es el supremo, pero el supremo es el límite de todas ellas.

### 5.6 Espacios métricos: distancias entre asegurados

En ciencia de datos, muchas técnicas dependen de medir qué tan parecidos son dos individuos. Eso hace precisamente una métrica. Se tomaron la edad y la suma asegurada de 150 asegurados simulados (Anexo B), se estandarizaron, y se calculó la distancia euclidiana entre cada par. Esa función cumple las tres propiedades de un espacio métrico. Además, la desigualdad del triángulo se verificó en 20,000 ternas: **0 violaciones**, y la matriz de distancias es simétrica.

Para variables categóricas, como si una persona fuma, si vive en zona urbana o rural, el tipo de plan o si practica algún deporte, la distancia euclidiana no tiene sentido. Una opción es la **distancia de Hamming**, que cuenta las posiciones en que dos perfiles difieren.

**Tabla 4.** Perfiles categóricos de tres asegurados (datos ilustrativos)

| Perfil | Fuma | Zona | Plan | Practica deporte |
|---|---|---|---|---|
| P1 | Sí | Urbana | Básico | No |
| P2 | No | Urbana | Básico | No |
| P3 | No | Rural | Amplio | Sí |

**Tabla 5.** Distancias de Hamming entre los perfiles de la tabla 4

| | P1 | P2 | P3 |
|---|---:|---:|---:|
| P1 | 0 | 1 | 4 |
| P2 | 1 | 0 | 3 |
| P3 | 4 | 3 | 0 |

La tabla muestra que d(P1, P3) = 4 = d(P1, P2) + d(P2, P3) = 1 + 3. La desigualdad del triángulo se cumple con igualdad: P2 queda, en cierto sentido, en el camino entre P1 y P3. Esta propiedad permite razonar con similitudes: si A se parece mucho a B y B se parece mucho a C, A no puede ser muy distinto de C.

### 5.7 Vecindades y puntos de acumulación

Una vecindad de un punto es la bola que lo rodea. En un conjunto finito, como una cartera de asegurados, ningún punto es de acumulación, porque siempre existe un radio lo bastante pequeño que deja dentro de la bola solo al propio punto. Aun así, la idea de vecindad es muy útil para contar cuántos individuos están cerca de cada uno y detectar zonas densas y puntos aislados.

Con un radio ε = 0.5, la tabla 6 muestra cinco casos: dos asegurados no tienen vecinos, uno tiene nueve y dos tienen diecisiete. En total, **10 de los 150 asegurados** tienen uno o ningún vecino dentro de su bola.

**Tabla 6.** Número de vecinos dentro de la bola de radio 0.5 para cinco asegurados

| Asegurado | Edad | Suma asegurada (miles) | Vecinos en B(x, 0.5) |
|---|---:|---:|---:|
| A043 | 67 | 157.2 | 0 |
| A076 | 52 | 1162.8 | 0 |
| A108 | 19 | 450.2 | 9 |
| A111 | 65 | 422.5 | 17 |
| A031 | 59 | 450.5 | 17 |

![Figura 5. Vecindades alrededor de un punto aislado y de un punto denso](../figuras/fig5_vecindades_atipicos.png)

Esta idea es la base del algoritmo **DBSCAN** (Ester et al., 1996), que agrupa puntos según su densidad de vecinos y marca como ruido a los que quedan aislados. El resultado depende mucho de la elección de ε: si es muy pequeño, casi todos los puntos parecen atípicos; si es muy grande, todo se mezcla en un solo grupo.

### 5.8 Conjuntos abiertos y cerrados

Un conjunto es **abierto** cuando todos sus puntos tienen una bola completamente contenida en el conjunto, y **cerrado** cuando contiene a todos sus puntos de acumulación. Consideremos dos conjuntos en el plano formado por la prima p y los siniestros esperados s, ambos en miles de pesos:

$$A = \{(p,s) : s < p\}, \qquad C = \{(p,s) : s \le p\}.$$

El conjunto A contiene las combinaciones en las que la prima cubre **estrictamente** los siniestros esperados; es abierto, porque cada punto de A tiene una pequeña bola alrededor que también está en A. El conjunto C agrega la recta de equilibrio, es decir, los casos en que la prima iguala a los siniestros esperados; es cerrado, porque incluye su frontera.

![Figura 6. Conjunto abierto y conjunto cerrado de combinaciones prima-siniestros](../figuras/fig6_abiertos_cerrados.png)

En A, el punto (5, 5) no pertenece al conjunto: una prima de 5 mil con siniestros esperados de 5 mil no deja ningún margen positivo. En C sí pertenece, porque es un equilibrio que la aseguradora podría aceptar. Si una regla exige margen estrictamente positivo, trabajamos con un conjunto abierto; si exige al menos equilibrio, con uno cerrado. **Cambiar un símbolo, de < a ≤, cambia qué casos se aceptan.** Esto se conecta con la forma en que se redactan los límites de tolerancia y los requisitos en matemáticas financieras.

---

## 6. Resultados verificables

Todos los resultados se reproducen con `python src/analisis_actuarial.py` y se guardan en `outputs/resultados.json`.

| Resultado | Valor | Sección |
|---|---|---|
| S(30), S(60), S(100) | 0.9954, 0.9292, 0.0672 | 5.1 |
| Tamaño de cartera para error < 0.01 | n ≥ 2944 | 5.2 |
| Límites de la sucesión sₙ (n ≥ 30) | máx. 0.795, mín. 0.2051 | 5.3 |
| TIR tras 8 iteraciones / referencia | 15.33 % / 15.24 % | 5.4 |
| Violaciones de la desigualdad del triángulo | 0 de 20,000 | 5.6 |
| Asegurados con uno o ningún vecino | 10 de 150 | 5.7 |

---

## 7. Limitaciones

- Los datos de asegurados son **simulados**; sirven para ilustrar las propiedades, no para estimar riesgos reales.
- Los parámetros de la supervivencia de la figura 1 son ilustrativos.
- El radio ε = 0.5 es una elección ilustrativa; en un análisis real debe calibrarse con los datos.

---

## 8. Conclusiones

El análisis matemático tiene aplicaciones prácticas en la carrera de actuaría y ciencia de datos. La **numerabilidad** explica por qué las tablas de mortalidad son discretas y por qué una computadora trabaja solo con valores aproximados. La **propiedad arquimediana** y la **ley de los grandes números** indican cuántos asegurados se necesitan. Los **límites superior e inferior** describen los escenarios extremos que se repiten, y el **supremo** permite fijar cotas que no siempre se alcanzan. Los **intervalos encajados** sostienen el método de bisección para calcular tasas de retorno, y las **métricas** y las **vecindades** son la base de técnicas de agrupamiento y detección de datos atípicos. Por último, los **conjuntos abiertos y cerrados** ayudan a decidir si un caso límite debe considerarse aceptable.

Aunque el análisis matemático puede parecer abstracto, cada tema permite entender el análisis que realiza un actuario y decidir cuándo un resultado es bueno o no.

---

## 9. Referencias

- Apostol, T. M. (1974). *Mathematical analysis* (2nd ed.). Addison-Wesley.
- Bartle, R. G., y Sherbert, D. R. (2011). *Introduction to real analysis* (4th ed.). John Wiley & Sons.
- Bowers, N. L., Gerber, H. U., Hickman, J. C., Jones, D. A., y Nesbitt, C. J. (1997). *Actuarial mathematics* (2nd ed.). Society of Actuaries.
- Dickson, D. C. M., Hardy, M. R., y Waters, H. R. (2009). *Actuarial mathematics for life contingent risks*. Cambridge University Press.
- Ester, M., Kriegel, H.-P., Sander, J., y Xu, X. (1996). A density-based algorithm for discovering clusters in large spatial databases with noise. En *Proceedings of the Second International Conference on Knowledge Discovery and Data Mining* (pp. 226–231). AAAI Press.
- Goldberg, D. (1991). What every computer scientist should know about floating-point arithmetic. *ACM Computing Surveys, 23*(1), 5–48.
- Hamming, R. W. (1950). Error detecting and error correcting codes. *The Bell System Technical Journal, 29*(2), 147–160.
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95.
- Jorion, P. (2007). *Value at risk: The new benchmark for managing financial risk* (3rd ed.). McGraw-Hill.
- Rudin, W. (1976). *Principles of mathematical analysis* (3rd ed.). McGraw-Hill.

---

## Anexo A. Código de análisis

El código completo está en [`src/analisis_actuarial.py`](../src/analisis_actuarial.py). Genera los datos simulados, las figuras y los cálculos de las tablas.

## Anexo B. Datos simulados

Los 150 asegurados simulados están en [`data/asegurados_simulados.csv`](../data/asegurados_simulados.csv). Columnas: identificador, edad, suma asegurada (miles de pesos) y número de siniestros en el último año. Los siniestros se generaron con una distribución de Poisson cuya media crece con la edad. **Datos simulados; no corresponden a personas reales.**
