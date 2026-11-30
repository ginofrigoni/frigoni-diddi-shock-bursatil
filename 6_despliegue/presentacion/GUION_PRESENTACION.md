# Guion de la presentación · versión 6.2

Presentación: `Presentacion_Final_NicolasDiddi-GinoFrigoni.pptx` (versión 6.2, y su copia en PDF), en esta misma carpeta. Son 37 diapositivas: 33 se exponen y 4 forman el anexo (A1 a A3), que se muestra solo si hay preguntas. Los números son los del informe (`6_despliegue/informe/generado/numeros.tex`). Quién habla en cada diapositiva está también en las notas del orador.

**Duración prevista: 25 minutos** (a confirmar con la cátedra). Nicolás habla unos 13 minutos y Gino unos 12. Si hay que recortar, ver el final.

**Reglas para los dos:**
- Decir **«sentimiento»**, nunca «tono».
- Cada resultado se dice con su número y su comparación: «0,513 contra 0,588», no «da bien».
- Ante una pregunta que no sabemos: «Eso no lo medimos; lo que sí medimos es…».
- Lo que no está en las diapositivas (los límites, los coeficientes, el ajuste por portal, la versión con el sentimiento del mercado) se dice solo si preguntan. Está abajo, en las preguntas probables.

---

## Parte 1 · El problema (Nicolás, ~5:30)

| # | Diapositiva | Tiempo | Qué decir (ideas clave, no para leer) |
|---|---|---|---|
| 1 | Portada | 0:30 | Saludo y presentación de los dos. «Es una **metodología de ciencia de datos**, organizada con CRISP-DM.» |
| 2 | Separador 1 | 0:10 | — |
| 3 | El problema | 0:50 | Los días de noticias fuertes son días de mercado fuerte, pero eso no dice quién va primero. «El Merval subió 5 %» es una nota positiva **causada** por el precio. Para separar las dos posibilidades hay que medir el sentimiento y ordenarlo en el tiempo con el precio. |
| 4 | Relevancia | 0:40 | Para el mercado argentino no existían un corpus, un modelo de sentimiento para prensa económica en español ni un VIX. Hubo que construir cada pieza. Nombrar los antecedentes sin detenerse. |
| 5 | Hipótesis | 1:10 | Lo que se pone a prueba es **la metodología**. H0 es su negación. El criterio tiene **dos partes** que se cumplen a la vez, medir y relacionar, y **se fijó antes** de ver los datos. |
| 6 | Objetivos | 0:40 | Cuatro objetivos escritos como resultados, como pidió el docente. «Al final volvemos a cada uno.» |
| 7 | Metodología | 0:50 | Las seis fases de CRISP-DM: cada una es una carpeta del proyecto y un capítulo del informe. La evaluación es donde se pone a prueba la hipótesis, y **el test no elige nada**. El diseño se fijó antes de ver los resultados, salvo tres cambios documentados. |
| 8 | Pipeline | 0:40 | Arriba, las noticias (lado de Gino); abajo, el mercado (lado de Nicolás). Se juntan en un dataset de 17 empresas × 244 ruedas, que alimenta al modelo A contra B en las dos direcciones. **Pasar la palabra a Gino.** |

## Parte 2 · Los datos (Gino ~3:40, Nicolás ~3:20)

