# presentacion

Presentación de la defensa. **Fase de CRISP-DM:** 6, despliegue (la presentación final).

| Archivo | Qué es |
|---|---|
| `Presentación Tesina — versión 6.2.pptx` | **La vigente.** 37 diapositivas: 4 partes (el problema · los datos · preparación y modelado · evaluación y cierre) y un anexo de 4 diapositivas (A1 a A3), con notas del orador que dicen quién habla en cada una |
| `Presentación Tesina — versión 6.2.pdf` | La 6.2 en PDF |
| `GUION_PRESENTACION.md` | El guion de la 6.2: qué dice cada uno, cuánto tiempo y las preguntas probables con su respuesta |
| `figuras_presentacion.py` | Genera las tres imágenes de la presentación que no salen de otras carpetas del proyecto, en `figuras/`: cómo funciona el modelo (A1) y el resultado por empresa en las dos direcciones (A2) |
| `Presentación Tesina — versión 6.1.pptx` y `.pdf` | Versión anterior: la 6.0 con la parte 2 (los datos) rehecha y dividida en noticias y mercado |
| `Presentación Tesina — versión 6.0.pptx` y `.pdf` | Versión anterior, de 29 diapositivas |

- **Números:** son los del informe (`6_despliegue/informe/generado/numeros.tex`), que salen de los `metricas.csv` del proyecto. Las filas de ejemplo de la imagen de A1 son inventadas y la imagen lo dice.
- **Para cambiarla:** se edita el `.pptx` en PowerPoint y se vuelve a exportar el PDF (Archivo → Exportar → PDF), con el mismo nombre. Si cambian los resultados, se corre `python figuras_presentacion.py` y se reemplazan las imágenes de A1 y A2.
