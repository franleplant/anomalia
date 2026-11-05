# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 5055 | 1.05 | 18.6 | 0.75 | 45.9 | 0.91 | 0.05 | 0.4 | 0.59 | 0.59 | 0.0 | 5 | 273 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-01 | 4993 | 1.0 | 17.7 | 0.82 | 28.8 | 1.24 | 0.33 | 0.2 | 0.2 | 0.6 | 0.0 | 4 | 633 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-02 | 5533 | 0.99 | 19.4 | 1.32 | 37.9 | 1.22 | 0.17 | 0.54 | 0.36 | 0.18 | 0.0 | 7 | 99 | documento | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-03 | 4526 | 0.87 | 19.4 | 1.44 | 35.6 | 1.21 | 0.34 | 0.44 | 0.44 | 0.22 | 0.0 | 5 | 547 | diálogo | documento | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-04 | 4488 | 0.94 | 18.3 | 0.81 | 34.2 | 1.07 | 0.31 | 0.67 | 0.45 | 0.45 | 0.0 | 5 | 567 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-05 | 6403 | 1.07 | 18.1 | 0.8 | 34.2 | 1.17 | 0.36 | 0.0 | 0.31 | 0.31 | 0.31 | 4 | 854 | documento | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-06 | 2970 | 0.99 | 22.1 | 0.99 | 58.2 | 1.14 | 0.08 | 0.0 | 0.34 | 1.01 | 0.0 | 3 | 965 | narración | narración | oracion_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| **media** | | | 19.09 | 0.99 | 39.26 | 1.14 | 0.23 | 0.32 | 0.38 | 0.48 | 0.04 | | | | | |
| **σ** | | | 1.47 | 0.28 | 9.82 | 0.12 | 0.13 | 0.26 | 0.12 | 0.29 | 0.12 | | | | | |
| **referencia humana** | | | 24.8 | 0.64 | 98.2 | 0.34 | 0.0 | 0.85 | 1.7 | 0.0 | 2.54 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- quizá: 4
- apenas: 3
- acaso: 3
- aguardar: 2
- porfiar: 1

## Léxico y cautelas por capítulo

- cap-00: léxico quizá×1, apenas×1, aguardar×1 · cautelas quizá×1, casi×2
- cap-01: léxico quizá×1 · cautelas quizá×1, parecía×1, casi×1
- cap-02: léxico acaso×1, apenas×1 · cautelas acaso×1
- cap-03: léxico acaso×1, porfiar×1 · cautelas acaso×1
- cap-04: léxico quizá×1, aguardar×1 · cautelas quizá×1, parecía×1
- cap-05: léxico quizá×1, apenas×1 · cautelas quizá×1, casi×1
- cap-06: léxico acaso×1 · cautelas acaso×1, parecía×1, casi×1
