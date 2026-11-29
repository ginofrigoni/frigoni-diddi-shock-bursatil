"""
Precio → sentimiento, empresa por empresa — tesis versión 6.0. Fase 4 de CRISP-DM (modelado).

Pregunta: ¿el mercado ayuda a predecir el sentimiento de las noticias de cada empresa en la rueda siguiente?

Cuarto cambio (28/11/2026, decidido antes de correrlo; ver 4_modelado/README.md): se hace como noticias → precio,
con una fila por empresa y rueda y las mismas 7 variables, con los papeles al revés. La versión anterior, que
predecía el sentimiento del mercado con una fila por rueda, queda en el anexo.

Unidad: una empresa en una rueda t (dataset panel). Objetivo: 1 si el sentimiento inesperado de ESA empresa en la
rueda t+1 es > 0 (sus noticias de mañana son más positivas que su habitual). Solo entran las filas en que la empresa
tiene noticias en t+1: los días sin noticias no tienen nada que predecir.

Cada variable entra con k ruedas: hoy y las k − 1 anteriores de la misma empresa. k se elige por validación
temporal, de 1 a 10, junto con los hiperparámetros; es uno solo para A, B y los dos algoritmos.

  Modelo A (solo noticias):   sentimiento inesperado del mercado, sentimiento propio y hubo noticia (3k variables).
  Modelo B (A + mercado):     A + retorno de la acción, retorno del Merval, volumen anormal y VIX (7k variables).

Cuándo se conoce cada dato: los precios de t se conocen al cierre de t (17:00). La rueda t+1 junta las notas
publicadas desde las 17:00 de t hasta las 17:00 de t+1, así que una nota que comenta el cierre de t cae en t+1.
Las variables de t no usan nada de t+1.

Diseño, algoritmos, corte y bootstrap: 4_modelado/README.md y 4_modelado/modelado_comun.py.

Entrada:  3_preparacion_de_los_datos/dataset_unificado/salidas/dataset_panel.csv
Salidas (salidas/): metricas_test.csv, delta_auc.csv, hiperparametros.csv, importancias.csv,
                    validacion_por_k.csv, predicciones_test.csv, verificaciones.csv, precio_a_sentimiento.png;
                    metricas.csv

Uso:  python precio_a_sentimiento.py
"""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import roc_curve

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import modelado_comun as mc   # noqa: E402

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

RAIZ = AQUI.parent.parent
SALIDAS = AQUI / "salidas"
SALIDAS.mkdir(exist_ok=True)
NOTICIAS, MERCADO = mc.PS_NOTICIAS, mc.PS_MERCADO_EMPRESA

d = pd.read_csv(RAIZ / "3_preparacion_de_los_datos" / "dataset_unificado" / "salidas" / "dataset_panel.csv")
d = d.sort_values(["ticker", "rueda"]).reset_index(drop=True)
d = mc.con_rezagos(d, mc.columnas_dataset(NOTICIAS + MERCADO), grupo="ticker", sufijos=mc.CORTOS)
g = d.groupby("ticker")
d["rueda_siguiente"] = g["rueda"].shift(-1)
d["inesperado_empresa_siguiente"] = g["sentimiento_inesperado_empresa"].shift(-1)
d["sentimiento_sube"] = (d["inesperado_empresa_siguiente"] > 0).astype(int)


def vars_a(k):
    return mc.columnas_k(NOTICIAS, k)


def vars_b(k):
    return mc.columnas_k(NOTICIAS + MERCADO, k)


# mismas filas para todas las k: variables completas con K_MAX ruedas y la empresa con noticias en la rueda siguiente
completas = d[vars_b(mc.K_MAX) + ["inesperado_empresa_siguiente"]].notna().all(axis=1)
datos = d[completas].reset_index(drop=True)

