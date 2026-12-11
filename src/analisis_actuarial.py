"""
Análisis matemático aplicado a la actuaría y la ciencia de datos.

Reproduce las figuras, tablas y cálculos del documento del proyecto.
Semilla fija (2026) para que los resultados sean reproducibles.

Ejecución (desde la raíz del repositorio):
    python src/analisis_actuarial.py
"""

import json
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # genera figuras sin abrir ventanas
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Rutas relativas a la raíz del repositorio (no se usan rutas absolutas)
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figuras"
OUT = ROOT / "outputs"
DATA = ROOT / "data"
for carpeta in (FIG, OUT, DATA):
    carpeta.mkdir(parents=True, exist_ok=True)

AZUL = "#1f4e79"
NARANJA = "#c55a11"
SEMILLA = 2026
rng = np.random.default_rng(SEMILLA)

plt.rcParams.update({
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "figure.dpi": 150,
})

R = {}  # resultados numéricos que se exportan a outputs/resultados.json


def guardar(fig, nombre):
    """Guarda la figura en figuras/ y libera la memoria."""
    fig.tight_layout()
    fig.savefig(FIG / nombre, dpi=200)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 3.1 Numerabilidad: edades enteras vs. supervivencia continua
# ---------------------------------------------------------------------------
def seccion_numerabilidad():
    B, c = 0.00003, 0.09  # parámetros ilustrativos tipo Gompertz

    def S(x):
        return np.exp(-(B / c) * (np.exp(c * x) - 1))

    xs = np.linspace(0, 100, 500)
    edades = np.arange(0, 101)

    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    ax.plot(xs, S(xs), color=AZUL, lw=2, label="Modelo continuo S(x)")
    ax.scatter(edades, S(edades), s=10, color=NARANJA, zorder=3,
               label="Solo edades enteras (conjunto numerable)")
    ax.set_xlabel("Edad x (años)")
    ax.set_ylabel("Probabilidad de sobrevivir hasta x")
    ax.legend(frameon=False, fontsize=8)
    guardar(fig, "fig1_supervivencia.png")

    R["S_30"] = round(float(S(30)), 4)
    R["S_60"] = round(float(S(60)), 4)
    R["S_100"] = round(float(S(100)), 4)


# ---------------------------------------------------------------------------
# 3.2 Propiedad arquimediana y ley de los grandes números
# ---------------------------------------------------------------------------
def seccion_arquimediana():
    p, N = 0.08, 100_000
    ensayos = rng.random(N) < p
    n_arr = np.arange(1, N + 1)
    freq = np.cumsum(ensayos) / n_arr

    idx = np.unique(np.logspace(0, np.log10(N), 400).astype(int)) - 1
    banda = 2 * np.sqrt(p * (1 - p) / n_arr[idx])

    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    ax.semilogx(n_arr[idx], freq[idx], color=AZUL, lw=1.4,
                label="Frecuencia relativa acumulada")
    ax.axhline(p, color=NARANJA, ls="--", label="p = 0.08 (valor verdadero)")
    ax.fill_between(n_arr[idx], p - banda, p + banda, color="grey", alpha=0.2,
                    label="Banda de ±2 errores estándar")
    ax.set_xlabel("Número de asegurados n (escala logarítmica)")
    ax.set_ylabel("Frecuencia relativa")
    ax.set_ylim(0, 0.2)
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    guardar(fig, "fig2_arquimediana_frecuencia.png")

    tabla = []
    for nn in [10, 100, 1_000, 10_000, 100_000]:
        f_hat = float(freq[nn - 1])
        tabla.append({
            "n": nn,
            "frecuencia": round(f_hat, 4),
            "error": round(abs(f_hat - p), 4),
            "banda_2ee": round(2 * np.sqrt(p * (1 - p) / nn), 4),
        })
    R["tabla_arquimediana"] = tabla
    # Tamaño de cartera para que la banda de 2 errores estándar sea < 0.01
    R["n_requerido_error_0_01"] = int(np.ceil(round(4 * p * (1 - p) / 0.01**2, 6)))


# ---------------------------------------------------------------------------
# 3.3 Límites superior e inferior
# ---------------------------------------------------------------------------
def seccion_limites():
    n = np.arange(1, 41)
    a = (-1.0) ** n * (1 + 1.0 / n)
    s = 0.5 + (-1.0) ** n * (0.3 - 0.2 / n)

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))
    axes[0].plot(n, a, "o-", ms=3, lw=0.8, color=AZUL)
    axes[0].axhline(1, ls=":", color=NARANJA)
    axes[0].axhline(-1, ls=":", color=NARANJA)
    axes[0].set_title(r"(a) $a_n=(-1)^n(1+1/n)$", fontsize=9)
    axes[0].set_xlabel("n")

    axes[1].plot(n, s, "o-", ms=3, lw=0.8, color=AZUL)
    axes[1].axhline(0.8, ls=":", color=NARANJA)
    axes[1].axhline(0.2, ls=":", color=NARANJA)
    axes[1].set_title(r"(b) $s_n=0.5+(-1)^n(0.3-0.2/n)$", fontsize=9)
    axes[1].set_xlabel("n")
    guardar(fig, "fig3_limites_superior_inferior.png")

    R["sup_b_cola"] = round(float(s[29:].max()), 4)  # n >= 30
    R["inf_b_cola"] = round(float(s[29:].min()), 4)


