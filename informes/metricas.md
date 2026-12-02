# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 4454 | 0.99 | 17.3 | 0.66 | 40.1 | 0.87 | 0.05 | 0.0 | 0.0 | 0.45 | 0.0 | 5 | 263 | narración | narración | oracion_media↑, ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↓, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-01 | 2510 | 0.93 | 12.4 | 0.65 | 24.8 | 0.82 | 0.22 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 321 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-02 | 2736 | 1.05 | 11.8 | 0.56 | 19.1 | 1.0 | 0.23 | 0.37 | 0.0 | 0.73 | 0.0 | 4 | 587 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-03 | 2312 | 1.05 | 12.4 | 0.62 | 18.6 | 0.89 | 0.42 | 0.0 | 0.43 | 0.87 | 0.0 | 5 | 188 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-04 | 2444 | 0.94 | 12.2 | 0.57 | 16.7 | 1.15 | 0.41 | 0.41 | 0.0 | 0.0 | 0.0 | 4 | 367 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-05 | 3209 | 0.97 | 13.4 | 0.53 | 19.4 | 0.99 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 339 | narración | diálogo+pregunta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-06 | 1865 | 0.93 | 13.5 | 0.61 | 31.6 | 0.65 | 0.07 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 450 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↓, dialogo↓, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-07 | 2920 | 0.91 | 11.0 | 0.56 | 18.7 | 0.9 | 0.31 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 467 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-08 | 1634 | 1.02 | 11.2 | 0.59 | 15.7 | 1.02 | 0.33 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 422 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-09 | 2056 | 1.08 | 13.2 | 0.62 | 20.1 | 1.16 | 0.26 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 603 | narración | documento+corta | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-10 | 2194 | 1.04 | 11.5 | 0.63 | 24.6 | 0.93 | 0.25 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 321 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-11 | 1829 | 0.96 | 10.0 | 0.54 | 14.0 | 0.82 | 0.42 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 548 | narración | narración | oracion_media↓, ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-12 | 1914 | 1.06 | 12.7 | 0.62 | 19.5 | 1.04 | 0.39 | 1.57 | 0.0 | 0.52 | 0.0 | 4 | 212 | diálogo | diálogo+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-13 | 2907 | 1.04 | 11.7 | 0.69 | 23.1 | 1.03 | 0.23 | 0.0 | 0.0 | 0.34 | 0.34 | 5 | 343 | narración | diálogo+corta | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-14 | 1740 | 0.97 | 12.7 | 0.59 | 24.1 | 0.91 | 0.2 | 0.58 | 0.58 | 0.58 | 0.0 | 4 | 150 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, lexico_1k↑, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-15 | 2155 | 0.98 | 12.5 | 0.6 | 24.5 | 0.96 | 0.36 | 0.0 | 0.0 | 0.0 | 0.46 | 4 | 329 | diálogo | documento+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-16 | 2692 | 1.0 | 11.4 | 0.61 | 17.3 | 0.99 | 0.47 | 0.0 | 0.0 | 1.12 | 0.0 | 3 | 537 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-17 | 2514 | 0.97 | 15.4 | 0.51 | 20.9 | 0.96 | 0.27 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 107 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-18 | 3266 | 1.05 | 11.6 | 0.68 | 24.7 | 0.82 | 0.18 | 0.0 | 0.0 | 0.0 | 0.31 | 5 | 441 | documento | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-19 | 3658 | 1.14 | 14.0 | 0.56 | 25.9 | 0.89 | 0.32 | 0.55 | 0.0 | 0.27 | 0.0 | 4 | 597 | narración | documento+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-20 | 2749 | 1.02 | 12.9 | 0.58 | 18.4 | 0.97 | 0.41 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 560 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-21 | 2626 | 1.05 | 15.3 | 0.51 | 23.8 | 1.05 | 0.23 | 0.76 | 0.38 | 0.0 | 0.0 | 4 | 493 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-22 | 3657 | 0.99 | 13.2 | 0.59 | 33.8 | 0.87 | 0.1 | 0.0 | 0.27 | 0.0 | 0.0 | 3 | 749 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-23 | 2705 | 1.08 | 14.8 | 0.58 | 19.6 | 0.95 | 0.33 | 0.0 | 0.0 | 0.0 | 0.0 | 5 | 87 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-24 | 2600 | 0.93 | 13.1 | 0.61 | 23.2 | 0.95 | 0.28 | 0.0 | 0.0 | 0.38 | 0.0 | 3 | 763 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-25 | 1731 | 0.91 | 13.8 | 0.62 | 19.6 | 0.94 | 0.38 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 317 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-26 | 3464 | 1.12 | 11.2 | 0.6 | 26.6 | 0.77 | 0.21 | 0.0 | 0.29 | 0.0 | 0.0 | 3 | 445 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-27 | 2882 | 0.93 | 14.4 | 0.6 | 20.9 | 0.99 | 0.4 | 0.35 | 0.0 | 0.35 | 0.0 | 3 | 715 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-28 | 2628 | 0.94 | 12.7 | 0.64 | 18.8 | 0.85 | 0.44 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 811 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-29 | 3089 | 1.03 | 11.1 | 0.68 | 23.9 | 0.97 | 0.36 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 51 | narración | diálogo+corta | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-30 | 3187 | 1.0 | 13.9 | 0.48 | 26.5 | 0.98 | 0.32 | 0.0 | 0.63 | 0.0 | 0.0 | 3 | 948 | narración | diálogo | ref:oracion_media↓, oracion_cv↓, ref:oracion_cv↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, lexico_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-31 | 2820 | 1.01 | 13.3 | 0.52 | 19.3 | 0.95 | 0.52 | 0.35 | 0.35 | 0.35 | 0.0 | 4 | 434 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-32 | 3529 | 0.93 | 13.5 | 0.57 | 29.6 | 0.89 | 0.19 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 752 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-33 | 3862 | 1.1 | 12.6 | 0.58 | 27.6 | 0.9 | 0.28 | 0.26 | 0.0 | 0.0 | 0.0 | 3 | 651 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-34 | 4276 | 1.13 | 12.3 | 0.54 | 23.1 | 1.03 | 0.2 | 0.0 | 0.0 | 0.23 | 0.0 | 6 | 301 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-35 | 3520 | 1.01 | 12.6 | 0.62 | 19.5 | 0.9 | 0.36 | 0.0 | 0.0 | 0.0 | 0.0 | 2 | 1589 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-37 | 3184 | 1.06 | 13.4 | 0.59 | 31.2 | 0.79 | 0.23 | 0.0 | 0.31 | 0.0 | 0.0 | 4 | 259 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-38 | 2175 | 0.91 | 12.5 | 0.53 | 24.1 | 0.89 | 0.21 | 0.0 | 0.46 | 0.0 | 0.0 | 4 | 88 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-99 | 2110 | 0.98 | 11.9 | 0.65 | 24.2 | 0.82 | 0.23 | 0.47 | 0.47 | 0.0 | 0.0 | 2 | 720 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| **media** | | | 12.83 | 0.59 | 23.0 | 0.93 | 0.29 | 0.15 | 0.11 | 0.16 | 0.03 | | | | | |
| **σ** | | | 1.4 | 0.05 | 5.27 | 0.1 | 0.11 | 0.31 | 0.19 | 0.28 | 0.1 | | | | | |
| **referencia humana** | | | 24.8 | 0.58 | 122.5 | 0.53 | 0.0 | 1.17 | 1.17 | 0.0 | 3.5 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- consignar: 4
- acaso: 2
- harto: 2
- quizá: 1
- umbral: 1
- crepúsculo: 1

## Léxico y cautelas por capítulo

- cap-00: léxico - · cautelas casi×2
- cap-02: léxico - · cautelas casi×2
- cap-03: léxico acaso×1 · cautelas acaso×1, casi×1
- cap-12: léxico - · cautelas casi×1
- cap-13: léxico - · cautelas casi×1
- cap-14: léxico quizá×1 · cautelas quizá×1
- cap-16: léxico - · cautelas casi×3
- cap-19: léxico - · cautelas casi×1
- cap-21: léxico harto×1 · cautelas -
- cap-22: léxico umbral×1 · cautelas -
- cap-24: léxico - · cautelas casi×1
- cap-26: léxico crepúsculo×1 · cautelas -
- cap-27: léxico - · cautelas parecía×1
- cap-30: léxico harto×1, consignar×1 · cautelas -
- cap-31: léxico consignar×1 · cautelas casi×1
- cap-34: léxico - · cautelas casi×1
- cap-37: léxico consignar×1 · cautelas -
- cap-38: léxico acaso×1 · cautelas -
- cap-99: léxico consignar×1 · cautelas -
