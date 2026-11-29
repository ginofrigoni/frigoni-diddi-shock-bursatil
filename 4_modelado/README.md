# 4_modelado

Fase 4 de CRISP-DM: los modelos, el diseño de la prueba (el corte temporal) y las métricas de cada modelo.

| Subcarpeta | Pregunta |
|---|---|
| `noticias_a_precio/` | ¿Las noticias ayudan a predecir si la acción sube mañana? |
| `precio_a_sentimiento/` | ¿El mercado ayuda a predecir el sentimiento de las noticias de cada empresa mañana? |

`modelado_comun.py` tiene lo que comparten las dos: el ajuste de los modelos, las métricas y el bootstrap.

## Diseño fijado ANTES de ver resultados (22/11/2026), salvo k, el retorno del Merval y precio → sentimiento por empresa (ver abajo)

**Comparación:** en cada dirección se entrena un modelo A, sin la información del otro lado, y un modelo B, que es A más esa información. Se evalúan los dos en el mismo test.

**Variables:** son las 7 que entrega `3_preparacion_de_los_datos`: 4 de mercado y 3 de noticias. Las dos direcciones usan las mismas 7, con los papeles al revés. Están definidas una sola vez, en `modelado_comun.py` (`NP_MERCADO`, `NP_NOTICIAS`, `PS_NOTICIAS` y `PS_MERCADO_EMPRESA`), y los scripts del anexo usan las mismas listas.
- **Noticias → precio** (una fila por acción y rueda):
  - A: las 4 de mercado (retorno de la acción, retorno del Merval, volumen anormal y VIX);
  - B: A más las 3 de noticias (sentimiento inesperado, sentimiento propio y hubo noticia).
- **Precio → sentimiento** (una fila por acción y rueda, solo si la empresa tiene noticias en la rueda siguiente; desde el cuarto cambio):
  - objetivo: el sentimiento inesperado de la empresa en la rueda siguiente;
  - A: las 3 de noticias;
  - B: A más las 4 de mercado.
  - La versión anterior (una fila por rueda; A: sentimiento inesperado; B: A + retorno del Merval y VIX) quedó en el anexo, con `PS_PROPIAS` y `PS_MERCADO`.

**Algoritmos:**
- **Regresión logística (principal):** penalización L2; las variables se estandarizan con la media y el desvío del entrenamiento; C ∈ {0,001; 0,01; 0,1; 1; 10}.
- **Random forest (confirmatorio):** 500 árboles; profundidad ∈ {3, 5, 8}; mínimo de filas por hoja ∈ {20, 50, 100}; `max_features = sqrt`.
- Los hiperparámetros se eligen **solo con el entrenamiento**, por validación cruzada temporal: 5 cortes que se van extendiendo, separados por fecha, maximizando el AUC.
- **k, las ruedas hacia atrás** (cambios del 25 y el 27/11/2026, ver abajo): cada variable entra con su valor de hoy y de las k − 1 ruedas anteriores. k ∈ {1, …, 10} se elige por validación y es **uno solo por dirección**: el mismo para A y B y para los dos algoritmos, así la única diferencia entre A y B es la información del otro lado. Gana el k con el mayor AUC de validación promediado entre los cuatro modelos; si empatan, el más chico. Con ese k, cada modelo elige sus propios hiperparámetros. Todas las k se evalúan sobre las mismas filas: las que tienen completas las variables con 10 ruedas.

**Corte temporal:** entrenamiento hasta el 30/01/2026 y test desde el 01/02/2026 (febrero a abril de 2026). **El test no se usa para elegir nada:** k y los hiperparámetros salen de la validación dentro del entrenamiento.

**Métricas en el test:**
- AUC, balanced accuracy, F1 de la clase 1, accuracy y matriz de confusión, con umbral 0,5.
- **Línea base:** predecir siempre la clase más frecuente en el entrenamiento.

**Prueba de la hipótesis:** ΔAUC = AUC(B) − AUC(A), con intervalo de confianza del 95 %.
- Se calcula con un bootstrap por bloques de 5 ruedas del test: 2.000 repeticiones y semilla 42.
- Se remuestrean **ruedas** y no filas, porque las acciones de un mismo día se mueven juntas.
- Las noticias **aportan** en una dirección si el límite inferior del intervalo de la regresión logística es mayor que 0. El random forest confirma.

**Cuándo se conoce cada dato:** las variables de la rueda t se conocen al cierre de t (17:00). La regla de las 17:00 manda las notas publicadas después del cierre a la rueda siguiente, así que ninguna variable usa información posterior al cierre de t.

