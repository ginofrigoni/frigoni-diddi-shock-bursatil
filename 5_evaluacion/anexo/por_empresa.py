"""
Anexo · resultado empresa por empresa — tesis versión 6.0
Fase 5 de CRISP-DM (evaluación).

¿El resultado es el mismo en las 17 empresas? En las dos direcciones, el modelo es uno solo por algoritmo
(regresión logística y random forest), entrenado con las filas de las 17 empresas juntas (4_modelado). Su nota en
el test es un único AUC con todas las filas. Acá se calcula esa misma nota con las filas de cada empresa por
separado, para el modelo A y el B:
  - noticias → precio: 58 ruedas de test por empresa;
  - precio → sentimiento (por empresa): las ruedas de test en que la empresa tiene noticias al día siguiente
    (entre 19 y 58, según la empresa).

No se reentrena nada: se usan las probabilidades guardadas en salidas/predicciones_test.csv de cada dirección.
El archivo de noticias → precio no tiene la empresa de cada fila; se reconstruye con los mismos pasos de
noticias_a_precio.py y se verifica, fila por fila, que la rueda y el resultado coincidan. En las dos direcciones
se verifica que, con todas las filas juntas, salgan los mismos AUC del modelo principal.

El ΔAUC de cada empresa lleva su intervalo del 95 % con el mismo bootstrap del modelo principal (bloques de
5 ruedas, 2.000 repeticiones, semilla 42), sobre las ruedas de test de esa empresa.

Es un análisis descriptivo: no cambia el criterio de la hipótesis, que se decide con las 17 empresas juntas.
Con 17 intervalos por algoritmo, que alguno quede entero de un lado del 0 puede ser azar.

Entradas: 3_preparacion_de_los_datos/dataset_unificado/salidas/dataset_panel.csv
          4_modelado/noticias_a_precio/ y 4_modelado/precio_a_sentimiento/: salidas/predicciones_test.csv y metricas.csv
Salidas:  salidas/por_empresa.csv, salidas/por_empresa.png (noticias → precio),
          salidas/por_empresa_ps.png (precio → sentimiento), metricas_por_empresa.csv

Uso:  python por_empresa.py
"""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(RAIZ / "4_modelado"))
import modelado_comun as mc   # noqa: E402

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

SALIDAS = AQUI / "salidas"
MODELADO = RAIZ / "4_modelado"
ALGS = {"logistica": "Regresión logística", "random_forest": "Random forest"}
DIRS = {"np": ("noticias → precio", MODELADO / "noticias_a_precio"),
        "ps": ("precio → sentimiento", MODELADO / "precio_a_sentimiento")}
panel = pd.read_csv(RAIZ / "3_preparacion_de_los_datos" / "dataset_unificado" / "salidas" / "dataset_panel.csv")
empresas = panel[["ticker", "empresa", "sector"]].drop_duplicates()

# ── 1. Las predicciones del test de cada dirección, con la empresa de cada fila ──
# noticias → precio: la empresa se reconstruye con los mismos pasos de noticias_a_precio.py
MERCADO, NOTICIAS = mc.NP_MERCADO, mc.NP_NOTICIAS
d = panel.sort_values(["ticker", "rueda"]).reset_index(drop=True)
d = mc.con_rezagos(d, mc.columnas_dataset(MERCADO + NOTICIAS), grupo="ticker", sufijos=mc.CORTOS)
d["retorno_siguiente"] = d.groupby("ticker")["retorno"].shift(-1)
d["sube"] = (d["retorno_siguiente"] > 0).astype(int)
completas = d[mc.columnas_k(MERCADO + NOTICIAS, mc.K_MAX) + ["retorno_siguiente"]].notna().all(axis=1)
te = d[completas & (d["rueda"] >= mc.CORTE_TEST)].reset_index(drop=True)
pred_np = pd.read_csv(DIRS["np"][1] / "salidas" / "predicciones_test.csv")
assert len(pred_np) == len(te), (len(pred_np), len(te))
assert (pred_np["rueda"].astype(str).to_numpy() == te["rueda"].astype(str).to_numpy()).all(), "las ruedas no coinciden"
assert (pred_np["y"].to_numpy() == te["sube"].to_numpy()).all(), "los resultados no coinciden"
pred_np["ticker"] = te["ticker"].to_numpy()
# precio → sentimiento: las predicciones ya traen la empresa
pred_ps = pd.read_csv(DIRS["ps"][1] / "salidas" / "predicciones_test.csv")
PRED = {dk: p.merge(empresas, on="ticker", how="left") for dk, p in (("np", pred_np), ("ps", pred_ps))}

