# noticias_a_precio

¿Las noticias ayudan a predecir si la acción sube en la rueda siguiente?

**Fase de CRISP-DM:** 4, modelado. El diseño está en `../README.md`.

- **Recibe:** `3_preparacion_de_los_datos/dataset_unificado/salidas/dataset_panel.csv`.
- **Unidad:** una acción en una rueda (17 empresas).
- **Objetivo:** 1 si el retorno de la rueda siguiente es mayor que 0.
- **Modelo A:** las 4 variables de mercado (retorno de la acción, retorno del Merval, volumen anormal y VIX) de las últimas k ruedas (4k variables).
- **Modelo B:** A más las 3 de noticias (sentimiento inesperado, sentimiento propio y hubo_noticia) de las últimas k ruedas (7k variables).
- **El retorno del Merval** se agregó el 28/11/2026; antes A tenía 3 variables (ver `../README.md`).
- **k:** de 1 a 10, uno solo para A, B y los dos algoritmos, elegido por validación temporal (`salidas/validacion_por_k.csv`). Quedó **k = 10**.
- **Datos:**
  - entrenamiento: 2.652 filas (156 ruedas, del 13/06/2025 al 30/01/2026);
  - test: 986 filas (58 ruedas, del 02/02/2026 al 29/04/2026).
- **Entrega:** `salidas/metricas_test.csv`, `delta_auc.csv`, `hiperparametros.csv`, `importancias.csv`, `validacion_por_k.csv`, `predicciones_test.csv`, `verificaciones.csv` y `noticias_a_precio.png`; `metricas.csv`.
- **Script:** `python noticias_a_precio.py`
- **Estado:** ✅ 8/8 controles.

## Resultado (test)

| | AUC | Balanced accuracy | F1 |
|---|---|---|---|
| Línea base (siempre "no sube") | 0,500 | 0,500 | 0,000 |
| Logística A | 0,527 | 0,523 | 0,475 |
| Logística B | 0,533 | 0,532 | 0,510 |
| Random forest A | 0,583 | 0,562 | 0,534 |
| Random forest B | 0,553 | 0,532 | 0,514 |

**ΔAUC (B − A), con k = 10:**
- Logística: +0,006, con IC 95 % [−0,019; +0,051].
- Random forest: −0,029, con IC 95 % [−0,066; +0,024].

**Las noticias no mejoran la predicción del precio.** Los dos modelos quedan apenas por encima del azar. En la validación, todos los k dan un AUC promedio entre 0,50 y 0,55, así que el k elegido es casi indistinto: no hay una cantidad de días que funcione claramente mejor. La regresión logística eligió el freno más fuerte (C = 0,001) en A y en B, es decir, pesos casi en 0.
