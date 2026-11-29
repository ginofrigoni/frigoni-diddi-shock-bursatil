# precio_a_sentimiento

¿El mercado ayuda a predecir el sentimiento de las noticias de cada empresa en la rueda siguiente?

**Fase de CRISP-DM:** 4, modelado. El diseño está en `../README.md`.

**Versión por empresa (cuarto cambio, 28/11/2026, decidido antes de correrla):** se hace como `noticias_a_precio/`, con una fila por empresa y rueda y las mismas 7 variables, con los papeles al revés. La versión anterior, que predecía el sentimiento del mercado con una fila por rueda, está en `5_evaluacion/anexo/precio_a_sentimiento_mercado.py`.

- **Recibe:** `3_preparacion_de_los_datos/dataset_unificado/salidas/dataset_panel.csv`.
- **Unidad:** una empresa en una rueda t, **solo si la empresa tiene noticias en t+1**: los días sin noticias no tienen nada que predecir y no se completan con nada.
- **Objetivo:** 1 si el sentimiento inesperado de **esa empresa** en t+1 es mayor que 0 (sus noticias son más positivas que su habitual, el promedio de sus últimas 20 ruedas con noticia).
- **Modelo A:** las 3 de noticias (sentimiento inesperado del mercado, sentimiento propio y hubo noticia) de las últimas k ruedas de la empresa (3k variables).
- **Modelo B:** A más las 4 de mercado (retorno de la acción, retorno del Merval, volumen anormal y VIX) (7k variables).
- **k:** de 1 a 10, uno solo para A, B y los dos algoritmos, elegido por validación temporal (`salidas/validacion_por_k.csv`). Quedó **k = 2**: hoy y ayer.
- **Datos:**
  - entrenamiento: 1.869 filas (del 13/06/2025 al 30/01/2026), entre 50 y 149 por empresa;
  - test: 672 filas (del 02/02/2026 al 29/04/2026), entre 19 y 58 por empresa.
- **Entrega:** lo mismo que `noticias_a_precio/`. `salidas/predicciones_test.csv` trae la empresa de cada fila.
- **Script:** `python precio_a_sentimiento.py`
- **Estado:** ✅ 9/9 controles (rezagos de la misma empresa, objetivo de la misma empresa en la rueda siguiente, solo filas con noticia al día siguiente, 17 empresas en entrenamiento y en test, entre otros).

## Resultado (test)

| | AUC | Balanced accuracy | F1 |
|---|---|---|---|
| Línea base (siempre "≤ habitual") | 0,500 | 0,500 | 0,000 |
| Logística A | 0,513 | 0,493 | 0,481 |
| **Logística B** | **0,588** | **0,573** | 0,525 |
| Random forest A | 0,501 | 0,505 | 0,517 |
| **Random forest B** | **0,595** | **0,566** | 0,562 |

**ΔAUC (B − A), con k = 2:**
- Logística: **+0,074**, con IC 95 % [+0,019; +0,141] y p = 0,008.
- Random forest: **+0,094**, con IC 95 % [+0,034; +0,161] y p = 0,0025.

**El mercado sí mejora la predicción del sentimiento de las noticias de cada empresa.** Solo con las noticias, el modelo A queda en el azar. La variable que más pesa en el modelo B es el **retorno de la propia acción hoy** (coeficiente estandarizado +0,66), seguida por el sentimiento inesperado del mercado de hoy (−0,20) y el volumen anormal de ayer (−0,13): si la acción sube hoy, mañana se escribe de esa empresa en un tono más positivo que el habitual. Coincide con la versión del mercado (+0,130, en el anexo) y con Granger: los medios siguen al mercado.

**Empresa por empresa** (`5_evaluacion/anexo/por_empresa.py`): con la logística, el ΔAUC es positivo en 12 de las 17 empresas, y el intervalo queda entero por encima de 0 en 3 (Cresud, Edenor y MetroGas).
