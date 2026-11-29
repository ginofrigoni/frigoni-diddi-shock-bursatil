"""
Anexo · sensibilidad a k — tesis versión 6.0
Fase 5 de CRISP-DM (evaluación).

¿La conclusión depende de cuántas ruedas hacia atrás mira el modelo? En el modelo principal, k se elige
por validación (4_modelado). Acá se fija k, de 1 a 10, y para cada uno se comparan A y B con ese mismo k
en el test. Los hiperparámetros (C, o profundidad y hoja) se siguen eligiendo por validación temporal
dentro del entrenamiento, para cada k.

Esto NO sirve para elegir k (sería elegir mirando el test): sirve para ver si la lectura del resultado
(aporta / no aporta) es la misma con cualquier k. Con 10 comparaciones por dirección, que alguna salga
distinta puede ser azar: se mira el patrón.

Mismas filas, mismas variables, mismo corte y mismo bootstrap que 4_modelado. Precio → sentimiento es la
versión por empresa (cuarto cambio, 28/11/2026).
Salidas: salidas/sensibilidad_k.csv, salidas/sensibilidad_k.png, metricas_sensibilidad_k.csv

Uso:  python sensibilidad_k.py            (las dos direcciones)
      python sensibilidad_k.py --solo-ps  (rehace solo precio → sentimiento y conserva las filas de noticias → precio
                                           que ya están en salidas/sensibilidad_k.csv)
"""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(RAIZ / "4_modelado"))
import modelado_comun as mc   # noqa: E402

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

SALIDAS = AQUI / "salidas"
SALIDAS.mkdir(exist_ok=True)
DATASET = RAIZ / "3_preparacion_de_los_datos" / "dataset_unificado" / "salidas"


def noticias_a_precio():
    """Igual que 4_modelado/noticias_a_precio/noticias_a_precio.py."""
    d = pd.read_csv(DATASET / "dataset_panel.csv").sort_values(["ticker", "rueda"]).reset_index(drop=True)
    d = mc.con_rezagos(d, mc.columnas_dataset(mc.NP_MERCADO + mc.NP_NOTICIAS), grupo="ticker", sufijos=mc.CORTOS)
    d["retorno_siguiente"] = d.groupby("ticker")["retorno"].shift(-1)
    d["sube"] = (d["retorno_siguiente"] > 0).astype(int)
    mercado, noticias = mc.NP_MERCADO, mc.NP_NOTICIAS
    va = lambda k: mc.columnas_k(mercado, k)
    vb = lambda k: mc.columnas_k(mercado + noticias, k)
    d = d[d[vb(mc.K_MAX) + ["retorno_siguiente"]].notna().all(axis=1)].reset_index(drop=True)
    return d, "sube", va, vb


def precio_a_sentimiento():
    """Igual que 4_modelado/precio_a_sentimiento/precio_a_sentimiento.py (por empresa)."""
    d = pd.read_csv(DATASET / "dataset_panel.csv").sort_values(["ticker", "rueda"]).reset_index(drop=True)
    d = mc.con_rezagos(d, mc.columnas_dataset(mc.PS_NOTICIAS + mc.PS_MERCADO_EMPRESA), grupo="ticker", sufijos=mc.CORTOS)
    d["inesperado_empresa_siguiente"] = d.groupby("ticker")["sentimiento_inesperado_empresa"].shift(-1)
    d["sentimiento_sube"] = (d["inesperado_empresa_siguiente"] > 0).astype(int)
    va = lambda k: mc.columnas_k(mc.PS_NOTICIAS, k)
    vb = lambda k: mc.columnas_k(mc.PS_NOTICIAS + mc.PS_MERCADO_EMPRESA, k)
    d = d[d[vb(mc.K_MAX) + ["inesperado_empresa_siguiente"]].notna().all(axis=1)].reset_index(drop=True)
    return d, "sentimiento_sube", va, vb


SOLO_PS = "--solo-ps" in sys.argv
DIRECCIONES = [("noticias → precio", noticias_a_precio), ("precio → sentimiento", precio_a_sentimiento)]
if SOLO_PS:
    previas = pd.read_csv(SALIDAS / "sensibilidad_k.csv")
    filas = previas[previas["direccion"] == "noticias → precio"].to_dict("records")
    assert len(filas) == 20, len(filas)
    DIRECCIONES = DIRECCIONES[1:]
else:
    filas = []
