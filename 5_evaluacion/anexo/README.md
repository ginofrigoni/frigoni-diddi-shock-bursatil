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

**Cómo se lee:** la conclusión no depende de cuántas ruedas hacia atrás mire el modelo. Con cualquier k de 1 a 10, el mercado ayuda a predecir el sentimiento y las noticias no ayudan a predecir el precio. Los k que eligió la validación no inflan el resultado:
- en precio → sentimiento, k = 1 da el ΔAUC más chico de los diez, con los dos algoritmos;
- en noticias → precio, k = 10 da el más grande con la regresión logística (+0,013), y aun así no aporta.

## Robustez (ΔAUC = B − A, IC 95 %, regresión logística; en cada variante, k se vuelve a elegir por validación: uno por dirección, común a A, B y los dos algoritmos)

| Variante | Noticias → precio (k) | Precio → sentimiento (k) |
|---|---|---|
| Principal (reproduce `4_modelado`) | +0,013 [−0,021; +0,073] (10) | **+0,130 [+0,036; +0,255]** (1) |
| Con régimen (filtrado) | +0,007 [−0,031; +0,064] (10) | **+0,149 [+0,052; +0,273]** (1) |
| Ventana de 10 ruedas | +0,002 [−0,045; +0,062] (1) | +0,027 [−0,149; +0,187] (3) |
| Ventana de 60 ruedas | +0,031 [−0,021; +0,099] (10) | +0,034 [−0,170; +0,309] (2) |
| Test desde 01/01/2026 (79 ruedas) | +0,013 [−0,034; +0,052] (10) | **+0,091 [+0,031; +0,174]** (1) |
| Test desde 01/03/2026 (40 ruedas) | +0,030 [−0,032; +0,086] (10) | +0,104 [−0,003; +0,268] (1) |
| Sin días electorales | +0,023 [−0,013; +0,081] (10) | **+0,148 [+0,054; +0,275]** (3) |
| Sin abril de 2026 (39 ruedas) | +0,003 [−0,036; +0,095] (10) | +0,148 [−0,007; +0,321] (1) |
| Sentimiento ajustado por portal | +0,008 [−0,026; +0,068] (10) | +0,110 [−0,013; +0,255] (3) |

**Cómo se lee:**
- **Noticias → precio:** no aporta en **ninguna** de las 9 variantes, ni con la regresión logística ni con el random forest. Es el resultado más estable.
- **Precio → sentimiento:**
  - ΔAUC es **positivo en las 9 variantes**: entre +0,027 y +0,149 con la regresión logística, y entre +0,019 y +0,220 con el random forest.
  - El intervalo excluye el 0 en **4 de 9** con la regresión logística (principal, con régimen, test desde el 01/01 y sin días electorales). Con el random forest, en **5 de 9**: las mismas más el test desde el 01/03.
  - **Comparación con los diseños anteriores:** con k fijo en 5 eran 6 de 9 y 5 de 9; con un k distinto para cada modelo, 3 de 9 y 5 de 9.
  - **Dónde no alcanza, y por qué:**
    - **Test desde el 01/03 y sin abril:** el ΔAUC es del mismo tamaño que el principal (+0,104 y +0,148), pero con 40 y 39 ruedas de test el intervalo toca el 0 por poco (−0,003 y −0,007). Con k = 5 alcanzaban.
    - **Ajuste por portal:** el ΔAUC baja de +0,130 a +0,110 y el intervalo toca el 0 (−0,013).
    - **Ventanas de 10 y 60 ruedas:** cambian la definición del «habitual» y, con ella, el objetivo. El efecto casi desaparece (+0,027 y +0,034). Con 60, además, quedan 116 ruedas para entrenar. Con k = 5 tampoco alcanzaban.
  - **Lectura:** la dirección se mantiene en todas las variantes. La significancia se mantiene en la mitad: se pierde cuando el test se achica a unas 40 ruedas o cuando cambia la definición del «habitual».

## Verificación clásica (VAR y Granger, 224 ruedas)

| Prueba | Mercado | Empresas con p < 0,05 (de 17) |
|---|---|---|
| Sentimiento inesperado → retorno | p = 0,37 | 0 |
| **Retorno → sentimiento inesperado** | **p = 0,000003** | **14**, todas con efecto positivo |
| Sentimiento propio → retorno | — | 1 |
| **Retorno → sentimiento propio** | — | **14**, todas con efecto positivo |

Por azar se esperaría menos de 1 empresa de 17. En el impulso-respuesta, una suba del Merval hace subir el sentimiento de la rueda siguiente (+1,8 puntos, banda de +1,1 a +2,6). **Los dos métodos, el predictivo y el clásico, dicen lo mismo.**

**Estado:** ✅ la variante principal reproduce `4_modelado`, y los 18 VAR son estables.
