# Auditoría de coherencia: lo que decimos contra lo que hace el código

**Fecha:** 28/11/2026.

**Por qué se hizo:** la diapositiva 24 muestra 4 variables de mercado listas para el modelo, pero noticias → precio usaba 3: faltaba el retorno del Merval. Se revisó si había otros casos así.

**Qué se revisó:**
- todas las diapositivas de la versión 6.2, con sus notas;
- los capítulos 1, 4, 5, 6 y 7 del informe;
- los READMEs de `3_preparacion_de_los_datos`, `4_modelado` y `5_evaluacion`.

Cada afirmación sobre el método se comparó con el código. Cada número de las diapositivas se buscó entre los valores que genera el código (`6_despliegue/informe/generado/`).

## Revisión de Nicolás (29/11/2026)

Se aplicó todo lo que no requiere volver a correr el pipeline. Rama `revision-nicolas`.

| Qué | Cómo quedó |
|---|---|
| Tabla 4.1 | Decía 833.200,0 (conteos multiplicados por 100); ahora 59,8 / 24,8 / 15,4, calculados en `numeros.py` |
| Diapositiva 7 | Sin «VAR y Granger» |
| Diapositiva 1 | El título oficial arriba; el subtítulo y la pregunta abajo |
| Citas | 1.2 y 7.1: Fama (1970) y Garcia (2013) para «las noticias no anticipan», Tetlock (2007) para «los retornos anticipan el pesimismo». Anexo E: el filtrado con Hamilton (1989); Majumder et al. queda como ejemplo de uso |
| Fugas temporales | Declaradas en 7.4, y nombradas en 4.3, 5.3 y el anexo E: 62 de 329 noticias del ajuste de FinBETO (y 12 de 38 de validación) son del test; la HMM se estimó con las 323 ruedas; la salida del 30/01 es el retorno del 02/02 |
| Anexos D y E | Citados en el cuerpo (6.2 y 6.4, y 5.1 para el E). «Anexo de robustez» pasa a «la robustez (sección 6.4)» |
| Robustez | «La principal y 8 variantes»: noticias → precio 2 de 8 (RF 0 de 8); precio → sentimiento positivo en 8 de 8, alcanza en 5 de 8 (RF 7 de 8). En el informe, la diapositiva 31, el guion y los README |
| Datos | Abril tiene 3 notas de iProfesional (512 en marzo); la referencia dice «neutra» a 493 de 786; de las 413.515 oraciones, 6.698 son de 450 notas descartadas; la escala del VIX cuenta 59 ruedas de test y los modelos usan 58 |
| Horario de BYMA | Desde el 28/07/2025 la rueda abre a las 10:30 (antes, 11:00); el cierre, que es lo que usa la regla, siguió a las 17:00. Fuente: La Nación, 18/07/2025 |
| Redacción | 7.1 nombra las 2 variantes de noticias → precio; 7.4 tiene un ítem para ellas; el argumento de la correlación justifica el retorno del Merval por separado (4.6 y nota de la 17) |
| Notación y formato | El precio de cierre es $C_{i,t}$; H0 igual a la diapositiva 5 en el informe, los README y `veredicto.py` («su negación», no «la negación exacta»); glosario con BERT, BIC, IC, RF y ROC; los marcadores del PDF muestran la flecha; las URL largas se cortan |
| C en el borde | Anexo B: por qué no cambia el AUC |
| Números con fuente | «2.486 noticias» y «44 empresas» salen ahora de `numeros.py`; el «0,81» queda explicado en el README de `sentimiento_finbeto` |
| README | `regimen_hmm` (anexo E), `hipotesis_y_objetivos` (H0 y objetivo 3), `dataset_unificado` (sin «6.1»), `sentimiento_finbeto` (paso 5 hecho) |
| Bibliografía | 67 referencias: autores completos (hasta 20, APA 7), revistas en cursiva, sin «2022a» ni «?.», sin la nota de Devlin, PDF de Verma sin duplicar. Nuevas: Qwen3, Transformers, yfinance, NLTK, el horario de BYMA, Bergmeir y Benítez, Brodersen et al., Tetlock et al. (2008), Andersen et al. y Alexander |

