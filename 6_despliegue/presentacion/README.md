# presentacion

Presentación de la defensa. **Fase de CRISP-DM:** 6, despliegue (la presentación final).

| Archivo | Qué es |
|---|---|
| `Presentacion_Final_NicolasDiddi-GinoFrigoni.pptx` | **La presentación** (versión 6.2). 37 diapositivas: 4 partes (el problema · los datos · preparación y modelado · evaluación y cierre) y un anexo de 4 diapositivas (A1 a A3), con notas del orador que dicen quién habla en cada una |
| `Presentacion_Final_NicolasDiddi-GinoFrigoni.pdf` | La misma, en PDF |
| `GUION_PRESENTACION.md` | El guion: qué dice cada uno, cuánto tiempo y las preguntas probables con su respuesta |
| `figuras_presentacion.py` | Genera las tres imágenes de la presentación que no salen de otras carpetas del proyecto, en `figuras/`: cómo funciona el modelo (A1) y el resultado por empresa en las dos direcciones (A2) |

- **Una sola versión:** en la carpeta queda solo la vigente, con el mismo formato de nombre que el informe. Las versiones anteriores (6.0, de 29 diapositivas, y 6.1) están en el historial de git.
- **Números:** son los del informe (`6_despliegue/informe/generado/numeros.tex`), que salen de los `metricas.csv` del proyecto. Las filas de ejemplo de la imagen de A1 son inventadas y la imagen lo dice.
- **Para cambiarla:** se edita el `.pptx` en PowerPoint y se vuelve a exportar el PDF (Archivo → Exportar → PDF), con el mismo nombre. Si cambian los resultados, se corre `python figuras_presentacion.py` y se reemplazan las imágenes de A1 y A2.