| # | Diapositiva | Tiempo | Qué decir |
|---|---|---|---|
| 9 | Separador 2 | 0:10 | (Gino) — |
| 10 | Recolección de noticias | 0:50 | 14.667 notas crudas de 7 portales y 9 fuentes: Ámbito aporta dos secciones y Clarín se bajó por dos caminos. Wayback Machine (con un tope de 500 notas por fuente) y mapas del sitio. De cada nota se usan el texto, y la fecha y hora. |
| 11 | Análisis exploratorio | 0:50 | Se sacan 655 notas en tres pasos: 219 duplicadas, 17 que no eran noticias y 419 de plantilla. El caso más claro es «Dólar hoy». Se recuperaron las fechas de 192 notas de El Economista. Quedan 14.012. **No se usa la cantidad de notas**: depende de lo que capturó el archivo web. |
| 12 | Dataset de oraciones | 0:50 | 408 noticias, una por fuente en cada tanda: 45 o 46 por fuente. Si no, iProfesional, con el 39 % del corpus, sería casi todo. Se dividen en oraciones con NLTK y se limpian: 10.855 oraciones. El etiquetado viene en la parte 3. |
| 13 | Regla de las 17:00 | 0:40 | Una nota del martes a las 20 h la puede usar el mercado recién el miércoles. El 59,8 % queda en su día; el 24,8 % sale después del cierre y el 15,4 % en días sin rueda, y pasan a la rueda siguiente. Es lo que impide que algo «mire al futuro». **Pasar a Nicolás.** |
| 14 | Las acciones | 0:50 | (Nicolás) 53 candidatas del Panel General y del Panel Líderes, tres años de Yahoo Finance. Salen 6: dos sin datos y cuatro con poca operación. Quedan 47. Al modelo van las 17 con noticias en al menos 90 de las 244 ruedas. Se corrigieron dos eventos que Yahoo no ajustó (SEMI y AGRO). |
| 15 | Los campos | 0:30 | 47 acciones × 731 ruedas. Se usan el cierre, que ya viene ajustado por dividendos y splits, y el volumen. La apertura, el máximo y el mínimo no se usan. |
| 16 | VIX | 0:50 | El «índice del miedo» de la bolsa de Chicago. Acá no hay opciones para calcularlo, así que se usa cuánto se movió el Merval en el último mes. El precio y el volumen miran una acción; el VIX mira el mercado entero. En el año estudiado promedió 41,9 % y fue de 15 % a 91 %. |
| 17 | Correlación | 0:50 | Movimiento y VIX, 0,22: débil. Volumen y VIX, −0,03: nada. Movimiento y volumen, 0,33. Los bancos siguen al Merval casi 1 a 1; Aluar y Ternium van por su cuenta. Por eso el VIX y el retorno de la acción entran como variables separadas. |
| 18 | Cierre de los datos | 0:40 | (Nicolás) Las cuatro variables del mercado con su fórmula: retornos, volumen anormal y VIX. (Gino) De las noticias quedan el corpus depurado y las oraciones; el sentimiento todavía hay que medirlo, y es lo primero de la parte 3. |

## Parte 3 · Preparación y modelado (Gino ~4:20, Nicolás ~2:30)

| # | Diapositiva | Tiempo | Qué decir |
|---|---|---|---|
| 19 | Separador 3 | 0:10 | (Gino) — |
| 20 | Etiquetado con Gemma | 1:00 | Dos pasos, un prompt para cada uno: Gemma lee la noticia y escribe su contexto; después etiqueta cada oración y escribe por qué. Decide lo que dice la oración; el contexto solo ayuda en las ambiguas (el ejemplo neutro). Temperatura 0,1: la misma oración recibe la misma etiqueta. |
| 21 | FinBETO | 1:00 | BETO es un BERT en español. Paso 1: lee el corpus sin etiquetas y aprende la jerga de la prensa económica (completa «inflación» con 81 % de seguridad). Paso 2: aprende a clasificar con las oraciones de Gemma. Así clasifica las 413.515 oraciones del corpus. |
| 22 | Evaluación de FinBETO | 1:00 | **0,697 contra 0,542: +15,5 puntos**, en 786 oraciones de 39 noticias que no vio. Tres entrenamientos, entre 0,69 y 0,71. «Dividimos por **noticia**, no por oración: si no, el F1 sale inflado.» **Primera parte del criterio: cumplida.** |
| 23 | Variables de noticias | 1:00 | El reconocimiento de entidades (NER): 2.486 noticias nombran a 44 de las 47 empresas. Sentimiento neto de una nota; sentimiento inesperado, el del día contra el promedio del último mes (hoy +10, promedio +6: +4); sentimiento propio, la empresa contra el día, con un peso que crece con las menciones; hubo noticia, sí o no. |
| 24 | Todas las variables | 0:20 | (Nicolás el mercado, Gino las noticias) Las siete variables: cuatro del mercado y tres de las noticias. Seis son continuas; hubo noticia es sí o no. **Pasar a Nicolás.** |
| 25 | El experimento | 1:10 | (Nicolás) El mismo modelo, con y sin la información del otro lado. Las dos direcciones usan las mismas siete variables con los papeles al revés, y cada fila es una empresa en una rueda. En precio → sentimiento se predice si las noticias de mañana sobre la empresa serán más positivas que su habitual. k se eligió con la validación: 10 en noticias → precio y 2 en precio → sentimiento. Regresión logística (principal) y random forest (confirma). |
| 26 | Diseño de la evaluación | 1:10 | Se entrena con el pasado (156 ruedas) y se evalúa con el futuro (58 ruedas, de febrero a abril de 2026). **El test no elige nada.** El bootstrap: semanas de 5 ruedas, 12 sorteadas con reposición, 2.000 veces. El intervalo del 95 % dice si la diferencia entre B y A es real o suerte. **Pasar a Gino.** |

## Parte 4 · Evaluación y cierre (Gino ~4:10, Nicolás ~1:30)