metr, delta, hiper, imps, preds, info, val_k = mc.correr_comparacion(datos, "sentimiento_sube", vars_a, vars_b)
preds.insert(1, "ticker", datos.loc[datos["rueda"] >= mc.CORTE_TEST, "ticker"].to_numpy())
metr.round(6).to_csv(SALIDAS / "metricas_test.csv", index=False, encoding="utf-8")
delta.round(6).to_csv(SALIDAS / "delta_auc.csv", index=False, encoding="utf-8")
hiper.round(6).to_csv(SALIDAS / "hiperparametros.csv", index=False, encoding="utf-8")
imps.round(6).to_csv(SALIDAS / "importancias.csv", index=False, encoding="utf-8")
val_k.round(6).to_csv(SALIDAS / "validacion_por_k.csv", index=False, encoding="utf-8")
# redondeo a 10 decimales: el random forest suma en paralelo y el último decimal varía entre corridas (~1e-16)
preds.round(10).to_csv(SALIDAS / "predicciones_test.csv", index=False, encoding="utf-8")

# ── Controles ────────────────────────────────────────────────────────────
alt = d.copy(); alt.loc[alt.index[100], "retorno"] += 1   # cambiar un retorno no cambia rezagos de filas anteriores
ga = alt.groupby("ticker")
siguiente = d[["ticker", "rueda", "hubo_noticia", "sentimiento_inesperado_empresa"]].rename(
    columns={"rueda": "rueda_siguiente", "hubo_noticia": "noticia_siguiente", "sentimiento_inesperado_empresa": "ie_siguiente"})
cruce = datos[["ticker", "rueda_siguiente", "inesperado_empresa_siguiente"]].merge(siguiente, on=["ticker", "rueda_siguiente"], how="left")
controles = [
    ("Los rezagos usan solo ruedas anteriores de la misma empresa",
     all(np.allclose(ga["retorno"].shift(k).iloc[:100].fillna(0), d[f"retorno_t{k}"].iloc[:100].fillna(0)) for k in range(mc.K_MAX))),
    ("El rezago j de cada variable es el valor de j ruedas antes en la misma empresa",
     all(np.allclose(d.groupby("ticker")[c].shift(j).fillna(-999), d[f"{n}_t{j}"].fillna(-999))
         for c, n in (("sentimiento_inesperado", "inesperado"), ("sentimiento_propio", "propio"), ("hubo_noticia", "hubo_noticia"),
                      ("vix_arg", "vix"), ("ret_merval", "ret_merval"), ("vol_anormal", "vol_anormal"))
         for j in range(mc.K_MAX))),
    ("El modelo A usa las 3 variables de noticias y B agrega las 4 de mercado", len(vars_a(1)) == 3 and len(vars_b(1)) == 7),
    ("Todas las k se comparan sobre las mismas filas", bool(datos[vars_b(mc.K_MAX)].notna().all().all())),
    ("El objetivo es el sentimiento inesperado de la misma empresa en la rueda siguiente",
     bool(np.allclose(cruce["inesperado_empresa_siguiente"], cruce["ie_siguiente"]))),
    ("Solo entran filas en que la empresa tiene noticias en la rueda siguiente", bool((cruce["noticia_siguiente"] == 1).all())),
    ("Entrenamiento y test no comparten ruedas", info["ultima_rueda_entrenamiento"] < info["primera_rueda_test"]),
    ("El test empieza en febrero de 2026", info["primera_rueda_test"] >= mc.CORTE_TEST),
    ("17 empresas en entrenamiento y en test",
     datos.loc[datos["rueda"] < mc.CORTE_TEST, "ticker"].nunique() == 17 and datos.loc[datos["rueda"] >= mc.CORTE_TEST, "ticker"].nunique() == 17),
]
verif = pd.DataFrame(controles, columns=["control", "pasa"])
verif.to_csv(SALIDAS / "verificaciones.csv", index=False, encoding="utf-8")

