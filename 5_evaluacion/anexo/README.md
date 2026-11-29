# anexo

Pruebas de robustez del modelo predictivo y verificación clásica con VAR y Granger.

**Fase de CRISP-DM:** 5, evaluación.

| Script | Qué hace |
|---|---|
| `robustez.py` | Repite la comparación A contra B en las dos direcciones, **cambiando una sola decisión por vez** (9 variantes). En cada variante, k y los hiperparámetros se vuelven a elegir por validación |
| `sensibilidad_k.py` | Fija k de 1 a 10 y, para cada uno, compara A y B con ese mismo k en el test. Sirve para ver si la conclusión depende de k, **no para elegir k** |
| `var_granger.py` | VAR y Granger con las variables del modelo, a nivel mercado y para las 17 empresas |
| `por_empresa.py` | En las dos direcciones, la nota (AUC) del modelo principal calculada con las filas de cada empresa por separado. No reentrena nada: usa las probabilidades guardadas del test |
| `precio_a_sentimiento_mercado.py` | La versión anterior de precio → sentimiento, que predice el sentimiento del mercado con una fila por rueda. Fue la principal hasta el cuarto cambio (28/11/2026, `4_modelado/README.md`) |

Precio → sentimiento es, en todos los scripts menos el último, la versión por empresa. `sensibilidad_k.py` y `robustez.py` aceptan `--solo-ps`: rehacen solo esa dirección y conservan las filas de noticias → precio que ya están en `salidas/`.

- **Recibe:** `3_preparacion_de_los_datos/dataset_unificado/salidas/` y los precios completos, que hacen falta para recalcular el volumen anormal con otras ventanas.
- **Entrega:**
  - `salidas/robustez.csv` y `robustez.png`; `metricas_robustez.csv`;
  - `salidas/sensibilidad_k.csv` y `sensibilidad_k.png`; `metricas_sensibilidad_k.csv`;
  - `salidas/granger_resultados.csv`, `rezagos_var.csv`, `irf_mercado.csv` y `var_granger.png`; `metricas_var_granger.csv`;
  - `salidas/por_empresa.csv`, `por_empresa.png` (noticias → precio) y `por_empresa_ps.png` (precio → sentimiento); `metricas_por_empresa.csv`;
  - `salidas/ps_mercado/` (las mismas salidas que `4_modelado/precio_a_sentimiento/`) y `metricas_ps_mercado.csv`.

## Sensibilidad a k (A y B con el mismo k, medidos en el test)

En el informe: anexo B, tablas B.2 y B.3.

| | Noticias → precio | Precio → sentimiento (por empresa) |
|---|---|---|
| Logística: k en los que aporta | **0 de 10** (ΔAUC entre −0,027 y +0,013) | **6 de 10** (ΔAUC entre +0,044 y +0,124; positivo en los 10) |
| Random forest: k en los que aporta | **0 de 10** (ΔAUC entre −0,033 y +0,022) | **10 de 10** (ΔAUC entre +0,068 y +0,104) |

**Cómo se lee:** la dirección de la conclusión no depende de cuántas ruedas hacia atrás mire el modelo.
- **Noticias → precio:** con ningún k de 1 a 10 aportan las noticias, con ninguno de los dos algoritmos. El k que eligió la validación (10) no es el de mayor ΔAUC (k = 8, +0,013).
- **Precio → sentimiento:** con cualquier k el ΔAUC es positivo. Con el random forest el intervalo excluye el 0 en los 10. Con la regresión logística, en los k de 1 a 6; de 7 a 10, el extremo inferior queda apenas por debajo de 0 (entre −0,023 y −0,008). El k que eligió la validación (2, +0,074) no es el de mayor ΔAUC (k = 1, +0,124).

## Robustez (ΔAUC = B − A, IC 95 %, regresión logística; en cada variante, k se vuelve a elegir por validación: uno por dirección, común a A, B y los dos algoritmos)

Precio → sentimiento es la versión por empresa. En esa dirección, las ventanas de 10 y 60 ruedas cambian también el «habitual» de cada empresa (sus últimas 10 o 60 ruedas con noticia), y el ajuste por portal se aplica solo al sentimiento del mercado que entra como variable: el sentimiento de cada empresa no tiene una versión ajustada por portal.