for direccion, armar in DIRECCIONES:
    d, obj, va, vb = armar()
    ent = d[d["rueda"] < mc.CORTE_TEST].reset_index(drop=True)
    te = d[d["rueda"] >= mc.CORTE_TEST].reset_index(drop=True)
    y_ent, y_te = ent[obj].to_numpy(int), te[obj].to_numpy(int)
    f_ent, f_te = ent["rueda"].to_numpy(), te["rueda"].to_numpy()
    for alg in ("logistica", "random_forest"):
        for k in mc.GRILLA_K:
            prob, params = {}, {}
            for nombre, vars_k in (("A", va), ("B", vb)):
                cols = vars_k(k)
                mod, params[nombre], _ = mc.elegir_y_ajustar(alg, {k: ent[cols].to_numpy(float)}, y_ent, f_ent)
                prob[nombre] = mod.predict_proba(te[cols].to_numpy(float))[:, 1]
            x = mc.bootstrap_delta_auc(y_te, prob["A"], prob["B"], f_te)
            hp = (lambda p: f"C={p['C']}") if alg == "logistica" else (lambda p: f"{p['max_depth']}/{p['min_samples_leaf']}")
            filas.append({"direccion": direccion, "algoritmo": alg, "k": k, "variables_A": len(va(k)), "variables_B": len(vb(k)),
                          "hiper_A": hp(params["A"]), "hiper_B": hp(params["B"]),
                          "auc_A": mc.metricas(y_te, prob["A"])["auc"], "auc_B": mc.metricas(y_te, prob["B"])["auc"],
                          **x, "aporta": bool(x["ic95_inf"] > 0)})
            f = filas[-1]
            print(f"{direccion:22s} {alg:14s} k={k:2d}  A {f['auc_A']:.3f}  B {f['auc_B']:.3f}  "
                  f"ΔAUC {f['delta_auc']:+.3f} [{f['ic95_inf']:+.3f}; {f['ic95_sup']:+.3f}]  {'aporta' if f['aporta'] else '—'}", flush=True)

R = pd.DataFrame(filas)
R.round(6).to_csv(SALIDAS / "sensibilidad_k.csv", index=False, encoding="utf-8")

res = []
for direccion in R["direccion"].unique():
    clave = "noticias_a_precio" if direccion.startswith("noticias") else "precio_a_sentimiento"
    for alg in ("logistica", "random_forest"):
        t = R[(R["direccion"] == direccion) & (R["algoritmo"] == alg)]
        res += [{"metrica": f"{clave}_{alg}_k_que_aportan", "valor": f"{int(t['aporta'].sum())} de {len(t)}"},
                {"metrica": f"{clave}_{alg}_k_con_delta_positivo", "valor": f"{int((t['delta_auc'] > 0).sum())} de {len(t)}"},
                {"metrica": f"{clave}_{alg}_delta_auc_min", "valor": round(t["delta_auc"].min(), 6)},
                {"metrica": f"{clave}_{alg}_delta_auc_max", "valor": round(t["delta_auc"].max(), 6)}]
pd.DataFrame(res).to_csv(AQUI / "metricas_sensibilidad_k.csv", index=False, encoding="utf-8")

# ── Figura: ΔAUC con su intervalo, para cada k ───────────────────────────
fig, axs = plt.subplots(2, 2, figsize=(13, 7.5), sharex=True)
for i, (direccion, color) in enumerate((("noticias → precio", "#1F6FA3"), ("precio → sentimiento", "#B5700F"))):
    for j, alg in enumerate(("logistica", "random_forest")):
        ax = axs[j, i]
        t = R[(R["direccion"] == direccion) & (R["algoritmo"] == alg)]
        ax.errorbar(t["k"], t["delta_auc"], yerr=[t["delta_auc"] - t["ic95_inf"], t["ic95_sup"] - t["delta_auc"]],
                    fmt="o", color=color, ecolor=color, capsize=3, lw=1.4)
        ax.axhline(0, color="#999", lw=1, ls="--")
        ax.set_xticks(list(mc.GRILLA_K))
        ax.set_title(f"{direccion} · {'regresión logística' if alg == 'logistica' else 'random forest'}", loc="left", fontsize=11, fontweight="bold")
        ax.spines[["top", "right"]].set_visible(False)
        if j == 1:
            ax.set_xlabel("k: ruedas hacia atrás (contando hoy)")
        if i == 0:
            ax.set_ylabel("ΔAUC = AUC(B) − AUC(A), IC 95 %")
fig.suptitle("Sensibilidad a k: A y B con el mismo k, medidos en el test", x=0.01, ha="left", fontsize=12)
fig.tight_layout()
fig.savefig(SALIDAS / "sensibilidad_k.png", dpi=160, facecolor="white")

print()
print(pd.DataFrame(res).to_string(index=False))