# control: con todas las filas juntas se reproducen los AUC del modelo principal
METR = {dk: pd.read_csv(carpeta / "metricas.csv").set_index("metrica")["valor"] for dk, (_, carpeta) in DIRS.items()}
for dk in DIRS:
    for alg in ALGS:
        for m in ("A", "B"):
            auc = roc_auc_score(PRED[dk]["y"], PRED[dk][f"{alg}_{m}"])
            assert abs(auc - float(METR[dk][f"{alg}_{m}_auc"])) < 1e-6, (dk, alg, m)

# ── 2. La nota de cada empresa ───────────────────────────────────────────
filas = []
for dk, (direccion, _) in DIRS.items():
    for alg in ALGS:
        for (tk, emp, sec), g in PRED[dk].groupby(["ticker", "empresa", "sector"]):
            y, pa, pb = g["y"].to_numpy(int), g[f"{alg}_A"].to_numpy(), g[f"{alg}_B"].to_numpy()
            bs = mc.bootstrap_delta_auc(y, pa, pb, g["rueda"].to_numpy())
            filas.append({"direccion": direccion, "ticker": tk, "empresa": emp, "sector": sec, "algoritmo": alg,
                          "ruedas_test": len(g), "pct_clase_1": y.mean(), "auc_A": roc_auc_score(y, pa),
                          "auc_B": roc_auc_score(y, pb), **bs, "aporta": bs["ic95_inf"] > 0, "empeora": bs["ic95_sup"] < 0})
todo = pd.DataFrame(filas)
todo["_d"] = todo["direccion"].map({v[0]: i for i, v in enumerate(DIRS.values())})
todo["_a"] = todo["algoritmo"].map({a: i for i, a in enumerate(ALGS)})
todo = todo.sort_values(["_d", "_a", "delta_auc"], ascending=[True, True, False]).drop(columns=["_d", "_a"]).reset_index(drop=True)
todo.round(6).to_csv(SALIDAS / "por_empresa.csv", index=False, encoding="utf-8")

# ── 3. Resumen para el informe ───────────────────────────────────────────
lista = lambda s: ", ".join(x.replace(".BA", "") for x in s) if len(s) else "ninguna"   # noqa: E731
corto = lambda t: t.replace(".BA", "")   # noqa: E731
SLUG = str.maketrans("áéíóú ", "aeiou_")
res = [("empresas", todo["ticker"].nunique(), "")]
for dk, (direccion, _) in DIRS.items():
    t_dir = todo[todo["direccion"] == direccion]
    n_rt = t_dir.drop_duplicates("ticker")["ruedas_test"]
    res += [(f"{dk}_ruedas_test_por_empresa_min", int(n_rt.min()), corto(t_dir.loc[n_rt.idxmin(), "ticker"])),
            (f"{dk}_ruedas_test_por_empresa_max", int(n_rt.max()), "")]
    for alg in ALGS:
        r = t_dir[t_dir["algoritmo"] == alg].reset_index(drop=True)
        mx, mn = r.iloc[0], r.iloc[-1]
        res += [(f"{dk}_{alg}_{n}", v, det) for n, v, det in [
            ("delta_positivo", int((r["delta_auc"] > 0).sum()), lista(r.loc[r["delta_auc"] > 0, "ticker"])),
            ("delta_negativo", int((r["delta_auc"] < 0).sum()), lista(r.loc[r["delta_auc"] < 0, "ticker"])),
            ("aportan", int(r["aporta"].sum()), lista(r.loc[r["aporta"], "ticker"])),
            ("empeoran", int(r["empeora"].sum()), lista(r.loc[r["empeora"], "ticker"])),
            ("auc_A_promedio", round(r["auc_A"].mean(), 6), ""),
            ("auc_B_promedio", round(r["auc_B"].mean(), 6), ""),
            ("delta_auc_promedio", round(r["delta_auc"].mean(), 6), ""),
            ("delta_auc_mediana", round(r["delta_auc"].median(), 6), ""),
            ("delta_auc_max", round(mx["delta_auc"], 6), corto(mx["ticker"])),
            ("delta_auc_min", round(mn["delta_auc"], 6), corto(mn["ticker"])),
            ("auc_B_max", round(r["auc_B"].max(), 6), corto(r.loc[r["auc_B"].idxmax(), "ticker"])),
            ("auc_B_min", round(r["auc_B"].min(), 6), corto(r.loc[r["auc_B"].idxmin(), "ticker"])),
            ("ancho_ic_promedio", round((r["ic95_sup"] - r["ic95_inf"]).mean(), 6), ""),
            ("auc_A_bajo_05", int((r["auc_A"] < 0.5).sum()), lista(r.loc[r["auc_A"] < 0.5, "ticker"])),
            ("auc_B_bajo_05", int((r["auc_B"] < 0.5).sum()), lista(r.loc[r["auc_B"] < 0.5, "ticker"])),
        ]]
        for sec, g in r.groupby("sector"):
            s = sec.lower().translate(SLUG)
            res += [(f"{dk}_{alg}_sector_{s}_empresas", len(g), lista(g["ticker"])),
                    (f"{dk}_{alg}_sector_{s}_auc_A", round(g["auc_A"].mean(), 6), ""),
                    (f"{dk}_{alg}_sector_{s}_auc_B", round(g["auc_B"].mean(), 6), ""),
                    (f"{dk}_{alg}_sector_{s}_delta_auc", round(g["delta_auc"].mean(), 6), "")]
    # ¿los dos algoritmos coinciden en el signo del ΔAUC de cada empresa?
    ancho = t_dir.pivot(index="ticker", columns="algoritmo", values="delta_auc")
    igual = np.sign(ancho["logistica"]) == np.sign(ancho["random_forest"])
    pos2 = (ancho > 0).all(axis=1)
    ap = t_dir.pivot(index="ticker", columns="algoritmo", values="aporta").all(axis=1)
    res += [(f"{dk}_mismo_signo_en_los_dos", int(igual.sum()), lista(ancho.index[igual])),
            (f"{dk}_positivo_en_los_dos", int(pos2.sum()), lista(ancho.index[pos2])),
            (f"{dk}_aporta_en_los_dos", int(ap.sum()), lista(ap.index[ap])),
            (f"{dk}_correlacion_delta_entre_algoritmos", round(ancho["logistica"].corr(ancho["random_forest"]), 6), "")]
