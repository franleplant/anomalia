# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 5803 | 0.97 | 15.3 | 0.68 | 42.3 | 0.88 | 0.04 | 0.17 | 0.17 | 0.0 | 0.0 | 3 | 903 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓ |
| cap-01 | 4851 | 0.88 | 13.0 | 0.72 | 31.3 | 0.99 | 0.17 | 0.21 | 0.0 | 0.0 | 0.0 | 5 | 545 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓ |
| cap-02 | 4175 | 0.97 | 14.9 | 0.84 | 34.5 | 1.04 | 0.15 | 0.24 | 0.48 | 0.0 | 0.0 | 3 | 1058 | narración | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓ |
| cap-03 | 3807 | 0.87 | 17.1 | 0.74 | 30.4 | 1.13 | 0.26 | 0.53 | 0.79 | 0.26 | 0.0 | 4 | 674 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, léxico:acaso×2 |
| cap-04 | 4238 | 0.9 | 17.4 | 0.75 | 32.3 | 1.09 | 0.16 | 0.24 | 0.0 | 0.47 | 0.0 | 3 | 1041 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑ |
| cap-05 | 5902 | 0.94 | 17.6 | 0.71 | 38.1 | 1.0 | 0.21 | 0.34 | 0.17 | 0.0 | 0.0 | 4 | 701 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓ |
| cap-06 | 3005 | 1.0 | 17.7 | 0.7 | 52.7 | 0.88 | 0.06 | 0.0 | 0.33 | 0.33 | 0.0 | 3 | 568 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓ |
| cap-07 | 5424 | 0.86 | 17.9 | 0.82 | 34.5 | 1.1 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 1228 | narración | narración+corta | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓ |
| **media** | | | 16.36 | 0.74 | 37.01 | 1.01 | 0.15 | 0.22 | 0.24 | 0.13 | 0.0 | | | | | |
| **σ** | | | 1.77 | 0.06 | 7.43 | 0.1 | 0.07 | 0.17 | 0.28 | 0.19 | 0.0 | | | | | |
| **referencia humana** | | | 24.8 | 0.64 | 98.2 | 0.34 | 0.0 | 0.85 | 1.7 | 0.0 | 2.54 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- apenas: 5
- acaso: 2
- consignar: 1

## Léxico y cautelas por capítulo

- cap-00: léxico apenas×1 · cautelas -
- cap-02: léxico apenas×1, consignar×1 · cautelas -
- cap-03: léxico acaso×2, apenas×1 · cautelas casi×1
- cap-04: léxico - · cautelas parecía×1, casi×1
- cap-05: léxico apenas×1 · cautelas -
- cap-06: léxico apenas×1 · cautelas casi×1