**Queda para cuando se pueda volver a correr:**
- reestimar la HMM solo con el entrenamiento y rehacer la variante «con el régimen»;
- reentrenar FinBETO sin las noticias del período de test, o dejar un día entre el entrenamiento y el test;
- guardar el «0,81» de la prueba de «inflación» en un archivo;
- que `robustez.py` y `veredicto.py` cuenten 8 variantes sin la principal (hoy `metricas_robustez.csv` y `veredicto.csv` cuentan las 9 filas; el informe ya usa 8).

**Sin tocar:** los tres puntos de `REVISION_NICOLAS.md` para que confirme Nicolás.

## El informe, alineado con la presentación (29/11/2026)

**Por qué:** el informe seguía contando la historia del proyecto, con la verificación con VAR y Granger, comparaciones con la «versión anterior» y los desaciertos del camino, mientras que la presentación cuenta solo lo que se hizo: el modelo A contra B, con regresión logística y random forest, y el ΔAUC. Rama `sin-var-granger`.

| Qué | Cómo quedó |
|---|---|
| VAR y Granger | Fuera de todo el proyecto: script y salidas, `correr_todo.py`, veredicto, secciones 2.3 y 6.4, párrafo del cap. 1 sobre la versión anterior, sigla, tres referencias, READMEs, guion y nota de la diapositiva 29 |
| Resumen | Decía «en ninguna de nueve variantes» (con la logística son 2 de 9); ahora dice que el intervalo incluye el 0. Nombra las siete variables y el sentimiento de cada empresa |
| Cap. 1 | H1 y H0 con el texto de la diapositiva 5; el criterio de precio → sentimiento habla de cada empresa y aclara que el intervalo es el de la regresión logística |
| Cap. 3 | El paso de 14.667 notas recolectadas a 14.012, como en la diapositiva 11 |
| Cap. 4 | Sin comparaciones con la versión anterior. La sección «De cuatro clases a tres» se reemplazó por un párrafo en el etiquetado: las mixtas se cuentan como neutras. Nueva tabla de correlación de las variables del mercado, como en la diapositiva 17 |
| Cap. 5 | Los tres cambios posteriores, en una línea, como la diapositiva 7 |
| Cap. 6 | Línea base en el texto; matrices de confusión del random forest; nueva sección 6.3 «Empresa por empresa» con las cinco mejores y las cinco peores, como la diapositiva 30. La versión del mercado ya no se nombra en el cuerpo |
| Cap. 7 | Sale «Lo que salió mal en el camino y se corrigió»; la sección se llama «Límites». El límite del ajuste por portal ya no se apoya en la versión del mercado |
| Anexos | A: sin la versión anterior, con `correr_todo.py`; D (precio → sentimiento del mercado) se presenta como una variante; E (regímenes) sin cambios |
| Números dentro de fórmulas | Seis ΔAUC salían como «+0, 094»; ahora salen como texto |
| Reproducibilidad | 19 minutos, 64 de 64 controles, 103 de 103 resultados idénticos (sin las tres salidas de Granger) |

**Subtítulo:** el de la portada, del resumen y del README raíz decía «un enfoque basado en análisis de sentimiento y modelos de series temporales», del plan inicial. Ahora es el de la presentación: «una metodología de ciencia de datos para medir el sentimiento de las noticias económicas argentinas y evaluar su relación con el mercado».

## Cierre estructural (29/11/2026): hallazgos de las fases 1 a 4

Revisión para dejar alineados la presentación, su PDF, el informe, los README, el código y la estructura de carpetas. Las fases 1 a 4 fueron solo de lectura; cada punto se debate y se corrige en un commit aparte de la rama `cierre-6.2`.

**Lo que ya está bien:**
- **Reproducibilidad:** `python correr_todo.py` (sin robustez ni GPU) tarda 12 minutos; pasan los 64 controles y los 106 archivos de resultados salen idénticos a la corrida anterior.
- **Números de la presentación:** cada número de las 37 diapositivas coincide con un valor del informe (`numeros.tex`) o, si no está en el informe, con su archivo de origen: corpus, correlaciones por empresa y entrenamientos de FinBETO.
- **Informe:** compila sin errores, sin datos faltantes ni citas sin referencia.

