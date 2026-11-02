# Quién sabe qué

Registro que solo crece: una fila por cada dato importante que un personaje aprende. Lo escribe solo `continuidad`, en su modo cierre.

- La columna **lo aprende en** lleva exactamente un ID de capítulo (`cap-07`, `cap-17b`): nunca "Prólogo", un rango ni una nota. Lo que el personaje ya sospechaba antes va en la columna **cómo**.
- Nadie lee este archivo entero para saber qué sabe un personaje en un punto del libro: `python3 herramientas/libro.py sabe ID [personaje]` filtra por esa columna, en el orden de `escaleta/orden.md`, y devuelve lo que sabe **antes** del capítulo ID. `libro.py contexto ID` ya incluye esa salida.

| personaje | dato | lo aprende en | cómo |
|---|---|---|---|
