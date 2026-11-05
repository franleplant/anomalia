# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 5055 | 1.05 | 18.6 | 0.75 | 45.9 | 0.91 | 0.05 | 0.4 | 0.59 | 0.59 | 0.0 | 5 | 273 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-01 | 4468 | 0.89 | 18.8 | 0.83 | 44.2 | 0.93 | 0.16 | 0.45 | 0.67 | 0.67 | 0.0 | 4 | 770 | narración | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-02 | 4655 | 0.9 | 22.8 | 0.84 | 26.1 | 1.28 | 0.2 | 0.22 | 0.65 | 0.65 | 0.0 | 4 | 364 | documento | diálogo | ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-03 | 4085 | 0.89 | 18.8 | 0.73 | 31.6 | 0.99 | 0.35 | 0.0 | 0.49 | 0.73 | 0.24 | 4 | 637 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, mente_1k↑, ref:mente_1k↓, léxico:acaso×2 |
| cap-04 | 5223 | 0.95 | 19.5 | 0.74 | 32.0 | 1.06 | 0.19 | 0.0 | 1.34 | 0.38 | 0.0 | 6 | 289 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, lexico_1k↑, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-05 | 5760 | 0.96 | 19.1 | 0.86 | 32.5 | 1.14 | 0.26 | 0.17 | 0.52 | 0.52 | 0.0 | 9 | 219 | documento | diálogo | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-06 | 2872 | 0.96 | 23.7 | 0.71 | 54.1 | 0.76 | 0.09 | 0.35 | 0.35 | 0.35 | 0.0 | 3 | 517 | narración | narración | ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-07 | 5286 | 0.91 | 19.1 | 0.88 | 35.7 | 1.1 | 0.19 | 0.38 | 0.57 | 0.76 | 0.0 | 3 | 1279 | diálogo | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| **media** | | | 20.05 | 0.79 | 37.76 | 1.02 | 0.19 | 0.25 | 0.65 | 0.58 | 0.03 | | | | | |
| **σ** | | | 2.01 | 0.07 | 9.36 | 0.16 | 0.09 | 0.18 | 0.3 | 0.15 | 0.08 | | | | | |
| **referencia humana** | | | 24.8 | 0.64 | 98.2 | 0.34 | 0.0 | 0.85 | 1.7 | 0.0 | 2.54 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- acaso: 8
- quizá: 5
- apenas: 4
- aguardar: 2
- consignar: 2
- zaguán: 2
- no sin: 1
- ignorar: 1

## Léxico y cautelas por capítulo

- cap-00: léxico quizá×1, apenas×1, aguardar×1 · cautelas quizá×1, casi×2
- cap-01: léxico acaso×1, quizá×1, consignar×1 · cautelas acaso×1, quizá×1, casi×1
- cap-02: léxico acaso×1, quizá×1, zaguán×1 · cautelas acaso×1, quizá×1, parecía×1
- cap-03: léxico acaso×2 · cautelas acaso×2, casi×1
- cap-04: léxico acaso×1, quizá×1, apenas×1, no sin×1, aguardar×1, ignorar×1, zaguán×1 · cautelas acaso×1, quizá×1
- cap-05: léxico acaso×1, apenas×1, consignar×1 · cautelas acaso×1, parecía×2
- cap-06: léxico acaso×1 · cautelas acaso×1
- cap-07: léxico acaso×1, quizá×1, apenas×1 · cautelas acaso×1, quizá×1, casi×2