| Variante | Noticias → precio (k) | Precio → sentimiento (k) |
|---|---|---|
| Principal (reproduce `4_modelado`) | +0,006 [−0,019; +0,051] (10) | **+0,074 [+0,019; +0,141]** (2) |
| Con régimen (filtrado) | **+0,042 [+0,003; +0,091]** (10) | **+0,076 [+0,020; +0,144]** (2) |
| Ventana de 10 ruedas | +0,004 [−0,048; +0,055] (1) | **+0,089 [+0,033; +0,144]** (2) |
| Ventana de 60 ruedas | **+0,046 [+0,002; +0,098]** (10) | +0,078 [−0,002; +0,157] (7) |
| Test desde 01/01/2026 (79 ruedas) | +0,006 [−0,031; +0,040] (10) | +0,027 [−0,032; +0,086] (2) |
| Test desde 01/03/2026 (40 ruedas) | +0,020 [−0,034; +0,073] (10) | **+0,137 [+0,056; +0,180]** (2) |
| Sin días electorales | +0,006 [−0,024; +0,056] (10) | **+0,093 [+0,033; +0,166]** (2) |
| Sin abril de 2026 (39 ruedas) | +0,003 [−0,024; +0,072] (10) | +0,084 [−0,003; +0,146] (2) |
| Sentimiento ajustado por portal | +0,002 [−0,022; +0,047] (10) | **+0,068 [+0,013; +0,130]** (2) |

**Cómo se lee:**
- **Noticias → precio:**
  - con la regresión logística, el intervalo queda entero por encima de 0 en **2 de 9** variantes, por muy poco (extremo inferior +0,003 y +0,002): con el régimen y con la ventana de 60 ruedas;
  - con el random forest, en **0 de 9**;
  - en las otras 7, el intervalo incluye el 0. En la principal, +0,006.
- **Precio → sentimiento:**
  - el ΔAUC es **positivo en las 9 variantes**: entre +0,027 y +0,137 con la regresión logística;
  - el intervalo excluye el 0 en **6 de 9** con la regresión logística y en **8 de 9** con el random forest;
  - **dónde no alcanza con la logística:**
    - **test desde el 01/01/2026:** el ΔAUC baja a +0,027. Con el random forest sí alcanza (+0,070 [+0,010; +0,124]);
    - **sin abril de 2026:** el ΔAUC es del mismo tamaño que el principal (+0,084), pero con 39 ruedas de test el intervalo toca el 0 por poco (−0,003). Con el random forest sí alcanza;
    - **ventana de 60 ruedas:** el ΔAUC también es del mismo tamaño (+0,078), pero se pierden las primeras 60 ruedas con noticia de cada empresa, quedan 1.210 filas para entrenar y el extremo inferior queda en −0,002. Con el random forest tampoco alcanza.
  - **El ajuste por portal no lo cambia:** +0,068 [+0,013; +0,130].
  - **La versión del mercado** (la anterior; sus variantes quedan en el historial de git) alcanzaba en 4 de 9: no alcanzaba con las ventanas de 10 y 60, el test desde el 01/03, sin abril ni con el ajuste por portal, que la achicaba a +0,110 [−0,013; +0,255].

## Noticias → precio, empresa por empresa

El modelo es uno solo por algoritmo, entrenado con las 17 empresas juntas, y su nota en el test es un AUC con las 986 filas. Acá se calcula esa misma nota con las 58 ruedas de test de cada empresa, para el modelo A (solo mercado) y el B (mercado + noticias), con la regresión logística y con el random forest.

- **No se reentrena nada:** se usan las probabilidades de `4_modelado/noticias_a_precio/salidas/predicciones_test.csv`.
- **La empresa de cada fila:** ese archivo no la trae. El script la reconstruye con los mismos pasos de `noticias_a_precio.py` y verifica, fila por fila, que la rueda y el resultado coincidan. También verifica que, con las 986 filas juntas, salgan los mismos AUC del modelo principal.
- **El intervalo:** es el mismo bootstrap del modelo principal (bloques de 5 ruedas, 2.000 repeticiones, semilla 42), aplicado a las ruedas de cada empresa.
- **Es descriptivo:** el criterio de la hipótesis se decide con las 17 juntas. Con 17 intervalos por algoritmo, que alguno quede entero de un lado del 0 puede ser azar.

