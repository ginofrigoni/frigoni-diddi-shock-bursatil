"""
Figuras de la presentación — tesis versión 6.0. Fase 6 de CRISP-DM (despliegue).

Genera las tres imágenes que la presentación usa y que no salen de ninguna carpeta del proyecto:
  figuras/como_funciona_el_modelo.png   anexo A1: cómo entrena, predice y se evalúa noticias → precio. Las filas
                                        de ejemplo tienen números INVENTADOS (la imagen lo dice); los totales y
                                        los AUC son los reales.
  figuras/por_empresa_np.png            anexo A2: ΔAUC de cada empresa en noticias → precio, con los dos algoritmos.
  figuras/por_empresa_ps.png            anexo A2: lo mismo en precio → sentimiento.

Los números salen de 6_despliegue/informe/generado/numeros.tex (los mismos del informe) y de
5_evaluacion/anexo/salidas/por_empresa.csv. El tamaño de cada imagen es el del hueco de la diapositiva (11,9 × 4,85
pulgadas), así las letras quedan a su tamaño real. Después de correrlo, la imagen se reemplaza en la diapositiva.

Entradas: 6_despliegue/informe/generado/numeros.tex, 5_evaluacion/anexo/salidas/por_empresa.csv
Salidas:  figuras/*.png

Uso:  python figuras_presentacion.py
"""

import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from sklearn.metrics import roc_auc_score

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SALIDAS = AQUI / "figuras"
SALIDAS.mkdir(exist_ok=True)
D = dict(re.findall(r"csname dato@(.*?)\\endcsname\{([^}]*)\}",
                    (RAIZ / "6_despliegue" / "informe" / "generado" / "numeros.tex").read_text(encoding="utf-8")))
plt.rcParams["font.family"] = "Segoe UI"

AZUL, AZUL_C = "#1F6FA3", "#E8F1F8"
VERDE, VERDE_C = "#2E7D32", "#E3F1E4"
ROJO, ROJO_C = "#C62828", "#FBE4E4"
GRIS, GRIS_C = "#4A5568", "#F1F3F5"
NARANJA, NARANJA_C = "#B5700F", "#FBEFD9"
TINTA = "#13202F"
W, H = 11.9, 4.85


