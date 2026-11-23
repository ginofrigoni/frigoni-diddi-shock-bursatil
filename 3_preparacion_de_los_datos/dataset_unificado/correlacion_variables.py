"""
Correlación entre las variables de mercado — tesis versión 6.0
Análisis exploratorio del lado bursátil (se presenta en la parte 2 de la presentación, «Los datos»).

Pregunta: cuando una acción se mueve, ¿se mueve también el mercado? Si el VIX y el Merval acompañan el
movimiento de la acción, el movimiento es del mercado; si no, es propio de la acción.

Variables (las mismas del modelo, del dataset_panel.csv: 17 empresas × 244 ruedas = 4.148 filas):
  - tamaño del movimiento = |retorno| de la acción (cuánto se movió, para arriba o para abajo);
  - retorno de la acción, con su signo;
  - volumen anormal = log(1 + volumen) − promedio de las 20 ruedas previas (0 = lo habitual);
  - VIX argentino = volatilidad del Merval en las últimas 20 ruedas, anualizada.
Correlación de Pearson sobre las filas acción-rueda. Además, por empresa, la correlación del retorno de la
acción con el retorno del Merval (cuánto sigue al mercado).

Entrada: salidas/dataset_panel.csv (construir_datasets.py)
Salidas: salidas/correlacion_variables.csv   matriz de correlación (Pearson)
         salidas/correlacion_por_empresa.csv correlaciones de cada empresa
         metricas_correlacion.csv            los números que usa la presentación

Uso:  python correlacion_variables.py
"""

import os
import sys

import pandas as pd

if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDAS = os.path.join(AQUI, "salidas")
NOMBRES = {"abs_retorno": "tamaño del movimiento (|retorno|)", "retorno": "retorno",
           "vol_anormal": "volumen anormal", "vix_arg": "VIX argentino", "ret_merval": "retorno del Merval"}


def main():
    p = pd.read_csv(os.path.join(SALIDAS, "dataset_panel.csv"))
    p["abs_retorno"] = p["retorno"].abs()
    cols = ["abs_retorno", "retorno", "vol_anormal", "vix_arg", "ret_merval"]
    assert p[cols].notna().all().all(), "hay valores faltantes"

    m = p[cols].corr().round(4)
    m.to_csv(os.path.join(SALIDAS, "correlacion_variables.csv"), encoding="utf-8")

    por_empresa = (p.groupby("ticker")
                   .apply(lambda x: pd.Series({
                       "retorno_vs_merval": x["retorno"].corr(x["ret_merval"]),
                       "movimiento_vs_vix": x["abs_retorno"].corr(x["vix_arg"]),
                       "volumen_vs_vix": x["vol_anormal"].corr(x["vix_arg"]),
                       "movimiento_vs_volumen": x["abs_retorno"].corr(x["vol_anormal"])}), include_groups=False)
                   .round(4).sort_values("retorno_vs_merval", ascending=False))
    por_empresa.index = por_empresa.index.str.replace(".BA", "", regex=False)
    por_empresa.to_csv(os.path.join(SALIDAS, "correlacion_por_empresa.csv"), encoding="utf-8")

    r = por_empresa["retorno_vs_merval"]
    filas = [
        ("filas", len(p), "17 empresas × 244 ruedas"),
        ("corr_movimiento_vix", m.loc["abs_retorno", "vix_arg"], "|retorno| y VIX"),
        ("corr_movimiento_volumen", m.loc["abs_retorno", "vol_anormal"], "|retorno| y volumen anormal"),
        ("corr_volumen_vix", m.loc["vol_anormal", "vix_arg"], "volumen anormal y VIX"),
        ("corr_retorno_vix", m.loc["retorno", "vix_arg"], "retorno con signo y VIX"),
        ("corr_retorno_merval", m.loc["retorno", "ret_merval"], "retorno de la acción y del Merval, todas las filas"),
        ("corr_merval_max", r.max(), r.idxmax()),
        ("corr_merval_min", r.min(), r.idxmin()),
        ("empresas_merval_mayor_0_8", int((r > 0.8).sum()), ", ".join(r[r > 0.8].index)),
        ("empresas_merval_menor_0_5", int((r < 0.5).sum()), ", ".join(r[r < 0.5].index)),
    ]
    met = pd.DataFrame(filas, columns=["metrica", "valor", "detalle"])
    met["valor"] = pd.Series([v if isinstance(v, int) else round(float(v), 4) for _, v, _ in filas], dtype=object)
    met.to_csv(os.path.join(AQUI, "metricas_correlacion.csv"), index=False, encoding="utf-8")

    print(m.rename(index=NOMBRES, columns=NOMBRES).round(2).to_string())
    print()
    print(por_empresa.round(2).to_string())
    print()
    print(met.to_string(index=False))


if __name__ == "__main__":
    main()
