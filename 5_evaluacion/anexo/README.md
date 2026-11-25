# anexo

Pruebas de robustez del modelo predictivo y verificación clásica con VAR y Granger.

**Fase de CRISP-DM:** 5, evaluación.

| Script | Qué hace |
|---|---|
| `robustez.py` | Repite la comparación A contra B en las dos direcciones, **cambiando una sola decisión por vez** (9 variantes). En cada variante, k y los hiperparámetros se vuelven a elegir por validación |
| `sensibilidad_k.py` | Fija k de 1 a 10 y, para cada uno, compara A y B con ese mismo k en el test. Sirve para ver si la conclusión depende de k, **no para elegir k** |
| `var_granger.py` | VAR y Granger con las variables del modelo, a nivel mercado y para las 17 empresas |

- **Recibe:** `3_preparacion_de_los_datos/dataset_unificado/salidas/` y los precios completos, que hacen falta para recalcular el volumen anormal con otras ventanas.
- **Entrega:**
  - `salidas/robustez.csv` y `robustez.png`; `metricas_robustez.csv`;
  - `salidas/sensibilidad_k.csv` y `sensibilidad_k.png`; `metricas_sensibilidad_k.csv`;
  - `salidas/granger_resultados.csv`, `rezagos_var.csv`, `irf_mercado.csv` y `var_granger.png`; `metricas_var_granger.csv`.

## Sensibilidad a k (A y B con el mismo k, medidos en el test)

| | Noticias → precio | Precio → sentimiento |
|---|---|---|
| Logística: k en los que aporta | **0 de 10** (ΔAUC entre −0,023 y +0,013) | **10 de 10** (ΔAUC entre +0,130 y +0,190) |
| Random forest: k en los que aporta | **0 de 10** (ΔAUC entre −0,032 y +0,001) | **10 de 10** (ΔAUC entre +0,106 y +0,220) |

**Cómo se lee:** la conclusión no depende de cuántas ruedas hacia atrás mire el modelo. Con cualquier k de 1 a 10, el mercado ayuda a predecir el sentimiento y las noticias no ayudan a predecir el precio. El k que eligió la validación en la regresión logística de precio → sentimiento (k = 1) es el que da el ΔAUC más chico de los diez: el resultado principal no está inflado por la elección de k.

## Robustez (ΔAUC = B − A, IC 95 %, regresión logística; k elegido por validación en cada variante)

| Variante | Noticias → precio (k A / B) | Precio → sentimiento (k A / B) |
|---|---|---|
| Principal (reproduce `4_modelado`) | +0,006 [−0,072; +0,112] (4 / 10) | **+0,130 [+0,036; +0,255]** (1 / 1) |
| Con régimen (filtrado) | +0,007 [−0,031; +0,064] (10 / 10) | **+0,149 [+0,052; +0,273]** (1 / 1) |
| Ventana de 10 ruedas | +0,002 [−0,077; +0,096] (4 / 7) | −0,028 [−0,236; +0,163] (10 / 3) |
| Ventana de 60 ruedas | +0,025 [−0,029; +0,097] (10 / 9) | +0,043 [−0,090; +0,365] (1 / 3) |
| Test desde 01/01/2026 | +0,009 [−0,053; +0,059] (1 / 1) | +0,101 [−0,017; +0,204] (10 / 1) |
| Test desde 01/03/2026 | +0,033 [−0,063; +0,132] (1 / 10) | +0,146 [−0,066; +0,366] (5 / 4) |
| Sin días electorales | −0,012 [−0,088; +0,086] (4 / 10) | **+0,130 [+0,046; +0,261]** (2 / 2) |
| Sin abril de 2026 | +0,030 [−0,044; +0,169] (4 / 10) | +0,148 [−0,007; +0,321] (1 / 1) |
| Sentimiento ajustado por portal | +0,001 [−0,078; +0,108] (4 / 10) | +0,043 [−0,144; +0,269] (2 / 4) |

**Cómo se lee:**
- **Noticias → precio:** no aporta en **ninguna** de las 9 variantes, ni con la regresión logística ni con el random forest. Es el resultado más estable.
- **Precio → sentimiento:**
  - ΔAUC es **positivo en 8 de las 9 variantes**; la excepción es la ventana de 10 ruedas (−0,028).
  - El intervalo excluye el 0 en **3 de 9** con la regresión logística (principal, con régimen y sin días electorales) y en **5 de 9** con el random forest (principal, con régimen, los dos cortes del test y sin días electorales).
  - Con k fijo en 5, antes de este cambio, eran 6 de 9 y 5 de 9.
  - **Por qué bajó:** en cada variante k se vuelve a elegir con unas 150 ruedas de entrenamiento, y la elección es inestable. En el corte del 01/01/2026, el modelo A de la logística eligió k = 10 y el B k = 1, y el intervalo quedó en [−0,017; +0,204]; el random forest, con k = 1 en los dos, sí aporta. Además, «sin abril» y «test desde el 01/03» tienen tests de 39 y 40 ruedas, con intervalos más anchos.
  - **Lectura:** la dirección se mantiene casi siempre, pero la significancia depende del diseño. Las ventanas de 10 y 60 ruedas y el ajuste por portal no alcanzaban tampoco con k = 5.

## Verificación clásica (VAR y Granger, 224 ruedas)

| Prueba | Mercado | Empresas con p < 0,05 (de 17) |
|---|---|---|
| Sentimiento inesperado → retorno | p = 0,37 | 0 |
| **Retorno → sentimiento inesperado** | **p = 0,000003** | **14**, todas con efecto positivo |
| Sentimiento propio → retorno | — | 1 |
| **Retorno → sentimiento propio** | — | **14**, todas con efecto positivo |

Por azar se esperaría menos de 1 empresa de 17. En el impulso-respuesta, una suba del Merval hace subir el sentimiento de la rueda siguiente (+1,8 puntos, banda de +1,1 a +2,6). **Los dos métodos, el predictivo y el clásico, dicen lo mismo.**

**Estado:** ✅ la variante principal reproduce `4_modelado`, y los 18 VAR son estables.