### C. Código y reproducibilidad

| # | Dónde | Qué pasa | Propuesta |
|---|---|---|---|
| C1 | `correr_todo.py` | No corre `5_evaluacion/anexo/por_empresa.py` ni `precio_a_sentimiento_mercado.py` | Agregarlos en la fase 5, después de los modelos y antes del veredicto |
| C2 | README raíz y `correr_todo.py` | Dicen «unos 2 minutos», «56 controles», «82 archivos» y robustez «unos 105 minutos» | Poner lo medido: 12 minutos, 64 controles y 106 archivos (cambian un poco con C1), y la robustez con la sensibilidad, unas 2 horas y media (estimado: 55 minutos medidos de precio → sentimiento más unos 100 de noticias → precio) |
| C3 | Presentación | Tres imágenes (cómo funciona el modelo y los dos gráficos por empresa del anexo A2) se generaron con scripts fuera del repositorio, y `como_funciona_el_modelo.png` quedó en `4_modelado/noticias_a_precio/`, aunque no es una salida del modelo | Un script `6_despliegue/presentacion/figuras_presentacion.py` que las genere desde `numeros.tex`, en `6_despliegue/presentacion/figuras/`, y sacar la imagen de `4_modelado` |
| C4 | `construir_datasets.py` | El comentario del corte dice «decisión pendiente de confirmar; ver PLAN» | «Fijado el 22/11/2026» |

### R. El relato: informe, presentación y README

| # | Dónde | Qué dice | Propuesta |
|---|---|---|---|
| R1 | Capítulo 5 (`05_modelado.tex`, línea 105), `4_modelado/README.md` (líneas 32 y 51), diapositiva 7 (fase 5) y notas de la 28 | «El test se usa una sola vez» | Lo mismo que en la diapositiva 26: «El test no se usa para elegir nada: k y los hiperparámetros salen de la validación» |
| R2 | Capítulo 5 (métricas), tablas del capítulo 6 y `4_modelado/README.md` | Informan el F1 de los modelos predictivos; la presentación ya no | **A decidir:** dejarlo en las tablas, aclarando que no decide nada, o sacarlo del informe |
| R3 | `3_preparacion_de_los_datos/dataset_unificado/README.md` | El corte «falta confirmarlo antes de modelar»; habla de 185 y 59 ruedas | Confirmado; aclarar que los modelos usan 156 y 58 (las primeras se pierden por el habitual y por k) |
| R4 | Presentación e informe | La presentación ya no tiene la discusión (límites), los coeficientes ni el índice del anexo; el informe sí | Está bien así: el informe es más completo. Solo hay que cubrir esos temas en las preguntas probables del guion (D2) |

### D. Documentos del proyecto

| # | Dónde | Qué pasa | Propuesta |
|---|---|---|---|
| D1 | `6_despliegue/presentacion/README.md` | Dice que la 6.2 está «en preparación, 35 diapositivas» y que la 6.0 es la vigente | La 6.2 es la vigente, con 37 diapositivas; la 6.0 y la 6.1, versiones anteriores |
| D2 | `6_despliegue/presentacion/GUION_PRESENTACION.md` | Es el guion de la 6.0: 29 diapositivas, números viejos (0,678; «el Merval de hoy») | **A decidir:** reescribirlo para la 6.2 (quién habla, tiempos y preguntas probables con las respuestas actuales), o retirarlo |
| D3 | `6_despliegue/presentacion/SIMULACION_PRESENTACION.md` | Guion de la 5.0 y plan de trabajo viejo | **A decidir:** borrarlo o moverlo a una carpeta de versiones anteriores |
| D4 | `MANIFIESTO_MIGRACION.md` (raíz) | Dice «borrador para aprobar; todavía no se copió nada», pero la migración se hizo (`registro_copia.csv`) | **A decidir:** cambiar el estado a «ejecutado» con la fecha, o moverlo junto con `registro_copia.csv` |
| D5 | `6_despliegue/informe/REVISION_NICOLAS.md` | Remite al «anexo C» para los regímenes (ahora es el anexo E) y habla de 59 ruedas de test (los modelos usan 58) | Actualizar las referencias, o cerrarlo si Nicolás ya lo revisó |
| D6 | Este archivo | Las secciones 0 y A a G están resueltas | Cerrarlo con un «Estado final» cuando termine esta revisión |
| D7 | `C:\Proyectos\Tesis\PLAN_VERSION_6.md` (fuera del repositorio) | Describe el diseño original: k = 5, precio → sentimiento por rueda, 3 variables de mercado en noticias → precio | **A decidir:** agregarle al principio un aviso con los cuatro cambios y que la referencia vigente es `4_modelado/README.md`, sin reescribirlo |

