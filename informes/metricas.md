# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 5055 | 1.05 | 18.6 | 0.75 | 45.9 | 0.91 | 0.05 | 0.4 | 0.59 | 0.59 | 0.0 | 5 | 273 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑ |
| cap-01 | 4993 | 1.0 | 17.7 | 0.82 | 28.8 | 1.24 | 0.33 | 0.2 | 0.2 | 0.6 | 0.0 | 4 | 633 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑ |
| cap-02 | 5533 | 0.99 | 19.4 | 1.32 | 37.9 | 1.22 | 0.17 | 0.54 | 0.36 | 0.18 | 0.0 | 7 | 99 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓ |
| cap-03 | 4507 | 0.87 | 19.3 | 1.44 | 35.5 | 1.2 | 0.34 | 0.44 | 0.44 | 0.22 | 0.0 | 5 | 540 | diálogo | documento | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓ |
| **media** | | | 18.75 | 1.08 | 37.02 | 1.14 | 0.22 | 0.4 | 0.4 | 0.4 | 0.0 | | | | | |
| **σ** | | | 0.79 | 0.35 | 7.06 | 0.16 | 0.14 | 0.14 | 0.16 | 0.23 | 0.0 | | | | | |
| **referencia humana** | | | 24.8 | 0.64 | 98.2 | 0.34 | 0.0 | 0.85 | 1.7 | 0.0 | 2.54 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- quizá: 2
- apenas: 2
- acaso: 2
- aguardar: 1
- porfiar: 1

## Léxico y cautelas por capítulo

- cap-00: léxico quizá×1, apenas×1, aguardar×1 · cautelas quizá×1, casi×2
- cap-01: léxico quizá×1 · cautelas quizá×1, parecía×1, casi×1
- cap-02: léxico acaso×1, apenas×1 · cautelas acaso×1
- cap-03: léxico acaso×1, porfiar×1 · cautelas acaso×1