### Regresión logística

| Empresa | Sector | Subió | AUC A | AUC B | ΔAUC [IC 95 %] |
|---|---|---|---|---|---|
| LOMA · Loma Negra | Materiales | 50 % | 0,603 | 0,655 | +0,052 [−0,032; +0,198] |
| METR · MetroGas | Utilities | 45 % | 0,377 | 0,427 | +0,049 [−0,005; +0,114] |
| SUPV · Supervielle | Financiero | 47 % | 0,619 | 0,663 | +0,044 [−0,026; +0,098] |
| TRAN · Transener | Utilities | 55 % | 0,374 | 0,417 | +0,043 [−0,049; +0,118] |
| GGAL · Grupo Financiero Galicia | Financiero | 40 % | 0,478 | 0,514 | +0,036 [−0,032; +0,132] |
| EDN · Edenor | Utilities | 40 % | 0,453 | 0,488 | +0,035 [−0,025; +0,132] |
| IRSA · IRSA Inversiones y Representaciones | Real Estate | 41 % | 0,576 | 0,609 | +0,033 [−0,022; +0,108] |
| BYMA · Bolsas y Mercados Argentinos | Financiero | 43 % | 0,578 | 0,599 | +0,021 [−0,053; +0,183] |
| BBAR · BBVA Banco Francés | Financiero | 48 % | 0,667 | 0,674 | +0,007 [−0,032; +0,097] |
| CEPU · Central Puerto | Utilities | 41 % | 0,488 | 0,491 | +0,004 [−0,061; +0,094] |
| PAMP · Pampa Energía | Utilities | 50 % | 0,422 | 0,410 | −0,012 [−0,058; +0,106] |
| BMA · Banco Macro | Financiero | 43 % | 0,665 | 0,651 | −0,015 [−0,077; +0,078] |
| TXAR · Ternium Argentina | Materiales | 45 % | 0,469 | 0,435 | −0,034 [−0,096; +0,088] |
| CRES · Cresud | Conglomerado | 47 % | 0,572 | 0,536 | −0,036 [−0,105; +0,071] |
| TGSU2 · Transportadora de Gas del Sur | Energía | 48 % | 0,506 | 0,465 | −0,040 [−0,102; +0,042] |
| ALUA · Aluar | Materiales | 52 % | 0,586 | 0,532 | −0,054 [−0,176; +0,088] |
| YPFD · YPF SA | Energía | 55 % | 0,512 | 0,446 | −0,066 [−0,145; +0,018] |

**Cómo se lee:**
- **En ninguna empresa las noticias mejoran la predicción de forma clara:** el intervalo incluye el 0 en las 17. El ΔAUC es positivo en 10 y negativo en 7, va de −0,066 (YPF) a +0,052 (Loma Negra), y su promedio es +0,004, casi igual al de las 17 juntas (+0,006).
- **Con 58 ruedas, la nota de una empresa es poco precisa:** los intervalos miden 0,168 en promedio, más del doble que el de las 17 juntas.
- **La fórmula común no predice igual de bien a todas:** el AUC del modelo B promedia 0,620 en las 5 financieras y 0,447 en las 5 de servicios públicos. En 8 de las 17 queda por debajo de 0,5 (METR, TRAN, EDN, CEPU, PAMP, TXAR, TGSU2 e YPFD). Con 58 ruedas por empresa, es una observación y no un resultado.

### Random forest