| # | Diapositiva | Tiempo | Qué decir |
|---|---|---|---|
| 27 | Separador 4 | 0:10 | (Gino) — |
| 28 | Noticias → precio | 1:00 | «El momento de la verdad.» AUC 0,527 contra 0,533: **ΔAUC +0,006**, y el intervalo [−0,019; +0,051] incluye el 0. Random forest: −0,029. Los dos modelos quedan apenas por encima del azar. El sentimiento no agrega nada a los retornos, el volumen y el VIX. |
| 29 | Precio → sentimiento | 1:10 | **Al revés, sí: 0,513 → 0,588, ΔAUC +0,074** [+0,019; +0,141], con el intervalo entero por encima del 0. Random forest: +0,094. Después del cierre, los medios cuentan cómo le fue a cada acción, y por la regla de las 17:00 esas notas cuentan para la rueda siguiente. **Segunda parte del criterio: cumplida en una dirección.** |
| 30 | Empresa por empresa | 0:50 | Los mismos modelos, con la nota de cada empresa. Noticias → precio: ninguna empresa con estrella. Precio → sentimiento: positivo en 12 de 17; con el intervalo entero por encima del 0 en Cresud, Edenor y Metrogas, y por debajo en Aluar. El random forest da el mismo signo en las 17. Aluar e YPF quedan entre las 5 peores en las dos direcciones. |
| 31 | Robustez | 1:00 | Una decisión por vez: la principal y ocho variantes. Precio → sentimiento: positivo en las 8 y alcanza en 5 (con random forest, en 7). Noticias → precio: alcanza en 2 de 8 por muy poco (con el régimen y con la ventana de 60), y con random forest en ninguna. **Pasar a Nicolás.** |
| 32 | Conclusiones | 1:00 | (Nicolás) Se rechaza H0: medir, cumplido; relacionar, cumplido en una dirección. Recorrer los cuatro objetivos con su resultado y las líneas futuras. |
| 33 | Conclusión principal | 0:30 | (Los dos) Leer la frase: «en el período estudiado, los medios siguieron al mercado; no encontramos que lo anticiparan». Agradecer y abrir a preguntas. |

## Anexo · no se expone

| # | Diapositiva | Cuándo mostrarla |
|---|---|---|
| 34 | A1 · Cómo funciona el modelo | Si preguntan cómo se llega a un solo AUC con 17 empresas: un modelo por algoritmo, entrenado con las 17 juntas; cada fila del test recibe su probabilidad; un AUC con las 986 filas. Las filas del ejemplo son inventadas y la imagen lo dice. |
| 35 | A2 · Noticias → precio por empresa | Si preguntan si vale para cada empresa: en ninguna el intervalo queda entero por encima del 0. Promedio de las 17, +0,004 (las 17 juntas: +0,006). |
| 36 | A2 · Precio → sentimiento por empresa | Positivo en 12 de 17, con un promedio de +0,079 (las 17 juntas: +0,074). Los dos algoritmos dan el mismo signo en las 17. |
| 37 | A3 · Matrices del random forest | Si preguntan si el random forest tiene matriz de confusión: sí, con el corte en 0,5. Dicen lo mismo que el AUC. |

---

## Preguntas probables y respuestas cortas

