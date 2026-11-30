# dataset_unificado

Junta mercado y noticias en las tablas que usan los modelos.

**Fase de CRISP-DM:** 3, preparación de los datos (integrar datos).

- `salidas/dataset_panel.csv`: **17 empresas × 244 ruedas = 4.148 filas**.
  - Mercado: retorno, ret_merval, vol_anormal y vix_arg.
  - Noticias: sentimiento_inesperado, sentimiento_propio y hubo_noticia.
  - Objetivo de precio → sentimiento: **sentimiento_inesperado_empresa** (nueva, 28/11/2026). Es el sentimiento de las noticias de la empresa menos su «habitual», el promedio de sus últimas 20 ruedas con noticia, sin contar la de hoy. Queda vacía sin noticia y en las primeras 20 ruedas con noticia de cada empresa. Hay 2.579 valores, de las 2.919 combinaciones con noticia: 1.894 en el entrenamiento y 685 en el test. El 49,1 % es positivo.
  - Marcas: periodo (entrenamiento o test), dia_electoral, eco_electoral, abril_2026 y regimen (solo para el anexo).
- `salidas/dataset_mercado.csv`: una fila por rueda (244). Es para la versión del mercado de precio → sentimiento, que quedó en el anexo.
- `salidas/inesperado_por_empresa.csv`: por empresa, cuántas ruedas tienen noticia y sentimiento inesperado de la empresa, en el entrenamiento y en el test. Van del 97 % de las ruedas con noticia (YPF) al 39 % (Aluar).
- `salidas/diccionario_variables.csv`, `descriptivos.csv`, `verificaciones.csv` y `panorama.png`.
- `metricas.csv`.

**Script:** `python construir_datasets.py`

**Análisis exploratorio del mercado:** `python correlacion_variables.py`. Calcula la correlación entre el tamaño del movimiento (|retorno|), el volumen anormal y el VIX, y la de cada empresa con el Merval. Sus números van en la diapositiva 17 de la presentación y en la sección 4.6 del informe.
- `salidas/correlacion_variables.csv`: la matriz de correlación (Pearson, 4.148 filas).
- `salidas/correlacion_por_empresa.csv`: las correlaciones de cada empresa.
- `metricas_correlacion.csv`: movimiento y VIX 0,22; volumen anormal y VIX −0,03; movimiento y volumen 0,33; retorno y Merval de 0,32 (ALUA) a 0,93 (GGAL).

**Estado:** ✅ 14/14 controles. Retorno, volumen anormal, VIX y hubo_noticia son idénticos a la 5.0 en las 17 empresas. Dos controles son del sentimiento inesperado de la empresa: existe solo con noticia, y su habitual usa solo las 20 ruedas con noticia anteriores (se recalcula a mano).

## Decisiones de este paso

- **Corte temporal:** el test empieza el **01/02/2026** (febrero, marzo y abril de 2026). En el dataset quedan 185 ruedas de entrenamiento y 59 de test. Los modelos usan 156 y 58: al principio se pierden las 20 ruedas del habitual y 9 más para mirar 10 ruedas hacia atrás, y la última rueda no tiene una siguiente para predecir.
- **K del sentimiento propio:** se estima **solo con las ruedas de entrenamiento**, para que el test no influya en ninguna variable. Da 8,85; con todas las ruedas, como en la 5.0, daba 10,4. Las dos versiones correlacionan 0,9996.
- **Sentimiento propio comparado con el `tono_propio` de la 5.0:** correlación 0,889. Cambia porque las etiquetas ahora tienen 3 clases.
- **Renombres (D4):**
  - `tono_propio` → `sentimiento_propio`;
  - `peso_tono_propio` → `peso_sentimiento_propio`;
  - `sent_anormal` → `sentimiento_inesperado`.
- **Columnas que salen:** clustering, atención, shocks y monto operado.