| Empresa | Sector | Subió | AUC A | AUC B | ΔAUC [IC 95 %] |
|---|---|---|---|---|---|
| IRSA · IRSA Inversiones y Representaciones | Real Estate | 41 % | 0,653 | 0,679 | +0,026 [−0,049; +0,119] |
| LOMA · Loma Negra | Materiales | 50 % | 0,636 | 0,659 | +0,023 [−0,051; +0,099] |
| BYMA · Bolsas y Mercados Argentinos | Financiero | 43 % | 0,581 | 0,600 | +0,019 [−0,059; +0,102] |
| TRAN · Transener | Utilities | 55 % | 0,501 | 0,494 | −0,007 [−0,104; +0,066] |
| TXAR · Ternium Argentina | Materiales | 45 % | 0,480 | 0,466 | −0,013 [−0,083; +0,092] |
| GGAL · Grupo Financiero Galicia | Financiero | 40 % | 0,512 | 0,496 | −0,016 [−0,112; +0,115] |
| SUPV · Supervielle | Financiero | 47 % | 0,675 | 0,655 | −0,020 [−0,114; +0,097] |
| BMA · Banco Macro | Financiero | 43 % | 0,633 | 0,608 | −0,024 [−0,087; +0,062] |
| BBAR · BBVA Banco Francés | Financiero | 48 % | 0,688 | 0,654 | −0,035 [−0,107; +0,059] |
| TGSU2 · Transportadora de Gas del Sur | Energía | 48 % | 0,523 | 0,486 | −0,037 [−0,096; +0,039] |
| CRES · Cresud | Conglomerado | 47 % | 0,608 | 0,570 | −0,038 [−0,101; +0,054] |
| EDN · Edenor | Utilities | 40 % | 0,578 | 0,535 | −0,042 [−0,133; +0,051] |
| METR · MetroGas | Utilities | 45 % | 0,541 | 0,496 | −0,044 [−0,138; +0,044] |
| PAMP · Pampa Energía | Utilities | 50 % | 0,509 | 0,464 | −0,045 [−0,118; +0,039] |
| CEPU · Central Puerto | Utilities | 41 % | 0,645 | 0,586 | −0,059 [−0,138; +0,028] |
| ALUA · Aluar | Materiales | 52 % | 0,544 | 0,485 | −0,060 [−0,138; +0,036] |
| YPFD · YPF SA | Energía | 55 % | 0,555 | 0,482 | −0,073 [−0,146; −0,006] |

**Cómo se lee:**
- **Tampoco hay ninguna empresa en que las noticias mejoren la predicción de forma clara:** el intervalo incluye el 0 o queda por debajo en las 17. El ΔAUC es positivo en 3 (IRSA, Loma Negra y BYMA) y negativo en 14, va de −0,073 (YPF) a +0,026 (IRSA), y su promedio es −0,026, cerca del de las 17 juntas (−0,029).
- **En YPF el intervalo queda entero por debajo de 0** (−0,073 [−0,146; −0,006]): ahí, agregar las noticias empeora la predicción. Con 17 intervalos, puede ser azar.
- **Los dos algoritmos coinciden a medias:** el ΔAUC tiene el mismo signo en 10 de las 17 empresas, y es positivo con los dos en 3 (BYMA, IRSA y Loma Negra).

## Precio → sentimiento, empresa por empresa

Lo mismo que en noticias → precio, con las ruedas de test en que cada empresa tiene noticias al día siguiente (entre 19 y 58). Las predicciones ya traen la empresa de cada fila. En negrita, los intervalos enteros por encima de 0.