def coma(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


# ── Anexo A1: cómo funciona el modelo ────────────────────────────────────
def como_funciona():
    # Filas de test inventadas: (empresa, día, probabilidad, subió)
    test = [("Galicia", "10/03", 0.62, 1), ("Aluar", "10/03", 0.57, 0),
            ("Galicia", "11/03", 0.48, 0), ("Aluar", "11/03", 0.50, 1),
            ("Galicia", "12/03", 0.55, 0), ("Aluar", "12/03", 0.45, 0),
            ("Galicia", "13/03", 0.66, 1), ("Aluar", "13/03", 0.41, 1)]
    gal = [f for f in test if f[0] == "Galicia"]
    alu = [f for f in test if f[0] == "Aluar"]
    auc = lambda filas: roc_auc_score([f[3] for f in filas], [f[2] for f in filas])   # noqa: E731

    def pares(filas):
        pos = [f[2] for f in filas if f[3]]
        neg = [f[2] for f in filas if not f[3]]
        return sum(p > n for p in pos for n in neg), len(pos) * len(neg)

    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")

    def caja(x, y, w, h, texto, fc, ec, size=9, bold=False, color=TINTA, ha="center", lw=0.9):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.05", fc=fc, ec=ec, lw=lw))
        tx = x + w / 2 if ha == "center" else x + 0.07
        ax.text(tx, y + h / 2, texto, ha=ha, va="center", fontsize=size, color=color,
                fontweight="bold" if bold else "normal", linespacing=1.25)

    def flecha(x0, y0, x1, y1, color=GRIS, lw=1.1, ms=9):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms, lw=lw, color=color))

    def texto(x, y, t, size=9, color=TINTA, bold=False, ha="left", va="top"):
        ax.text(x, y, t, fontsize=size, color=color, fontweight="bold" if bold else "normal",
                ha=ha, va=va, linespacing=1.25)

    gap = 0.3
    cw = (W - 3 * gap) / 4
    xs = [i * (cw + gap) for i in range(4)]
    y0, y1 = 0.3, H - 0.02

    def columna(i, numero, titulo, sub):
        x = xs[i]
        ax.add_patch(FancyBboxPatch((x + 0.01, y0), cw - 0.02, y1 - y0, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc="white", ec="#D0D5DB", lw=1))
        ax.add_patch(plt.Circle((x + 0.24, 4.6), 0.14, color=AZUL))
        ax.text(x + 0.24, 4.6, numero, ha="center", va="center", fontsize=10, color="white", fontweight="bold")
        texto(x + 0.45, 4.69, titulo, size=11.5, color=AZUL, bold=True)
        texto(x + 0.12, 4.38, sub, size=8.8, color=GRIS)
        if i < 3:
            flecha(x + cw + 0.03, 2.6, x + cw + gap - 0.03, 2.6, color=AZUL, lw=1.6, ms=12)

    def lista_ordenada(x, y, filas, w, h=0.235, paso=0.27, size=8.6):
        for j, (e, dia, p, s) in enumerate(sorted(filas, key=lambda f: -f[2])):
            caja(x, y - j * paso, w, h, f"{e} {dia}  ·  prob. {coma(p)}  ·  {'subió' if s else 'no subió'}",
                 VERDE_C if s else ROJO_C, VERDE if s else ROJO, size=size, ha="left", lw=0.8)

    filas_ent, filas_te = D["np.filas_entrenamiento"], D["np.filas_test"]
    ruedas_ent, ruedas_te, k = D["np.ruedas_entrenamiento"], D["np.ruedas_test"], D["np.k"]
    # 1. Entrenar
    x = xs[0] + 0.12; w = cw - 0.24
    columna(0, "1", "ENTRENAR", "13/06/2025 a 30/01/2026.\nLas 17 empresas, mezcladas en una tabla.")
    texto(x, 3.98, "Empresa y día", size=7.8, color=GRIS, bold=True)
    texto(x + 1.06, 3.98, "Sus datos", size=7.8, color=GRIS, bold=True)
    texto(x + w, 3.98, "¿Subió\nmañana?", size=7.8, color=GRIS, bold=True, ha="right")
    for j, (f, s) in enumerate([("Galicia 13/06", 1), ("Aluar 13/06", 0), ("YPF 13/06", 1), ("Galicia 16/06", 0)]):
        y = 3.42 - j * 0.3
        caja(x, y, 1.0, 0.25, f, AZUL_C, "#9DB4D3", size=8.6)
        caja(x + 1.06, y, 0.98, 0.25, f"{k} ruedas", "white", "#C9CED6", size=8.4, color=GRIS)
        caja(x + w - 0.42, y, 0.42, 0.25, "sí" if s else "no", VERDE_C if s else ROJO_C, VERDE if s else ROJO, size=8.6)
    texto(x + w / 2, 2.43, f"… {filas_ent} filas = 17 empresas × {ruedas_ent} ruedas", size=8.4, color=GRIS, ha="center")
    caja(x, 1.38, w, 0.86, f"k = {k}: cada fila lleva los datos de\nese día y de las {int(k) - 1} ruedas anteriores.\n"
         "k se eligió con la validación,\nprobando de 1 a 10.", AZUL_C, AZUL, size=8.5)
    flecha(x + w / 2, 1.34, x + w / 2, 1.14)
    caja(x, 0.42, w, 0.68, "UNA SOLA FÓRMULA\npara las 17 empresas\n(logística o random forest)", NARANJA_C, NARANJA,
         size=9.6, bold=True, color=NARANJA, lw=1.2)
    # 2. Probar
    x = xs[1] + 0.12
    columna(1, "2", "PROBAR", f"02/02 a 29/04/2026. La misma fórmula,\ncon los datos de cada fila (k = {k}).")
    for j, (e, dia, p, s) in enumerate(test[:6]):
        y = 3.42 - j * 0.32
        caja(x, y, 1.0, 0.26, f"{e} {dia}", AZUL_C, "#9DB4D3", size=8.6)
        flecha(x + 1.02, y + 0.13, x + 1.18, y + 0.13)
        caja(x + 1.2, y, 0.62, 0.26, "fórmula", NARANJA_C, NARANJA, size=8.4, color=NARANJA)
        flecha(x + 1.84, y + 0.13, x + 2.0, y + 0.13)
        caja(x + 2.02, y, cw - 0.24 - 2.02, 0.26, coma(p), "white", "#C9CED6", size=8.8, bold=True)
    texto(x + (cw - 0.24) / 2, 1.62, f"… {filas_te} filas = 17 empresas × {ruedas_te} ruedas", size=8.4, color=GRIS, ha="center")
    texto(x, 3.98, "Empresa y día", size=7.8, color=GRIS, bold=True)
    texto(x + cw - 0.24, 3.98, "Probabilidad\nde subir", size=7.8, color=GRIS, bold=True, ha="right")
    caja(x, 0.42, cw - 0.24, 0.68, "Cada fila tiene su propia\nprobabilidad. No se promedia nada.", GRIS_C, GRIS,
         size=9.2, bold=True, lw=1.1)
    # 3. La nota de hoy
    x = xs[2] + 0.12; w = cw - 0.24
    columna(2, "3", "LA NOTA DE HOY", "Todas las filas juntas, ordenadas por\nprobabilidad, mezclando empresas.")
    lista_ordenada(x, 3.72, test, w)
    b, t = pares(test)
    texto(x, 1.78, f"¿Las verdes (subieron) quedan arriba de\nlas rojas? Hay {t} pares verde–roja;\nen {b}, la verde está arriba.",
          size=8.4, color=GRIS)
    caja(x, 0.99, w, 0.3, f"AUC = {b} ÷ {t} = {coma(auc(test), 3)}", NARANJA_C, NARANJA, size=10, bold=True,
         color=NARANJA, lw=1.2)
    texto(x + w / 2, 0.92, f"Real, {filas_te} filas (sin → con noticias):\n"
          f"logística {D['np.m.logistica.A.auc@3']} → {D['np.m.logistica.B.auc@3']}\n"
          f"random forest {D['np.m.random_forest.A.auc@3']} → {D['np.m.random_forest.B.auc@3']}", size=8.2,
          color=TINTA, ha="center")
    # 4. Nota por empresa
    x = xs[3] + 0.12; w = cw - 0.24
    columna(3, "4", "NOTA POR EMPRESA", "Mismas probabilidades, una nota con\nlas filas de cada empresa (ver A2).")
    texto(x, 3.98, "Solo Galicia", size=8.8, bold=True)
    lista_ordenada(x, 3.5, gal, w)
    b, t = pares(gal)
    texto(x + w / 2, 2.4, f"AUC Galicia = {coma(auc(gal), 3)}  ({b} de {t} pares)", size=9, color=NARANJA, bold=True, ha="center")
    texto(x, 2.12, "Solo Aluar", size=8.8, bold=True)
    lista_ordenada(x, 1.64, alu, w)
    b, t = pares(alu)
    texto(x + w / 2, 0.54, f"AUC Aluar = {coma(auc(alu), 3)}  ({b} de {t} pares)", size=9, color=NARANJA, bold=True, ha="center")
    texto(0.02, 0.2, f"Las filas de ejemplo tienen números INVENTADOS, para explicar. Son reales los totales ({filas_ent} y "
          f"{filas_te} filas) y los AUC de las {filas_te} filas. Otra opción, distinta de la 4: entrenar una fórmula por empresa.",
          size=8.4, color=ROJO, va="center")
    fig.savefig(SALIDAS / "como_funciona_el_modelo.png", dpi=250, transparent=True)
    plt.close(fig)


