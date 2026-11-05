# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 5055 | 1.05 | 18.6 | 0.75 | 45.9 | 0.91 | 0.05 | 0.4 | 0.59 | 0.59 | 0.0 | 5 | 273 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-01 | 4468 | 0.89 | 18.8 | 0.83 | 44.2 | 0.93 | 0.16 | 0.45 | 0.67 | 0.67 | 0.0 | 4 | 770 | narración | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-02 | 4655 | 0.9 | 22.8 | 0.84 | 26.1 | 1.28 | 0.2 | 0.22 | 0.65 | 0.65 | 0.0 | 4 | 364 | documento | diálogo | ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-03 | 4084 | 0.89 | 18.8 | 0.73 | 31.6 | 0.99 | 0.35 | 0.0 | 0.49 | 0.74 | 0.25 | 4 | 637 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓, léxico:acaso×2 |
| **media** | | | 19.75 | 0.79 | 36.95 | 1.03 | 0.19 | 0.27 | 0.6 | 0.66 | 0.06 | | | | | |
| **σ** | | | 2.04 | 0.06 | 9.64 | 0.17 | 0.12 | 0.2 | 0.08 | 0.06 | 0.12 | | | | | |
| **referencia humana** | | | 24.8 | 0.64 | 98.2 | 0.34 | 0.0 | 0.85 | 1.7 | 0.0 | 2.54 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- acaso: 4
- quizá: 3
- apenas: 1
- aguardar: 1
- consignar: 1
- zaguán: 1

## Léxico y cautelas por capítulo

- cap-00: léxico quizá×1, apenas×1, aguardar×1 · cautelas quizá×1, casi×2
- cap-01: léxico acaso×1, quizá×1, consignar×1 · cautelas acaso×1, quizá×1, casi×1
- cap-02: léxico acaso×1, quizá×1, zaguán×1 · cautelas acaso×1, quizá×1, parecía×1
- cap-03: léxico acaso×2 · cautelas acaso×2, casi×1
