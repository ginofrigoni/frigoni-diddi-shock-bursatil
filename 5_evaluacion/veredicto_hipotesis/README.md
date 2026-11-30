# veredicto_hipotesis

Aplica el criterio de aceptación de H1, fijado antes de ver los resultados, a los resultados de las otras carpetas. No calcula nada nuevo.

**Fase de CRISP-DM:** 5, evaluación (los resultados contra el criterio de éxito).

- **H1:** es posible construir una metodología de ciencia de datos que mida el sentimiento de las noticias económicas argentinas y lo relacione con el comportamiento de las acciones de BYMA.
- **H0:** no es posible desarrollar una metodología de ciencia de datos que permita medir el sentimiento de las noticias económicas argentinas y establecer una relación predictiva significativa con el comportamiento de las acciones de BYMA.

| Parte del criterio | Resultado | ¿Cumple? |
|---|---|---|
| 1. FinBETO supera a la referencia | F1 macro 0,697 contra 0,542 (+15,5 puntos) | ✅ |
| 2a. Noticias → precio | ΔAUC +0,006 [−0,019; +0,051] (k = 10) | ❌ |
| 2b. Precio → sentimiento (por empresa) | ΔAUC **+0,074 [+0,019; +0,141]** (k = 2) | ✅ |
| 2. Al menos una dirección | precio → sentimiento | ✅ |
| **Veredicto** | **Se rechaza H0: se acepta H1** | |

El criterio usa la regresión logística. Con random forest: noticias → precio −0,029 [−0,066; +0,024]; precio → sentimiento +0,094 [+0,034; +0,161].

Precio → sentimiento es la versión por empresa desde el cuarto cambio (28/11/2026, decidido antes de correrla; `4_modelado/README.md`). La versión del mercado, que fue la principal hasta entonces, también cumplía: +0,130 [+0,036; +0,255] (anexo).

**Contexto para la discusión:**
- **Precio → sentimiento:**
  - el ΔAUC es positivo en las 8 variantes de robustez, y su intervalo excluye el 0 en 5 de 8 con la regresión logística y en 7 de 8 con el random forest (`salidas/veredicto.csv` cuenta las 9 filas, con la principal incluida);
  - empresa por empresa, es positivo en 12 de 17.
- **Noticias → precio:**
  - en la robustez, con la regresión logística, el intervalo queda entero por encima de 0 en 2 de 8 variantes, por muy poco; con el random forest, en ninguna;
  - empresa por empresa, en ninguna.

**Lectura para el informe:** la metodología **mide** el sentimiento de la prensa económica mejor que un modelo genérico, y lo **relaciona** con el mercado. La relación va del mercado hacia las noticias: **los medios siguen al mercado; no lo anticipan.**

- **Script:** `python veredicto.py`
- **Entrega:** `salidas/veredicto.csv` y `metricas.csv`.