# ── Anexo A2: ΔAUC por empresa, con los dos algoritmos ───────────────────
CORTO = {"Grupo Financiero Galicia": "Galicia", "IRSA Inversiones y Representaciones": "IRSA",
         "Bolsas y Mercados Argentinos": "BYMA", "BBVA Banco Francés": "BBVA", "Transportadora de Gas del Sur": "TGS",
         "YPF SA": "YPF", "Ternium Argentina": "Ternium"}
ALGS = {"logistica": "Regresión logística", "random_forest": "Random forest"}
num = lambda s: float(s.replace("+", "").replace("−", "-").replace(",", "."))   # noqa: E731


def por_empresa(dk):
    direccion = "noticias → precio" if dk == "np" else "precio → sentimiento"
    todo = pd.read_csv(RAIZ / "5_evaluacion" / "anexo" / "salidas" / "por_empresa.csv")
    todo = todo[todo["direccion"] == direccion]
    orden = todo[todo["algoritmo"] == "logistica"]["ticker"].tolist()[::-1]
    emp = todo.drop_duplicates("ticker").set_index("ticker")["empresa"]
    fig, axs = plt.subplots(1, 2, figsize=(W, H), sharey=True, gridspec_kw={"wspace": 0.08})
    for ax, (alg, titulo) in zip(axs, ALGS.items()):
        o = todo[todo["algoritmo"] == alg].set_index("ticker").loc[orden].reset_index()
        for i, x in o.iterrows():
            ax.plot([x["ic95_inf"], x["ic95_sup"]], [i, i], color=AZUL, lw=1.6, alpha=0.8, solid_capstyle="round")
            ax.plot(x["delta_auc"], i, "o", color=AZUL, ms=5)
        juntas = D[f"{dk}.d.{alg}.delta_auc@s3"]
        ax.axvline(0, color=GRIS, lw=1)
        ax.axvline(num(juntas), color=AZUL, lw=1.1, ls="--")
        ax.text(num(juntas), len(o) - 0.35, f"  las 17 juntas: {juntas}", color=AZUL, fontsize=8.3, va="bottom")
        ax.text(0, 1.085, titulo, transform=ax.transAxes, fontsize=11.5, fontweight="bold", color=AZUL, va="bottom")
        if dk == "np":
            sub = (f"Intervalo entero sobre 0 en {D[f'pemp.np_{alg}_aportan']} de {D['pemp.empresas']} · "
                   f"ΔAUC promedio {D[f'pemp.np_{alg}_delta_auc_promedio@s3']}")
            ax.set_xlim(-0.2, 0.22)
            formato = "{:+.2f}"
            etiqueta = "ΔAUC (con noticias − sin noticias), con su intervalo del 95 %"
        else:
            sub = (f"ΔAUC positivo en {D[f'pemp.ps_{alg}_delta_positivo']} de {D['pemp.empresas']} · "
                   f"promedio {D[f'pemp.ps_{alg}_delta_auc_promedio@s3']}")
            ax.set_xlim(-0.5, 0.65)
            formato = "{:+.1f}"
            etiqueta = "ΔAUC (con mercado − sin mercado), con su intervalo del 95 %"
        ax.text(0, 1.035, sub, transform=ax.transAxes, fontsize=9, color=GRIS, va="bottom")
        ax.set_ylim(-0.6, len(o) + 0.5)
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
            lambda v, _, f=formato: f.format(v).replace(".", ",").replace("-", "−") if abs(v) > 1e-9 else "0"))
        ax.tick_params(axis="x", labelsize=8.5, colors=GRIS)
        ax.set_xlabel(etiqueta, fontsize=8.6, color=GRIS)
        ax.grid(axis="x", color="#E5E7EB", lw=0.8); ax.set_axisbelow(True)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axs[0].set_yticks(range(len(orden)), [f"{CORTO.get(emp[t], emp[t])} ({t.replace('.BA', '')})" for t in orden],
                      fontsize=8.5, color=TINTA)
    fig.subplots_adjust(left=0.135, right=0.99, top=0.85, bottom=0.11)
    fig.savefig(SALIDAS / f"por_empresa_{dk}.png", dpi=250, transparent=True)
    plt.close(fig)


como_funciona()
por_empresa("np")
por_empresa("ps")
print("figuras:", ", ".join(sorted(p.name for p in SALIDAS.glob("*.png"))))