# ── Métricas para el informe ─────────────────────────────────────────────
por_emp = datos.assign(test=datos["rueda"] >= mc.CORTE_TEST).groupby(["ticker", "test"]).size().unstack()
info["filas_test_por_empresa_min"] = int(por_emp[True].min())
info["filas_test_por_empresa_max"] = int(por_emp[True].max())
info["filas_entrenamiento_por_empresa_min"] = int(por_emp[False].min())
info["filas_entrenamiento_por_empresa_max"] = int(por_emp[False].max())
res = [{"metrica": k, "valor": v} for k, v in info.items()]
for _, x in metr.iterrows():
    for c in ("auc", "balanced_accuracy", "f1", "accuracy"):
        res.append({"metrica": f"{x['algoritmo']}_{x['modelo']}_{c}".replace(" ", "_"), "valor": round(x[c], 6)})
for _, x in delta.iterrows():
    for c in ("delta_auc", "ic95_inf", "ic95_sup", "p_unilateral"):
        res.append({"metrica": f"{x['algoritmo']}_{c}", "valor": round(x[c], 6)})
for _, x in hiper.iterrows():
    res.append({"metrica": f"{x['algoritmo']}_{x['modelo']}_k", "valor": int(x["k"])})
dl = delta.set_index("algoritmo").loc["logistica"]
res.append({"metrica": "mercado_aporta_segun_criterio", "valor": "sí" if dl["ic95_inf"] > 0 else "no"})
res.append({"metrica": "controles_ok", "valor": f"{int(verif['pasa'].sum())} de {len(verif)}"})
pd.DataFrame(res).to_csv(AQUI / "metricas.csv", index=False, encoding="utf-8")

# ── Figura ───────────────────────────────────────────────────────────────
fig, axs = plt.subplots(1, 3, figsize=(14, 4.4), gridspec_kw={"width_ratios": [1.2, 1, 1]})
y = preds["y"].to_numpy()
for nombre, color in (("A", "#5C6B7A"), ("B", "#B5700F")):
    fpr, tpr, _ = roc_curve(y, preds[f"logistica_{nombre}"])
    auc = metr.query("algoritmo == 'logistica' and modelo == @nombre")["auc"].iloc[0]
    axs[0].plot(fpr, tpr, color=color, lw=1.8, label=f"{'A · solo noticias' if nombre == 'A' else 'B · noticias + mercado'} (AUC {auc:.3f})")
axs[0].plot([0, 1], [0, 1], color="#999", ls="--", lw=1)
axs[0].set_xlabel("Falsos positivos"); axs[0].set_ylabel("Verdaderos positivos")
axs[0].set_title("Curva ROC en el test (regresión logística)", loc="left", fontsize=11, fontweight="bold")
axs[0].legend(loc="lower right", frameon=False, fontsize=8.5)
for ax, nombre in zip(axs[1:], ("A", "B")):
    x = metr.query("algoritmo == 'logistica' and modelo == @nombre").iloc[0]
    mat = np.array([[x["tn"], x["fp"]], [x["fn"], x["tp"]]])
    ax.imshow(mat, cmap="Oranges")
    for i in range(2):
        for j in range(2):
            ax.text(j, i, int(mat[i, j]), ha="center", va="center", fontsize=12,
                    color="white" if mat[i, j] > mat.max() / 2 else "#13202F")
    ax.set_xticks([0, 1], ["predice ≤ habitual", "predice > habitual"]); ax.set_yticks([0, 1], ["fue ≤ habitual", "fue > habitual"])
    ax.set_title(f"Matriz de confusión · modelo {nombre}", loc="left", fontsize=11, fontweight="bold")
fig.tight_layout()
fig.savefig(SALIDAS / "precio_a_sentimiento.png", dpi=160, facecolor="white")

print(pd.Series(info).to_string()); print()
print(metr[["algoritmo", "modelo", "auc", "balanced_accuracy", "f1", "accuracy", "pct_clase_1_predicha", "tn", "fp", "fn", "tp"]]
      .round(4).to_string(index=False)); print()
print(delta.round(4).to_string(index=False)); print()
print(hiper.round(4).to_string(index=False)); print()
print(val_k.pivot_table(index="k", columns=["algoritmo", "modelo"], values="auc_validacion").round(4).to_string()); print()
print(imps[imps["algoritmo"] == "logistica"].round(3).to_string(index=False)); print()
print(verif.to_string(index=False))