## Cambio de diseño: k elegido por validación (25/11/2026)

**Antes:** k estaba fijo en 5 (de t a t−4) y solo para algunas variables: los retornos de la acción en noticias → precio, y el sentimiento inesperado y el retorno del Merval en precio → sentimiento. El resto entraba solo con el dato de hoy. El 5 venía del tope de rezagos del VAR del anexo, no de una razón propia del modelo predictivo.

**Ahora:** k se elige por validación temporal dentro del entrenamiento, igual que C, y vale para todas las variables del modelo, el VIX incluido. El VIX resume las últimas 20 ruedas, pero en las elecciones de octubre de 2025 saltó 50 puntos en un día, así que sus valores de días anteriores también pueden aportar.

**Cuándo se decidió:** después de ver los resultados con k = 5. El test sigue sin usarse para elegir nada. Los resultados con k = 5 quedan en el historial de git (commit anterior a este cambio).

**Segundo cambio (27/11/2026): un solo k por dirección.** En la primera versión, cada uno de los cuatro modelos elegía su propio k, y A y B podían quedar con k distintos (por ejemplo, 4 y 10): la comparación mezclaba la información del otro lado con la cantidad de ruedas. Ahora el k es común a los cuatro modelos de cada dirección y se elige con el AUC de validación promedio. Se decidió después de ver los resultados de la primera versión (commit `6fd4b57`). La sensibilidad a k del anexo muestra que la conclusión es la misma con cualquier k de 1 a 10.

## Tercer cambio (28/11/2026): el retorno del Merval en noticias → precio

- **Antes:** el modelo A de noticias → precio usaba 3 de las 4 variables de mercado preparadas: retorno de la acción, volumen anormal y VIX. El retorno del Merval estaba en el dataset, y en la presentación figuraba entre las variables listas para el modelo, pero no entraba. Venía así del plan (`PLAN_VERSION_6.md`) sin una razón escrita.
- **Ahora:** A usa las 4 y B las 7. Es una referencia más exigente: el retorno de la acción se mueve con el del Merval (correlación de 0,76) y el sentimiento sigue al Merval, así que sin el Merval en A, parte de lo que agregan las noticias podría ser el mercado.
- **Cuándo se decidió:** después de ver los resultados sin el Merval (commit `fed91bc`). Antes de correrlo se esperaba que la conclusión no cambiara.
- **Resultado:**
  - logística: ΔAUC de +0,013 [−0,021; +0,073] pasó a +0,006 [−0,019; +0,051];
  - random forest: de −0,024 a −0,029;
  - k sigue en 10.

## Cuarto cambio (28/11/2026, decidido ANTES de correrlo): precio → sentimiento por empresa

- **Antes:** precio → sentimiento predecía el sentimiento del mercado: una fila por rueda, y solo las variables con un valor por rueda (sentimiento inesperado del mercado; B suma el retorno del Merval y el VIX). Quedaban afuera 4 de las 7 variables preparadas, entre ellas el volumen anormal.
- **Ahora:** se hace como noticias → precio, con una fila por empresa y rueda y las mismas 7 variables, con los papeles al revés:
  - **objetivo:** si el sentimiento inesperado de **esa empresa** en la rueda siguiente es > 0. El sentimiento inesperado de la empresa es el sentimiento de sus noticias menos su «habitual», que es el promedio de las últimas 20 ruedas en que tuvo noticias;
  - **solo entran las filas en que la empresa tiene noticias en la rueda siguiente:** los días sin noticias no tienen nada que predecir y no se completan con nada;
  - **A:** las 3 de noticias (sentimiento inesperado del mercado, sentimiento propio, hubo noticia);
  - **B:** A + las 4 de mercado (retorno de la acción, retorno del Merval, volumen anormal, VIX);
  - todo lo demás, igual que noticias → precio: k común elegido por validación, mismas grillas, mismo corte y mismo bootstrap.
- **Qué pasa con la hipótesis:** esta versión pasa a ser **la principal** de precio → sentimiento, y la del mercado queda en el anexo. Se decidió el 28/11/2026, **antes de correrla**, para que la elección no dependa del resultado. Es la que usa las 7 variables y la que se tenía pensada desde el principio (empresa por empresa).
- **Resultado:** k = 2; ΔAUC de la logística **+0,074 [+0,019; +0,141]** (random forest +0,094 [+0,034; +0,161]). El mercado sigue aportando, así que el veredicto no cambia. La versión del mercado daba +0,130 [+0,036; +0,255]: el efecto es más chico, pero el intervalo, más angosto.
