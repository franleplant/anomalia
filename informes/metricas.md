# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 5055 | 1.05 | 18.6 | 0.75 | 45.9 | 0.91 | 0.05 | 0.4 | 0.59 | 0.59 | 0.0 | 5 | 273 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑ |
| cap-01 | 4993 | 1.0 | 17.7 | 0.82 | 28.8 | 1.24 | 0.33 | 0.2 | 0.2 | 0.6 | 0.0 | 4 | 633 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑ |
| cap-02 | 5533 | 0.99 | 19.4 | 1.32 | 37.9 | 1.22 | 0.17 | 0.54 | 0.36 | 0.18 | 0.0 | 7 | 99 | documento | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓ |
| cap-03 | 4526 | 0.87 | 19.4 | 1.44 | 35.6 | 1.21 | 0.34 | 0.44 | 0.44 | 0.22 | 0.0 | 5 | 547 | diálogo | documento | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓ |
| cap-04 | 4492 | 0.94 | 18.3 | 0.81 | 34.3 | 1.07 | 0.31 | 0.67 | 0.45 | 0.45 | 0.0 | 5 | 566 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:cautelas_1k↑ |
| **media** | | | 18.68 | 1.03 | 36.5 | 1.13 | 0.24 | 0.45 | 0.41 | 0.41 | 0.0 | | | | | |
| **σ** | | | 0.73 | 0.33 | 6.23 | 0.14 | 0.13 | 0.17 | 0.14 | 0.2 | 0.0 | | | | | |
| **referencia humana** | | | 24.8 | 0.64 | 98.2 | 0.34 | 0.0 | 0.85 | 1.7 | 0.0 | 2.54 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- quizá: 3
- apenas: 2
- aguardar: 2
- acaso: 2
- porfiar: 1

## Léxico y cautelas por capítulo

- cap-00: léxico quizá×1, apenas×1, aguardar×1 · cautelas quizá×1, casi×2
- cap-01: léxico quizá×1 · cautelas quizá×1, parecía×1, casi×1
- cap-02: léxico acaso×1, apenas×1 · cautelas acaso×1
- cap-03: léxico acaso×1, porfiar×1 · cautelas acaso×1
- cap-04: léxico quizá×1, aguardar×1 · cautelas quizá×1, parecía×1
