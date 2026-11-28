# noticias_a_precio

¿Las noticias ayudan a predecir si la acción sube en la rueda siguiente?

**Fase de CRISP-DM:** 4, modelado. El diseño está en `../README.md`.

- **Recibe:** `3_preparacion_de_los_datos/dataset_unificado/salidas/dataset_panel.csv`.
- **Unidad:** una acción en una rueda (17 empresas).
- **Objetivo:** 1 si el retorno de la rueda siguiente es mayor que 0.
- **Modelo A:** retorno de la acción, volumen anormal y VIX de las últimas k ruedas (3k variables).
- **Modelo B:** A más sentimiento inesperado, sentimiento propio y hubo_noticia de las últimas k ruedas (6k variables).
- **k:** de 1 a 10, uno solo para A, B y los dos algoritmos, elegido por validación temporal (`salidas/validacion_por_k.csv`). Quedó **k = 10**.
- **Datos:**
  - entrenamiento: 2.652 filas (156 ruedas, del 13/06/2025 al 30/01/2026);
  - test: 986 filas (58 ruedas, del 02/02/2026 al 29/04/2026).
- **Entrega:** `salidas/metricas_test.csv`, `delta_auc.csv`, `hiperparametros.csv`, `importancias.csv`, `validacion_por_k.csv`, `predicciones_test.csv`, `verificaciones.csv` y `noticias_a_precio.png`; `metricas.csv`.
- **Script:** `python noticias_a_precio.py`
- **Estado:** ✅ 7/7 controles.

## Resultado (test)

| | AUC | Balanced accuracy | F1 |
|---|---|---|---|
| Línea base (siempre "no sube") | 0,500 | 0,500 | 0,000 |
| Logística A | 0,527 | 0,517 | 0,471 |
| Logística B | 0,540 | 0,533 | 0,499 |
| Random forest A | 0,575 | 0,562 | 0,552 |
| Random forest B | 0,550 | 0,533 | 0,517 |

**ΔAUC (B − A), con k = 10:**
- Logística: +0,013, con IC 95 % [−0,021; +0,073].
- Random forest: −0,024, con IC 95 % [−0,081; +0,058].

**Las noticias no mejoran la predicción del precio.** Los dos modelos quedan apenas por encima del azar. En la validación, todos los k dan un AUC promedio entre 0,51 y 0,54, así que el k elegido es casi indistinto: no hay una cantidad de días que funcione claramente mejor. La regresión logística eligió el freno más fuerte (C = 0,001) en A y en B, es decir, pesos casi en 0.