resumen = pd.DataFrame(res, columns=["metrica", "valor", "detalle"])
resumen.to_csv(AQUI / "metricas_por_empresa.csv", index=False, encoding="utf-8")

# ── 4. Figuras: una por dirección, con los dos algoritmos y las empresas en el orden de la logística ──
for dk, (direccion, _) in DIRS.items():
    t_dir = todo[todo["direccion"] == direccion]
    orden = t_dir[t_dir["algoritmo"] == "logistica"]["ticker"].tolist()[::-1]
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.6), sharey=True)
    for ax, (alg, titulo) in zip(axs, ALGS.items()):
        o = t_dir[t_dir["algoritmo"] == alg].set_index("ticker").loc[orden].reset_index()
        for i, x in o.iterrows():
            color = "#B5700F" if x["aporta"] else ("#C62828" if x["empeora"] else "#1F6FA3")
            ax.plot([x["ic95_inf"], x["ic95_sup"]], [i, i], color=color, lw=1.8, alpha=0.85)
            ax.plot(x["delta_auc"], i, "o", color=color, ms=6.5)
        delta_todas = float(METR[dk][f"{alg}_delta_auc"])
        ax.axvline(0, color="#555", lw=1)
        ax.axvline(delta_todas, color="#1F6FA3", lw=1.2, ls="--")
        ax.text(delta_todas, len(o) - 0.35, f" las 17 juntas: {delta_todas:+.3f}".replace(".", ",").replace("-", "−"),
                color="#1F6FA3", fontsize=8.5, va="bottom")
        ax.set_ylim(-0.7, len(o) + 0.4)
        ax.set_xlabel("ΔAUC (B − A) en el test, con su intervalo del 95 %")
        ax.set_title(titulo, loc="left", fontsize=11, fontweight="bold")
        ax.grid(axis="x", color="#E5E7EB", lw=0.8); ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    emp = t_dir.drop_duplicates("ticker").set_index("ticker")["empresa"]
    axs[0].set_yticks(range(len(orden)), [f"{corto(t)} · {emp[t]}" for t in orden], fontsize=8.5)
    fig.suptitle(f"{direccion[0].upper() + direccion[1:]}, empresa por empresa", x=0.01, ha="left", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(SALIDAS / ("por_empresa.png" if dk == "np" else "por_empresa_ps.png"), dpi=160, facecolor="white")

for (direccion, alg), t in todo.groupby(["direccion", "algoritmo"], sort=False):
    print(f"── {direccion} · {alg}")
    print(t[["ticker", "empresa", "ruedas_test", "pct_clase_1", "auc_A", "auc_B", "delta_auc", "ic95_inf", "ic95_sup",
             "aporta", "empeora"]].round(3).to_string(index=False))
    print()
print(resumen[~resumen["metrica"].str.contains("sector")].to_string(index=False))
