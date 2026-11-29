# Auditoría de coherencia: lo que decimos contra lo que hace el código

**Fecha:** 28/11/2026.

**Por qué se hizo:** la diapositiva 24 muestra 4 variables de mercado listas para el modelo, pero noticias → precio usaba 3: faltaba el retorno del Merval. Se revisó si había otros casos así.

**Qué se revisó:**
- todas las diapositivas de la versión 6.2, con sus notas;
- los capítulos 1, 4, 5, 6 y 7 del informe;
- los READMEs de `3_preparacion_de_los_datos`, `4_modelado` y `5_evaluacion`.

Cada afirmación sobre el método se comparó con el código. Cada número de las diapositivas se buscó entre los valores que genera el código (`6_despliegue/informe/generado/`).

## Estado (28/11/2026)

- **A1 a A5:** corregidos.
  - A1: diapositiva 7 y capítulo 5, que ahora nombran los dos cambios posteriores.
  - A2: diapositiva 26.
  - A3: capítulo 4 y diapositiva 18.
  - A4: párrafo «Retorno del Merval» en el capítulo 4.
  - A5: diapositiva 22 y sus notas.
- **B:** corregido en las diapositivas 5, 6, 8, 18 (notas), 28 (notas) y 33, y en los capítulos 1, 5, 6 y 7. Queda una diferencia menor: el 44,9 % es el VIX del período de entrenamiento; en las ruedas que usa el modelo da 44,8 %.
- **C:** corregidas las diapositivas 26, 28, 29, 30, 31, 32 y 33.
- **Nuevo, F: precio → sentimiento usaba 3 de las 7 variables.** Es el mismo problema que el Merval: se preparaban 7 variables y esa dirección, con una fila por rueda, solo podía usar las que tienen un valor por rueda. Se resolvió con el cuarto cambio (`4_modelado/README.md`): precio → sentimiento por empresa, con las mismas 7 variables que noticias → precio. Se decidió antes de correrlo, junto con que sería la versión principal; la del mercado quedó en el anexo. Resultado: +0,074 [+0,019; +0,141]; el veredicto no cambia.
- **Nuevo, G: la robustez de noticias → precio con el Merval.** Con la logística, el intervalo queda entero por encima de 0 en 2 de 9 variantes, por muy poco (antes, 0 de 9). Se corrigieron los textos que decían «en ninguna»: capítulos 6 y 7, README raíz, del anexo y del veredicto, y la diapositiva 31.
- **Nuevo, E1: redondeo doble.** Los resultados se guardaban con 4 decimales, y el informe los volvía a redondear a 3. Por ejemplo, el AUC del modelo B de noticias → precio es 0,53251: el informe decía 0,532 y el README 0,533. Ahora los CSV de resultados guardan 6 decimales, y el informe, los READMEs y las diapositivas toman el mismo valor.

## 0. Ya corregido: el retorno del Merval en noticias → precio

| | Antes | Ahora |
|---|---|---|
| Modelo A | retorno, volumen anormal y VIX (3k) | **retorno de la acción, retorno del Merval, volumen anormal y VIX (4k)** |
| Modelo B | A + 3 de noticias (6k) | A + 3 de noticias (7k) |
| ΔAUC logística | +0,013 [−0,021; +0,073] | +0,006 [−0,019; +0,051] |
| ΔAUC random forest | −0,024 | −0,029 |

**Para que no vuelva a pasar:**
- las listas de variables están definidas **una sola vez**, en `4_modelado/modelado_comun.py`, y `sensibilidad_k.py` y `robustez.py` usan esas mismas listas (antes cada script tenía su copia);
- un control automático verifica que A use las 4 de mercado y B las 7.

**Cambios hechos:**
- en la diapositiva 25, el cuadro A ahora nombra el Merval;
- en el capítulo 5, la tabla de variables;
- los READMEs de `4_modelado`, con el «Tercer cambio».

**Por qué precio → sentimiento no usa las 7:** su fila es una rueda, así que solo entran variables con un valor por rueda (sentimiento inesperado, retorno del Merval y VIX). Las de cada empresa tienen 17 valores por rueda. Ahora está escrito en `4_modelado/README.md`.

## A. El método que contamos no es exactamente el que hicimos

