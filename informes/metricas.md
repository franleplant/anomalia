# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 4887 | 1.09 | 18.4 | 0.71 | 44.4 | 0.9 | 0.05 | 0.2 | 0.41 | 0.41 | 0.0 | 5 | 273 | narración | narración | oracion_media↑, ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↓, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-01 | 2799 | 1.04 | 12.9 | 0.65 | 25.2 | 0.86 | 0.22 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 479 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-02 | 2990 | 1.15 | 11.8 | 0.62 | 20.0 | 1.02 | 0.22 | 0.33 | 0.0 | 0.67 | 0.0 | 4 | 613 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-03 | 2412 | 1.1 | 11.6 | 0.66 | 19.9 | 1.07 | 0.4 | 0.42 | 0.42 | 0.83 | 0.0 | 5 | 210 | diálogo | narración+corta | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-04 | 2610 | 1.0 | 11.9 | 0.64 | 17.6 | 1.12 | 0.4 | 0.38 | 0.0 | 0.0 | 0.0 | 4 | 388 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-05 | 3436 | 1.04 | 13.6 | 0.57 | 20.5 | 1.0 | 0.38 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 374 | diálogo | diálogo+pregunta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-06 | 2030 | 1.01 | 14.1 | 0.61 | 33.8 | 0.7 | 0.07 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 493 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↓, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-07 | 3245 | 1.01 | 11.4 | 0.64 | 18.0 | 1.0 | 0.27 | 0.0 | 0.31 | 0.0 | 0.0 | 3 | 533 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-08 | 1827 | 1.14 | 11.4 | 0.57 | 16.6 | 0.98 | 0.31 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 453 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-09 | 2114 | 1.11 | 13.4 | 0.63 | 21.3 | 1.12 | 0.27 | 0.47 | 0.0 | 0.0 | 0.0 | 3 | 621 | narración | documento+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-10 | 2276 | 1.08 | 11.6 | 0.61 | 24.7 | 1.01 | 0.24 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 333 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-11 | 1885 | 0.99 | 9.8 | 0.61 | 14.8 | 0.87 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 563 | narración | narración | oracion_media↓, ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-12 | 1988 | 1.1 | 12.6 | 0.62 | 19.5 | 1.07 | 0.39 | 1.51 | 0.0 | 0.5 | 0.0 | 4 | 231 | diálogo | diálogo+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-13 | 2913 | 1.04 | 11.7 | 0.71 | 23.7 | 1.01 | 0.23 | 0.0 | 0.0 | 0.34 | 0.34 | 5 | 369 | narración | diálogo+corta | ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-14 | 1828 | 1.02 | 12.8 | 0.61 | 25.0 | 0.93 | 0.19 | 1.1 | 0.55 | 0.55 | 0.0 | 4 | 164 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, similes_1k↑, lexico_1k↑, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-15 | 2339 | 1.06 | 12.3 | 0.6 | 26.9 | 0.93 | 0.36 | 0.0 | 0.0 | 0.0 | 0.43 | 4 | 332 | diálogo | documento+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-16 | 2829 | 1.05 | 11.8 | 0.62 | 18.3 | 1.02 | 0.45 | 0.0 | 0.0 | 1.06 | 0.0 | 3 | 603 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-17 | 2914 | 1.12 | 14.7 | 0.54 | 24.1 | 0.91 | 0.24 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 429 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-18 | 3415 | 1.1 | 12.0 | 0.67 | 25.5 | 0.88 | 0.16 | 0.0 | 0.0 | 0.29 | 0.29 | 5 | 451 | documento | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-19 | 3854 | 1.2 | 14.5 | 0.59 | 23.3 | 0.9 | 0.33 | 0.52 | 0.0 | 0.26 | 0.0 | 4 | 624 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-20 | 2874 | 1.06 | 13.2 | 0.62 | 20.0 | 1.18 | 0.39 | 0.35 | 0.0 | 0.0 | 0.0 | 4 | 595 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-21 | 2836 | 1.13 | 14.8 | 0.56 | 26.2 | 1.03 | 0.21 | 1.06 | 0.35 | 0.0 | 0.0 | 4 | 541 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-22 | 3781 | 1.02 | 12.7 | 0.62 | 34.7 | 0.85 | 0.09 | 0.0 | 0.26 | 0.0 | 0.0 | 3 | 807 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-23 | 2704 | 1.08 | 14.9 | 0.58 | 20.9 | 0.9 | 0.31 | 0.0 | 0.0 | 0.0 | 0.0 | 5 | 92 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-24 | 2870 | 1.02 | 12.7 | 0.6 | 23.9 | 0.97 | 0.28 | 0.0 | 0.0 | 0.35 | 0.0 | 3 | 921 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-25 | 1921 | 1.01 | 15.6 | 0.6 | 19.6 | 1.07 | 0.37 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 372 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-26 | 3628 | 1.17 | 11.7 | 0.66 | 26.5 | 0.8 | 0.21 | 0.0 | 0.28 | 0.28 | 0.28 | 3 | 498 | narración | diálogo+corta | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-27 | 3290 | 1.06 | 14.6 | 0.61 | 22.7 | 1.14 | 0.33 | 0.3 | 0.0 | 0.0 | 0.0 | 3 | 929 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-28 | 2783 | 0.99 | 14.2 | 0.65 | 18.9 | 0.9 | 0.41 | 0.0 | 0.0 | 0.36 | 0.0 | 3 | 799 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-29 | 3300 | 1.1 | 11.5 | 0.66 | 23.9 | 1.04 | 0.36 | 0.3 | 0.0 | 0.0 | 0.0 | 4 | 51 | narración | diálogo+corta | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-30 | 3422 | 1.07 | 14.3 | 0.61 | 25.0 | 0.99 | 0.29 | 0.0 | 0.58 | 0.0 | 0.0 | 3 | 1053 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, lexico_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-31 | 3128 | 1.12 | 13.2 | 0.57 | 19.8 | 1.0 | 0.51 | 0.32 | 0.0 | 0.32 | 0.0 | 4 | 511 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-32 | 3779 | 0.99 | 13.1 | 0.57 | 31.5 | 0.92 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 797 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-33 | 3862 | 1.1 | 12.8 | 0.59 | 27.8 | 0.91 | 0.29 | 0.52 | 0.0 | 0.0 | 0.0 | 3 | 687 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-34 | 4244 | 1.12 | 11.6 | 0.59 | 22.8 | 0.97 | 0.17 | 0.0 | 0.0 | 0.24 | 0.0 | 5 | 315 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-35 | 4344 | 1.11 | 13.4 | 0.57 | 22.0 | 0.86 | 0.39 | 0.0 | 0.0 | 0.0 | 0.0 | 2 | 2028 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-37 | 4001 | 1.33 | 13.8 | 0.58 | 29.0 | 0.84 | 0.27 | 0.5 | 0.25 | 0.0 | 0.0 | 4 | 412 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-38 | 3070 | 1.28 | 12.8 | 0.59 | 23.2 | 0.91 | 0.18 | 0.33 | 0.33 | 0.0 | 0.0 | 4 | 638 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-99 | 2522 | 1.17 | 12.4 | 0.66 | 27.4 | 0.83 | 0.2 | 0.79 | 0.0 | 0.4 | 0.0 | 2 | 837 | documento | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:mente_1k↓ |
| **media** | | | 13.02 | 0.61 | 23.82 | 0.96 | 0.28 | 0.24 | 0.1 | 0.18 | 0.03 | | | | | |
| **σ** | | | 1.53 | 0.04 | 5.56 | 0.1 | 0.11 | 0.36 | 0.17 | 0.27 | 0.1 | | | | | |
| **referencia humana** | | | 24.8 | 0.58 | 122.5 | 0.53 | 0.0 | 1.17 | 1.17 | 0.0 | 3.5 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- quizá: 2
- acaso: 2
- umbral: 2
- harto: 2
- consignar: 2
- aguardar: 1
- crepúsculo: 1

## Léxico y cautelas por capítulo

- cap-00: léxico quizá×1, aguardar×1 · cautelas quizá×1, casi×1
- cap-02: léxico - · cautelas casi×2
- cap-03: léxico acaso×1 · cautelas acaso×1, casi×1
- cap-07: léxico umbral×1 · cautelas -
- cap-12: léxico - · cautelas casi×1
- cap-13: léxico - · cautelas casi×1
- cap-14: léxico quizá×1 · cautelas quizá×1
- cap-16: léxico - · cautelas casi×3
- cap-18: léxico - · cautelas parecía×1
- cap-19: léxico - · cautelas casi×1
- cap-21: léxico harto×1 · cautelas -
- cap-22: léxico umbral×1 · cautelas -
- cap-24: léxico - · cautelas casi×1
- cap-26: léxico crepúsculo×1 · cautelas casi×1
- cap-28: léxico - · cautelas casi×1
- cap-30: léxico harto×1, consignar×1 · cautelas -
- cap-31: léxico - · cautelas casi×1
- cap-34: léxico - · cautelas casi×1
- cap-37: léxico consignar×1 · cautelas -
- cap-38: léxico acaso×1 · cautelas -
- cap-99: léxico - · cautelas parecía×1
