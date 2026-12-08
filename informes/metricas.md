# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 4445 | 0.99 | 16.4 | 0.58 | 36.7 | 0.82 | 0.06 | 0.45 | 0.0 | 0.23 | 0.0 | 5 | 294 | narración | narración | oracion_media↑, ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-01 | 2510 | 0.93 | 13.8 | 0.67 | 28.5 | 0.89 | 0.23 | 0.0 | 0.0 | 0.4 | 0.0 | 4 | 265 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-02 | 3056 | 1.18 | 12.3 | 0.59 | 20.5 | 1.09 | 0.23 | 0.66 | 0.0 | 0.66 | 0.0 | 4 | 675 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-03 | 2240 | 1.02 | 13.2 | 0.59 | 19.5 | 0.99 | 0.46 | 0.45 | 0.0 | 0.45 | 0.0 | 5 | 226 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-04 | 2887 | 1.11 | 13.9 | 0.59 | 22.9 | 1.25 | 0.33 | 0.35 | 0.0 | 0.0 | 0.0 | 4 | 533 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-05 | 3398 | 1.03 | 13.7 | 0.57 | 20.9 | 0.96 | 0.39 | 0.0 | 0.29 | 0.29 | 0.0 | 4 | 274 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-06 | 2220 | 1.11 | 15.0 | 0.6 | 37.6 | 0.68 | 0.07 | 0.0 | 0.0 | 0.45 | 0.0 | 3 | 541 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, parrafo_cv↓, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-07 | 2877 | 0.9 | 11.2 | 0.59 | 18.9 | 0.86 | 0.34 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 490 | diálogo | narración+corta | oracion_media↓, ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-08 | 2015 | 1.26 | 12.8 | 0.61 | 21.4 | 1.2 | 0.28 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 481 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-09 | 2256 | 1.19 | 13.6 | 0.54 | 23.0 | 1.12 | 0.3 | 0.44 | 0.0 | 0.0 | 0.0 | 3 | 602 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-10 | 2361 | 1.12 | 12.9 | 0.65 | 28.8 | 0.94 | 0.2 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 295 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-11 | 1671 | 0.98 | 10.5 | 0.62 | 13.7 | 0.91 | 0.44 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 410 | narración | narración | oracion_media↓, ref:oracion_media↓, parrafo_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-12 | 1818 | 1.21 | 13.8 | 0.63 | 21.6 | 1.34 | 0.35 | 1.65 | 0.0 | 0.0 | 0.0 | 4 | 215 | diálogo | diálogo+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-13 | 4177 | 1.49 | 13.9 | 0.66 | 28.4 | 1.01 | 0.29 | 0.0 | 0.0 | 0.0 | 0.24 | 4 | 420 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-14 | 2302 | 1.28 | 14.3 | 0.64 | 29.8 | 1.01 | 0.16 | 0.87 | 0.87 | 1.31 | 0.0 | 4 | 194 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, lexico_1k↑, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓, extensión>120% |
| cap-15 | 2118 | 0.96 | 12.8 | 0.62 | 25.2 | 0.94 | 0.34 | 0.0 | 0.0 | 0.0 | 0.47 | 4 | 350 | diálogo | documento+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-16 | 2660 | 0.99 | 13.2 | 0.8 | 20.8 | 1.09 | 0.43 | 0.38 | 0.0 | 0.38 | 0.0 | 3 | 623 | diálogo | narración | ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-17 | 2740 | 1.25 | 15.6 | 0.53 | 27.1 | 1.07 | 0.21 | 0.37 | 0.0 | 0.73 | 0.0 | 1 | 2737 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓, extensión>120% |
| cap-18 | 3415 | 1.1 | 12.5 | 0.75 | 25.7 | 0.93 | 0.18 | 0.29 | 0.0 | 0.0 | 0.29 | 5 | 369 | documento | diálogo+corta | ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-19 | 3742 | 1.12 | 14.7 | 0.55 | 27.1 | 0.94 | 0.32 | 0.8 | 0.27 | 0.54 | 0.0 | 4 | 609 | narración | documento+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-20 | 3308 | 1.23 | 13.8 | 0.56 | 22.2 | 1.0 | 0.41 | 0.0 | 0.0 | 0.0 | 0.3 | 4 | 653 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓, extensión>120% |
| cap-21 | 2900 | 1.16 | 14.8 | 0.53 | 25.0 | 1.1 | 0.23 | 0.69 | 0.69 | 0.35 | 0.0 | 4 | 641 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, lexico_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-22 | 4030 | 1.09 | 14.8 | 0.61 | 38.0 | 0.86 | 0.09 | 0.5 | 0.25 | 0.25 | 0.0 | 3 | 747 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-23 | 3396 | 1.36 | 15.0 | 0.64 | 23.2 | 1.02 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 5 | 384 | diálogo | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-24 | 2935 | 1.05 | 14.7 | 0.63 | 26.7 | 0.99 | 0.25 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 897 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-25 | 1929 | 1.02 | 13.8 | 0.6 | 20.9 | 0.98 | 0.44 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 261 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-26 | 4354 | 1.4 | 14.0 | 0.57 | 27.5 | 0.82 | 0.28 | 0.0 | 0.23 | 0.23 | 0.0 | 3 | 523 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-27 | 3310 | 1.07 | 14.2 | 0.58 | 23.0 | 1.13 | 0.46 | 0.6 | 0.0 | 0.3 | 0.0 | 3 | 757 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-28 | 3361 | 1.2 | 13.9 | 0.69 | 24.3 | 0.98 | 0.45 | 0.3 | 0.89 | 0.0 | 0.0 | 3 | 913 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, lexico_1k↑, ref:mente_1k↓, léxico:consignar×2 |
| cap-29 | 3550 | 1.18 | 12.2 | 0.71 | 28.2 | 1.06 | 0.33 | 0.28 | 0.0 | 0.28 | 0.28 | 4 | 56 | narración | diálogo+corta | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-30 | 3649 | 1.14 | 13.9 | 0.52 | 28.5 | 1.0 | 0.34 | 0.0 | 0.27 | 0.27 | 0.0 | 3 | 1060 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-31 | 3639 | 1.3 | 15.4 | 0.66 | 24.9 | 1.04 | 0.53 | 1.1 | 0.0 | 0.27 | 0.0 | 4 | 570 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↑, ref:dialogo↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-32 | 4074 | 1.07 | 15.3 | 0.57 | 35.4 | 0.9 | 0.15 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 950 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-33 | 4606 | 1.32 | 15.2 | 0.61 | 30.5 | 0.92 | 0.27 | 0.87 | 0.0 | 0.0 | 0.0 | 4 | 735 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-34 | 4355 | 1.15 | 14.1 | 0.58 | 27.6 | 1.07 | 0.2 | 0.0 | 0.0 | 0.23 | 0.0 | 6 | 468 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-37 | 5713 | 1.26 | 14.5 | 0.62 | 29.3 | 0.9 | 0.32 | 0.18 | 0.18 | 0.0 | 0.0 | 5 | 188 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-38 | 3923 | 1.12 | 13.3 | 0.56 | 22.7 | 1.02 | 0.26 | 0.0 | 0.0 | 0.0 | 0.0 | 6 | 201 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-99 | 2857 | 1.33 | 15.3 | 0.73 | 30.4 | 1.02 | 0.2 | 0.35 | 0.0 | 0.0 | 0.0 | 2 | 925 | documento | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| **media** | | | 13.9 | 0.61 | 25.96 | 1.0 | 0.3 | 0.3 | 0.1 | 0.2 | 0.04 | | | | | |
| **σ** | | | 1.21 | 0.06 | 5.32 | 0.12 | 0.12 | 0.39 | 0.23 | 0.28 | 0.11 | | | | | |
| **referencia humana** | | | 24.8 | 0.58 | 122.5 | 0.53 | 0.0 | 1.17 | 1.17 | 0.0 | 3.5 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- quizá: 3
- umbral: 3
- consignar: 3
- acaso: 2
- harto: 2

## Léxico y cautelas por capítulo

- cap-00: léxico - · cautelas casi×1
- cap-01: léxico - · cautelas casi×1
- cap-02: léxico - · cautelas casi×2
- cap-03: léxico - · cautelas casi×1
- cap-05: léxico quizá×1 · cautelas quizá×1
- cap-06: léxico - · cautelas parecía×1
- cap-14: léxico acaso×1, quizá×1 · cautelas acaso×1, quizá×1, parecía×1
- cap-16: léxico - · cautelas casi×1
- cap-17: léxico - · cautelas casi×2
- cap-19: léxico quizá×1 · cautelas quizá×1, casi×1
- cap-21: léxico harto×1, umbral×1 · cautelas casi×1
- cap-22: léxico umbral×1 · cautelas casi×1
- cap-26: léxico acaso×1 · cautelas casi×1
- cap-27: léxico - · cautelas parecía×1
- cap-28: léxico consignar×2, umbral×1 · cautelas -
- cap-29: léxico - · cautelas casi×1
- cap-30: léxico harto×1 · cautelas casi×1
- cap-31: léxico - · cautelas casi×1
- cap-34: léxico - · cautelas casi×1
- cap-37: léxico consignar×1 · cautelas -