### G. Git

- Rama `cierre-6.2`, con 5 commits por tema hechos antes de la revisión.
- `controles.csv` y `reproducibilidad.csv` cambiaron por la corrida de verificación: se suben con C1 y C2.
- Al final, unir a `main` (con un commit de merge) y hacer push, con el ok de ustedes.

### Estado final del cierre (29/11/2026)

Cada punto quedó resuelto en la rama `cierre-6.2`, con un commit por tema:

| # | Cómo quedó | Commit |
|---|---|---|
| C1 | `correr_todo.py` corre `precio_a_sentimiento_mercado.py` y `por_empresa.py`, antes de la robustez | 3e4bc91 |
| C2 | README raíz y `correr_todo.py` con lo medido: 18 minutos, 64 controles y 106 archivos de resultados idénticos (29/11/2026); robustez y sensibilidad, unas 2 horas y media (estimado) | 3e4bc91 |
| C3 | `6_despliegue/presentacion/figuras_presentacion.py` genera las tres imágenes del anexo en `6_despliegue/presentacion/figuras/`; salen idénticas a las de las diapositivas 34 a 36, y la imagen de `4_modelado/noticias_a_precio/` salió | 4e95115 |
| C4 | Comentario del corte: «fijada el 22/11/2026» | 7f34c02 |
| R1 | «El test no se usa para elegir nada» en el capítulo 5, `4_modelado/README.md`, la diapositiva 7 y las notas de la 28 | 38e871e |
| R2 | El F1 de los modelos predictivos queda en el informe, por decisión de ustedes | sin cambios |
| R3 | README del dataset unificado: corte confirmado; los modelos usan 156 y 58 ruedas | 7f34c02 |
| R4 | Los temas que solo están en el informe (límites, coeficientes, portal, versión del mercado) quedan en las preguntas probables del guion | 2d40de3 |
| D1 | README de la presentación: la 6.2 es la vigente, con 37 diapositivas | 4e95115 |
| D2 | Guion reescrito para la 6.2. Además, cuatro notas del orador corregidas: el pase a Gino va en la 8; Granger está en la sección 6.4 del informe (decía «anexo A6»); la versión del mercado, en el anexo D; la sensibilidad a k, en el anexo B del informe | 2d40de3 |
| D3 | `SIMULACION_PRESENTACION.md` borrado | 8501eff |
| D4 | Manifiesto: «ejecutado el 22/11/2026» | 8501eff |
| D5 | `REVISION_NICOLAS.md`: anexo E y 58 ruedas | 8501eff |
| D6 | Este estado final | este commit |
| D7 | `PLAN_VERSION_6.md` con un aviso al principio: los cuatro cambios y que la referencia vigente es `4_modelado/README.md`. Está fuera del repositorio, así que no tiene commit | — |
| G | `cierre-6.2` unida a `main` y subida a GitHub (29/11/2026) | 8750066 |

**Agregado al final:** la sensibilidad a k (cada k de 1 a 10, en las dos direcciones), que estaba calculada pero el informe no reportaba, ahora está en el anexo B («Hiperparámetros elegidos y sensibilidad a k»), con una mención en los capítulos 5 y 6. La nota de la diapositiva 25 y el guion remiten ahí.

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