# ---------------------------------------------------------------------------
# 3.4 Intervalos encajados y bisección: TIR de un proyecto
# ---------------------------------------------------------------------------
def seccion_biseccion():
    CF0 = -10_000.0
    flujos = [3_000.0] * 5

    def f(r):
        return CF0 + sum(cf / (1 + r) ** t for t, cf in enumerate(flujos, start=1))

    a, b = 0.0, 0.5
    intervalos = [(a, b)]
    tabla = []
    for k in range(1, 9):
        c = (a + b) / 2
        fc = f(c)
        tabla.append({"k": k, "a": round(a, 6), "b": round(b, 6),
                      "c": round(c, 6), "f_c": round(fc, 2),
                      "longitud": round(b - a, 6)})
        if f(a) * fc <= 0:
            b = c
        else:
            a = c
        intervalos.append((a, b))
    R["tabla_biseccion"] = tabla
    R["tir_aprox_8_iter"] = round((a + b) / 2, 5)

    # Referencia con 80 iteraciones
    lo, hi = 0.0, 0.5
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    R["tir_referencia"] = round((lo + hi) / 2, 6)

    rr = np.linspace(0, 0.5, 300)
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.4),
                             gridspec_kw={"width_ratios": [1, 1.1]})
    axes[0].plot(rr * 100, [f(x) for x in rr], color=AZUL, lw=1.8)
    axes[0].axhline(0, color="black", lw=0.8)
    axes[0].set_xlabel("Tasa r (%)")
    axes[0].set_ylabel("Valor presente neto f(r)")
    axes[0].set_title("(a) La función cambia de signo", fontsize=9)
    for k, (lo_k, hi_k) in enumerate(intervalos[:7]):
        axes[1].plot([lo_k * 100, hi_k * 100], [k, k], "o-", color=AZUL, ms=3)
    axes[1].axvline(R["tir_referencia"] * 100, ls="--", color=NARANJA, lw=1)
    axes[1].set_xlabel("Tasa r (%)")
    axes[1].set_ylabel("Iteración k")
    axes[1].invert_yaxis()
    axes[1].set_title("(b) Intervalos encajados que se achican", fontsize=9)
    guardar(fig, "fig4_biseccion_intervalos_encajados.png")


# ---------------------------------------------------------------------------
# 3.5 Supremo: aproximaciones decimales de sqrt(2)
# ---------------------------------------------------------------------------
def seccion_supremo():
    tabla = []
    for k in range(0, 6):
        escala = 10**k
        inferior = Fraction(int(np.floor(np.sqrt(2) * escala)), escala)
        superior = inferior + Fraction(1, escala)
        tabla.append({
            "k": k,
            "a": str(float(inferior)),
            "b": str(float(superior)),
            "a2": str(float(inferior * inferior)),
            "b2": str(float(superior * superior)),
        })
    R["tabla_supremo"] = tabla


# ---------------------------------------------------------------------------
# 3.6 Espacios métricos: distancia euclidiana y Hamming
# ---------------------------------------------------------------------------
def seccion_espacios_metricos():
    df = pd.DataFrame({
        "id": [f"A{i:03d}" for i in range(1, 151)],
        "edad": rng.integers(18, 76, 150),
    })
    df["suma_asegurada_miles"] = np.round(
        np.exp(rng.normal(np.log(500), 0.5, 150)), 1)
    df["siniestros"] = rng.poisson(0.05 + 0.002 * (df["edad"] - 18))
    df.to_csv(DATA / "asegurados_simulados.csv", index=False)
    R["muestra_datos"] = df.head(8).to_dict(orient="records")

    # Estandarización para que ninguna variable pese más por su escala
    z_edad = (df["edad"] - df["edad"].mean()) / df["edad"].std()
    log_suma = np.log(df["suma_asegurada_miles"])
    z_suma = (log_suma - log_suma.mean()) / log_suma.std()
    X = np.column_stack([z_edad.values, z_suma.values])

    # Matriz de distancias euclidianas
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=-1))

    # Verificación de la desigualdad del triángulo en 20,000 ternas
    i, j, k = rng.integers(0, 150, (3, 20_000))
    violaciones = int(np.sum(D[i, j] > D[i, k] + D[k, j] + 1e-12))
    R["violaciones_triangulo"] = violaciones
    R["simetria_ok"] = bool(np.allclose(D, D.T))

    # Distancia de Hamming entre perfiles categóricos
    perfiles = {
        "P1": ("S", "U", "B", "N"),
        "P2": ("N", "U", "B", "N"),
        "P3": ("N", "R", "A", "S"),
    }

    def hamming(u, v):
        return sum(x != y for x, y in zip(u, v))

    R["tabla_hamming"] = [
        {"perfil": u, **{v: hamming(perfiles[u], perfiles[v]) for v in perfiles}}
        for u in perfiles
    ]
    return df, X, D


