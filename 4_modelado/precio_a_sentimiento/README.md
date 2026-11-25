# precio_a_sentimiento

¿El mercado ayuda a predecir el sentimiento de las noticias de la rueda siguiente?

**Fase de CRISP-DM:** 4, modelado. El diseño está en `../README.md`.

- **Recibe:** `3_preparacion_de_los_datos/dataset_unificado/salidas/dataset_mercado.csv`.
- **Unidad:** una rueda.
- **Objetivo (D9):** 1 si el sentimiento inesperado de la rueda siguiente es mayor que 0.
- **Modelo A:** sentimiento inesperado de las últimas k ruedas (k variables).
- **Modelo B:** A más el retorno del Merval y el VIX de las últimas k ruedas (3k variables).
- **k:** de 1 a 10, elegido por validación temporal junto con los hiperparámetros (`salidas/validacion_por_k.csv`).
- **Datos:**
  - entrenamiento: 156 ruedas (del 13/06/2025 al 30/01/2026);
  - test: 58 ruedas (del 02/02/2026 al 29/04/2026).
- **Entrega:** lo mismo que `noticias_a_precio/`.
- **Script:** `python precio_a_sentimiento.py`
- **Estado:** ✅ 6/6 controles.

## Resultado (test)

| | AUC | Balanced accuracy | F1 |
|---|---|---|---|
| | k | AUC | Balanced accuracy | F1 |
|---|---|---|---|---|
| Línea base (siempre "> habitual") | — | 0,500 | 0,500 | 0,532 |
| Logística A | 1 | 0,526 | 0,459 | 0,479 |
| **Logística B** | 1 | **0,656** | **0,644** | 0,526 |
| Random forest A | 1 | 0,550 | 0,495 | 0,408 |
| **Random forest B** | 3 | **0,677** | **0,633** | 0,500 |

**ΔAUC (B − A):**
- Logística: **+0,130**, con IC 95 % [+0,036; +0,255] y p = 0,0065.
- Random forest: **+0,127**, con IC 95 % [+0,006; +0,296] y p = 0,0205.

**El mercado sí mejora la predicción del sentimiento de las noticias.** La validación eligió k = 1 en la regresión logística: alcanza con el dato de hoy. La variable que más pesa en el modelo B es el retorno del Merval de hoy (coeficiente estandarizado 0,81), seguida por el sentimiento inesperado de hoy (0,40) y el VIX de hoy (0,32). Coincide con lo que encontró Granger: los medios siguen al mercado.

**Cuidado:** el test tiene solo 58 ruedas, por eso el intervalo es ancho. Además, abril de 2026, que no tiene iProfesional, queda dentro del test. Las dos cosas se revisan en el anexo.