| Pregunta | Respuesta (≈ 30 segundos) | Quién |
|---|---|---|
| ¿Por qué etiquetó Gemma y no personas? | No había un conjunto público ni presupuesto para anotadores, y la literatura muestra que un modelo de lenguaje puede igualarlos (Gilardi et al., 2023). Es un límite declarado: el F1 mide el acuerdo con Gemma. La línea futura es revisar a mano una muestra. | Gino |
| ¿Y las oraciones mixtas? | Gemma también marcaba oraciones mixtas, con señales de los dos signos. Se cuentan como neutras: en el sentimiento neto valen 0, igual que las neutras, y así la escala queda ordenada y con las mismas tres clases que el modelo de referencia. El matiz de las mixtas queda como línea futura. | Gino |
| ¿Por qué 20 ruedas? | Un mes de mercado, el horizonte del VIX de Cboe (30 días ≈ 21 ruedas) y del componente mensual de Corsi (2009). No se eligió con los datos: en la robustez probamos 10 y 60, siguiendo a Tetlock (2007). | Gino |
| ¿Por qué precio → sentimiento por empresa? | Porque la tesina pregunta por empresas, y noticias → precio ya era por empresa. El cambio se decidió antes de correrlo y está documentado. La versión con el sentimiento del mercado dice lo mismo, +0,130 [+0,036; +0,255], y está en el anexo D del informe. | Gino |
| ¿Qué es lo que más pesa en precio → sentimiento? | El retorno de la propia acción hoy, lejos de las demás: coeficiente estandarizado +0,66. Cuando una acción sube hoy, las noticias de mañana sobre la empresa son más positivas que su habitual. Le siguen el sentimiento inesperado del mercado de hoy (−0,20) y el volumen anormal de ayer (−0,13). | Gino |
| ¿No es chico el test? | Sí: 58 ruedas. Por eso el intervalo se calcula con bootstrap por semanas, y el corte se movió: con el test desde marzo (40 ruedas) da +0,137; desde enero (79 ruedas) sigue positivo, +0,027, pero el intervalo incluye el 0. Está como límite en el informe. | Nicolás |
| ¿Un AUC de 0,588 no es bajo? | Lo que importa es la **diferencia**: solo con las noticias el AUC es 0,513, el azar; al agregar el mercado sube a 0,588. Predecir el sentimiento de un día es difícil; el mercado agrega información real. | Gino |
| El random forest sin noticias da 0,583, ¿no es mejor? | Su modelo A es mejor que el de la logística, pero la pregunta es si B mejora a A: con random forest, agregar las noticias empeora (−0,029). Las dos dicen lo mismo: las noticias no aportan. | Nicolás |
| ¿Depende de k? | Se repitió con cada k de 1 a 10. Noticias → precio no alcanza con ninguno, con ninguno de los dos algoritmos. Precio → sentimiento es positivo con los 10; con regresión logística alcanza con k de 1 a 6 y con random forest con los 10. Está en el anexo B del informe. | Nicolás |
| ¿Por qué en tres variantes no alcanza? | Sigue positivo en las ocho. Sin abril (+0,084) y con la ventana de 60 (+0,078) el tamaño no cambia, pero el extremo del intervalo queda apenas por debajo de 0 (−0,003 y −0,002). Con el test desde enero, baja a +0,027. | Gino |
| ¿Y el ajuste por portal? | Se resta a cada nota el promedio de su portal. En precio → sentimiento se mantiene: +0,068 [+0,013; +0,130]. Pero el sentimiento de cada empresa, que es lo que se predice, no tiene versión por portal: es una línea futura. | Gino |
| ¿Hay fuga de información? | Se cuidó en varios lugares: la regla de las 17:00, la estandarización solo con el entrenamiento, el peso del sentimiento propio (8,85) estimado solo con el entrenamiento, el habitual de cada empresa con sus noticias anteriores y la validación temporal. El test no se usó para elegir nada. Hay tres fugas menores, declaradas en el informe (7.4): 62 de las 329 noticias del ajuste de FinBETO son del período de test; los regímenes se estimaron con toda la serie; y la salida del 30/01 es el retorno del 02/02. Ninguna cambia la conclusión: la de FinBETO afecta igual a A y B, y donde favorecería a B (noticias → precio), B no ganó. | Nicolás |
| ¿Es causalidad? | No. Es **anticipación**: el precio de hoy mejora la predicción del sentimiento de mañana, en ruedas que el modelo no vio. Eso no demuestra una causa. | Nicolás |
| ¿Qué límites tiene? | El test es corto y calmo: 58 ruedas, todas en el régimen Calmo; Garcia (2013) encontró el efecto en recesiones. Las etiquetas no tienen revisión humana. El ajuste por portal es parcial. Abril de 2026 casi no tiene iProfesional (3 notas, contra 512 en marzo). Un año de datos diarios, en pesos nominales. | Gino |
| ¿Por qué solo 17 empresas? | Para medir el sentimiento propio hace falta que la empresa tenga noticias en buena parte de las ruedas. Con un corte de 90 de 244 quedan 17; el resto tiene pocas menciones o ninguna. | Gino |
| ¿Qué pasó con los regímenes y el clustering? | El régimen sale del mismo VIX que ya está en el modelo; agregarlo era duplicar. Se usa solo en la robustez y no cambia la conclusión: en noticias → precio alcanza por muy poco (+0,042 [+0,003; +0,091]) y con random forest no. El clustering no encontró familias más allá de la liquidez. | Nicolás |
| ¿Sirve para otros períodos? | El test es un período calmo. Garcia (2013) encontró que el sentimiento anticipa al mercado en recesiones; probarlo necesita varios años de datos. Es la principal línea futura. | Gino |

## Si hay que recortar a 15 minutos

Saltar estas diapositivas: relevancia (4), objetivos (6, se nombran en las conclusiones), pipeline (8), los campos (15), correlación (17), cierre de los datos (18), todas las variables (24) y empresa por empresa (30, queda para las preguntas). Los separadores se pasan sin hablar.