| Empresa | Ruedas | AUC A (logística) | AUC B (logística) | ΔAUC logística [IC 95 %] | ΔAUC random forest [IC 95 %] |
|---|---|---|---|---|---|
| CRES · Cresud | 37 | 0,311 | 0,651 | **+0,340 [+0,202; +0,609]** | **+0,365 [+0,227; +0,545]** |
| EDN · Edenor | 55 | 0,495 | 0,754 | **+0,259 [+0,077; +0,440]** | **+0,187 [+0,001; +0,410]** |
| BMA · Banco Macro | 37 | 0,482 | 0,688 | +0,206 [−0,173; +0,413] | +0,203 [−0,027; +0,437] |
| TGSU2 · Transportadora de Gas del Sur | 46 | 0,435 | 0,606 | +0,172 [−0,040; +0,385] | +0,181 [−0,013; +0,405] |
| BBAR · BBVA Banco Francés | 53 | 0,520 | 0,674 | +0,154 [−0,043; +0,358] | **+0,209 [+0,025; +0,400]** |
| CEPU · Central Puerto | 45 | 0,545 | 0,667 | +0,121 [−0,103; +0,335] | +0,082 [−0,119; +0,350] |
| METR · MetroGas | 26 | 0,500 | 0,595 | **+0,095 [+0,006; +0,386]** | **+0,238 [+0,083; +0,517]** |
| TXAR · Ternium Argentina | 19 | 0,462 | 0,551 | +0,090 [−0,122; +0,312] | +0,295 [−0,045; +0,619] |
| LOMA · Loma Negra | 39 | 0,532 | 0,616 | +0,084 [−0,163; +0,310] | +0,155 [−0,149; +0,397] |
| BYMA · Bolsas y Mercados Argentinos | 26 | 0,306 | 0,381 | +0,075 [−0,174; +0,383] | +0,113 [−0,098; +0,361] |
| GGAL · Grupo Financiero Galicia | 38 | 0,468 | 0,541 | +0,073 [−0,173; +0,381] | +0,109 [−0,119; +0,420] |
| SUPV · Supervielle | 51 | 0,603 | 0,662 | +0,058 [−0,113; +0,248] | +0,146 [−0,037; +0,364] |
| YPFD · YPF SA | 58 | 0,515 | 0,478 | −0,037 [−0,147; +0,159] | −0,148 [−0,298; +0,014] |
| TRAN · Transener | 28 | 0,566 | 0,520 | −0,046 [−0,359; +0,241] | −0,107 [−0,323; +0,118] |
| IRSA · IRSA Inversiones y Representaciones | 50 | 0,667 | 0,600 | −0,067 [−0,360; +0,102] | −0,075 [−0,377; +0,109] |
| PAMP · Pampa Energía | 40 | 0,427 | 0,349 | −0,078 [−0,302; +0,136] | −0,115 [−0,352; +0,145] |
| ALUA · Aluar | 24 | 0,510 | 0,357 | −0,154 [−0,476; −0,042] | −0,077 [−0,371; +0,164] |

**Cómo se lee:**
- **El efecto está repartido:** el ΔAUC es positivo en 12 de 17 empresas con los dos algoritmos. Su promedio es +0,079 con la logística (las 17 juntas: +0,074) y +0,104 con el random forest (+0,094).
- **No lo explican las empresas con más noticias:** en YPF, la de más cobertura, es negativo con los dos.
- **Los dos algoritmos coinciden:** el mismo signo en las 17 empresas. El intervalo queda entero por encima de 0 con los dos en 3 (Cresud, Edenor y MetroGas); con la logística, entero por debajo en 1 (Aluar).
- **Con pocas filas, los intervalos son muy anchos:** 0,448 en promedio con la logística.

## Precio → sentimiento del mercado (la versión anterior)

`precio_a_sentimiento_mercado.py` es el script que fue la versión principal hasta el cuarto cambio, sin cambios en el modelo: una fila por rueda (156 de entrenamiento y 58 de test), A = sentimiento inesperado del mercado, B = A + retorno del Merval y VIX. Reproduce exactamente sus resultados anteriores.

- k = 1; ΔAUC logística **+0,130 [+0,036; +0,255]**; random forest +0,106 [+0,002; +0,247].
- Dice lo mismo que la versión por empresa: el mercado anticipa el sentimiento. Lo que más pesa es el retorno del Merval de hoy.

## Verificación clásica (VAR y Granger, 224 ruedas)

| Prueba | Mercado | Empresas con p < 0,05 (de 17) |
|---|---|---|
| Sentimiento inesperado → retorno | p = 0,37 | 0 |
| **Retorno → sentimiento inesperado** | **p = 0,000003** | **14**, todas con efecto positivo |
| Sentimiento propio → retorno | — | 1 |
| **Retorno → sentimiento propio** | — | **14**, todas con efecto positivo |

Por azar se esperaría menos de 1 empresa de 17. En el impulso-respuesta, una suba del Merval hace subir el sentimiento de la rueda siguiente (+1,8 puntos, banda de +1,1 a +2,6). **Los dos métodos, el predictivo y el clásico, dicen lo mismo.**

**Estado:** ✅ la variante principal reproduce `4_modelado`, y los 18 VAR son estables.