# ---------------------------------------------------------------------------
# 3.7 Vecindades y detección de atípicos
# ---------------------------------------------------------------------------
def seccion_vecindades(df, X, D, eps=0.5):
    conteo = (D <= eps).sum(axis=1) - 1  # vecinos sin contar al propio punto
    orden = np.argsort(conteo)
    elegidos = [orden[0], orden[1], orden[len(orden) // 2], orden[-2], orden[-1]]

    R["tabla_vecindades"] = [
        {"id": df.loc[e, "id"], "edad": int(df.loc[e, "edad"]),
         "suma": float(df.loc[e, "suma_asegurada_miles"]),
         "vecinos": int(conteo[e])}
        for e in elegidos
    ]
    R["atipicos_vecinos_menor_igual_1"] = int((conteo <= 1).sum())

    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.6))
    for ax, central in zip(axes, [orden[0], orden[-1]]):
        ax.scatter(X[:, 0], X[:, 1], s=14, color="#bfbfbf")
        vecinos = np.where(D[central] <= eps)[0]
        vecinos = vecinos[vecinos != central]
        ax.scatter(X[vecinos, 0], X[vecinos, 1], s=18, color=AZUL,
                   label="Vecinos en la bola")
        ax.scatter(X[central, 0], X[central, 1], s=60, color=NARANJA,
                   zorder=5, label="Punto analizado")
        ax.add_patch(plt.Circle((X[central, 0], X[central, 1]), eps,
                                fill=False, ls="--", color=NARANJA, lw=1))
        ax.set_aspect("equal", adjustable="datalim")  # la bola se ve como círculo
        ax.set_xlabel("Edad estandarizada")
        ax.set_ylabel("Suma asegurada (log, estandarizada)")
    axes[0].set_title(f"(a) Punto aislado: {conteo[orden[0]]} vecinos", fontsize=9)
    axes[1].set_title(f"(b) Punto denso: {conteo[orden[-1]]} vecinos", fontsize=9)
    axes[0].legend(frameon=True, fontsize=7, loc="upper right")
    guardar(fig, "fig5_vecindades_atipicos.png")


# ---------------------------------------------------------------------------
# 3.8 Conjuntos abiertos y cerrados: prima vs. siniestros esperados
# ---------------------------------------------------------------------------
def seccion_abiertos_cerrados():
    gx = np.linspace(0, 10, 400)
    GX, GY = np.meshgrid(gx, gx)
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.5))

    axes[0].contourf(GX, GY, (GY < GX).astype(float), levels=[0.5, 1.5],
                     colors=[AZUL], alpha=0.25)
    axes[0].plot([0, 10], [0, 10], ls="--", color=NARANJA, lw=1.5)
    axes[0].scatter([5], [5], facecolors="white", edgecolors=NARANJA, s=50, zorder=5)
    axes[0].set_title(r"(a) Abierto: $A=\{(p,s): s<p\}$", fontsize=9)

    axes[1].contourf(GX, GY, (GY <= GX).astype(float), levels=[0.5, 1.5],
                     colors=[AZUL], alpha=0.25)
    axes[1].plot([0, 10], [0, 10], ls="-", color=NARANJA, lw=1.5)
    axes[1].scatter([5], [5], color=NARANJA, s=50, zorder=5)
    axes[1].set_title(r"(b) Cerrado: $C=\{(p,s): s\leq p\}$", fontsize=9)

    for ax in axes:
        ax.set_xlabel("Prima p (miles)")
        ax.set_ylabel("Siniestros esperados s (miles)")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_aspect("equal")
        ax.grid(False)
    guardar(fig, "fig6_abiertos_cerrados.png")


# ---------------------------------------------------------------------------
def _convertir(o):
    """Convierte tipos de NumPy a tipos nativos de Python para el JSON."""
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.bool_):
        return bool(o)
    raise TypeError(f"Tipo no serializable: {type(o)}")


def main():
    seccion_numerabilidad()
    seccion_arquimediana()          # consume la semilla; no cambiar el orden
    seccion_limites()
    seccion_biseccion()
    seccion_supremo()
    df, X, D = seccion_espacios_metricos()  # consume la semilla después
    seccion_vecindades(df, X, D)
    seccion_abiertos_cerrados()

    with open(OUT / "resultados.json", "w", encoding="utf-8") as fh:
        json.dump(R, fh, ensure_ascii=False, indent=2, default=_convertir)
    print(json.dumps(R, ensure_ascii=False, indent=2, default=_convertir))
    print(f"\nFiguras en: {FIG}\nResultados en: {OUT / 'resultados.json'}")


if __name__ == "__main__":
    main()