| # | Dónde | Qué dice | Qué hace el código | Propuesta |
|---|---|---|---|---|
| A1 | Diapositiva 7 (pie) y capítulo 5 (primer párrafo) | «Todo lo que define al modelo… se fijó antes de mirar los resultados» | Hubo tres cambios **después** de ver resultados: k elegido por validación (25/11), un solo k por dirección (27/11) y el Merval en noticias → precio (28/11). Están documentados en `4_modelado/README.md`, pero la frase dice lo contrario | «Se fijó antes de ver los resultados, salvo tres cambios posteriores, documentados: cuántas ruedas mira el modelo (k) y el retorno del Merval». El criterio de H1 sí quedó igual |
| A2 | Diapositiva 26 | «5 cortes… para elegir hiperparámetros» | Con esos cortes se eligen los hiperparámetros **y k** | Agregar «y k» |
| A3 | Capítulo 4 («Por qué 20 ruedas») y diapositiva 18 (pie) | «el anexo de robustez repite todo con 10 y con 60 ruedas»; «"Último mes" = las 20 ruedas previas; se prueban 10 y 60» | La robustez cambia la ventana solo del **sentimiento inesperado y del volumen anormal**. El **VIX queda con 20**. Además, el VIX usa las últimas 20 ruedas **incluido hoy**, no «las 20 previas» | «Se prueban 10 y 60 para el sentimiento inesperado y el volumen anormal; el VIX queda con 20» |
| A4 | Capítulo 4, «Las variables del mercado» | Define retorno, volumen anormal y VIX | El **retorno del Merval** es variable de los dos modelos y figura en la diapositiva 24, pero el informe no lo define (aparece solo dentro de la fórmula del VIX) | Agregar un párrafo «Retorno del Merval» |
| A5 | Diapositiva 22 (y notas) | «Oraciones de Gemma, divididas por noticia: 80 % / 10 % / 10 %»; «con el 80 % (6.528)» | Hay un **tope por clase**. De las 10.855 oraciones se usan 8.068: todas las mixtas y hasta 2.400 de cada clase. Quedan afuera 2.787 (2.461 neutras, 325 positivas y 1 negativa). El test de 786 oraciones no tiene la proporción natural de clases. El informe lo dice (capítulo 4); la diapositiva, no | Agregar «con un tope por clase: 8.068 de las 10.855 oraciones» |

## B. Listas de variables incompletas (redacción)

Enumeran las variables sin el retorno del Merval o sin «hubo noticia». No cambian ningún resultado, pero repiten el problema de la diapositiva 24:
- **Diapositiva 6** (Objetivo 3) y **diapositiva 33** (Objetivo 3 ✓): «sentimiento inesperado, sentimiento propio, retorno, volumen anormal y VIX».
- **Informe, capítulo 1:** tabla de objetivos (Objetivo 3) y tabla de capítulos (fila 3).
- **Informe, capítulo 7:** tabla de objetivos (fila 3).
- **Diapositiva 8:** «Precios → Retorno, volumen y VIX».
- **Diapositiva 18, notas:** «Del mercado ya tenemos las tres variables», aunque la diapositiva muestra cuatro.
- **Informe, capítulo 6:** «no agrega nada a lo que ya dicen los retornos, el volumen y el VIX». Lo mismo en las notas de la diapositiva 28.
- **Informe, capítulo 5:** el párrafo «Tipos de variables» explica qué aporta cada variable de mercado, sin el Merval.

**Menores:**
- **Diapositiva 18:** el volumen anormal figura como «ln(volumen de hoy ÷ volumen habitual)». El código resta el promedio de ln(1 + volumen) de las 20 ruedas anteriores, así que el «habitual» es un promedio en logaritmos. Es una simplificación aceptable; el informe tiene la fórmula exacta.
- **Diapositiva 5:** el criterio no aclara que el intervalo que cuenta es el de la regresión logística.
- **VIX «al entrenar» (44,9 %), en la diapositiva 32 y el capítulo 7:** se calculó sobre las 185 ruedas de entrenamiento del dataset; el modelo entrena con 156. En esas 156 da 44,8 %: la diferencia es despreciable.

## C. Números viejos en las diapositivas de resultados

Son de antes de los cambios de k y del Merval. Se actualizan cuando termine la robustez:

| Diapositiva | Qué cambia |
|---|---|
| 26 | 165 ruedas · 2.805 filas · desde 02/06/2025 → 156 ruedas · 2.652 filas · desde 13/06/2025 |
| 28 | AUC de A y B, ΔAUC, matrices de confusión, random forest; «siempre no sube» 53,6 % → 53,5 % |
| 29 | AUC de B 0,678 → 0,656; ΔAUC +0,152 → +0,130 [+0,036; +0,255]; random forest; matriz |
| 30 | Coeficientes: con k = 1 queda solo el dato de hoy (Merval 0,81 · sentimiento 0,40 · VIX 0,32); ya no hay «ayer», «t−2» ni «t−3» |
| 31 | Tabla de robustez completa |
| 32 | Ajuste por portal: +0,051 → el valor nuevo |
| 33 | +0,152 y −0,012 → los valores nuevos |

## D. Revisado y coincide

- **Definiciones:**
  - retorno: variación del cierre;
  - volumen anormal: 20 ruedas anteriores, en logaritmos;
  - VIX: desvío de 20 ruedas × √252 × 100;
  - sentimiento inesperado: el del día menos el promedio de las 20 ruedas anteriores;
  - peso del sentimiento propio: n ÷ (n + 8,85).
- **Regla de las 17:00:** 59,8 %, 24,8 % y 15,4 %.
- **Empresas y dataset:** 53 → 47 → 17 empresas; 4.148 filas; 44 de 47 empresas nombradas.
- **VIX:** promedio 41,9 %; mínimo 15,4 %; máximo 91 %. Test 32,4 %.
- **FinBETO:** F1 0,697 contra 0,542, matriz de confusión y división 6.528 / 754 / 786.
- **Correlaciones de la diapositiva 17:** 0,22, −0,03, 0,33 y la de cada empresa con el Merval (GGAL 0,93 · ALUA 0,32).
- **Diseño:** corte del test, 5 cortes de validación, grillas de C y del random forest, bootstrap de 5 ruedas con 2.000 repeticiones, criterio de H1 con la regresión logística.
- **Variables de precio → sentimiento:** coinciden con lo que dicen la diapositiva 25 y el informe.
