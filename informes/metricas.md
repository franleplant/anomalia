# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 5018 | 1.05 | 18.7 | 0.73 | 45.6 | 0.91 | 0.05 | 0.4 | 0.4 | 0.6 | 0.0 | 5 | 273 | narración | narración | oracion_media↑, ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↓, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-01 | 3082 | 0.77 | 12.3 | 0.66 | 25.0 | 0.94 | 0.19 | 0.32 | 0.0 | 0.32 | 0.0 | 3 | 479 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-02 | 2991 | 0.71 | 11.8 | 0.62 | 20.0 | 1.02 | 0.22 | 0.33 | 0.0 | 0.67 | 0.0 | 4 | 613 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-03 | 2485 | 0.65 | 11.7 | 0.65 | 19.2 | 1.08 | 0.41 | 0.4 | 0.4 | 0.81 | 0.4 | 5 | 209 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, mente_1k↑, ref:mente_1k↓, extensión<70% |
| cap-04 | 2975 | 0.71 | 12.0 | 0.63 | 19.8 | 1.12 | 0.37 | 0.34 | 0.0 | 0.0 | 0.0 | 4 | 410 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-05 | 3012 | 0.7 | 13.1 | 0.6 | 18.4 | 1.02 | 0.35 | 0.33 | 0.0 | 0.0 | 0.0 | 4 | 374 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-06 | 2053 | 0.73 | 14.2 | 0.61 | 34.2 | 0.69 | 0.06 | 0.0 | 0.49 | 0.49 | 0.0 | 3 | 513 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, dialogo↓, ref:similes_1k↓, lexico_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-07 | 3106 | 0.74 | 11.5 | 0.65 | 18.2 | 1.03 | 0.25 | 0.0 | 0.32 | 0.0 | 0.0 | 3 | 458 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-08 | 1995 | 0.71 | 10.9 | 0.61 | 17.2 | 0.94 | 0.29 | 0.0 | 0.0 | 0.5 | 0.0 | 3 | 567 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-09 | 2127 | 0.71 | 13.3 | 0.6 | 21.4 | 1.11 | 0.28 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 599 | narración | documento+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-10 | 2509 | 0.78 | 12.0 | 0.59 | 22.6 | 0.97 | 0.28 | 0.4 | 0.0 | 0.4 | 0.4 | 4 | 333 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-11 | 1815 | 0.65 | 9.9 | 0.58 | 14.6 | 0.84 | 0.43 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 404 | narración | narración | oracion_media↓, ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-12 | 2239 | 0.75 | 12.9 | 0.59 | 18.9 | 1.13 | 0.41 | 1.34 | 0.0 | 0.0 | 0.0 | 4 | 221 | diálogo | diálogo+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-13 | 2765 | 0.7 | 11.9 | 0.7 | 24.7 | 1.0 | 0.22 | 0.0 | 0.0 | 0.36 | 0.36 | 5 | 377 | narración | diálogo+corta | ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-14 | 1933 | 0.74 | 13.2 | 0.61 | 26.1 | 1.0 | 0.18 | 0.52 | 0.52 | 0.52 | 0.0 | 4 | 164 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, lexico_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-15 | 2223 | 0.74 | 12.4 | 0.66 | 26.1 | 0.93 | 0.36 | 0.0 | 0.0 | 0.0 | 0.45 | 4 | 367 | diálogo | documento+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-16 | 2999 | 0.6 | 12.3 | 0.59 | 18.7 | 1.05 | 0.43 | 0.0 | 0.0 | 1.0 | 0.0 | 3 | 644 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓, extensión<70% |
| cap-17 | 3531 | 0.71 | 13.5 | 0.56 | 19.4 | 1.06 | 0.22 | 0.57 | 0.0 | 0.0 | 0.0 | 4 | 562 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-18 | 4008 | 0.73 | 12.6 | 0.66 | 28.4 | 0.87 | 0.15 | 0.0 | 0.0 | 0.25 | 0.25 | 5 | 506 | documento | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-19 | 4294 | 0.66 | 14.5 | 0.59 | 25.2 | 0.95 | 0.31 | 0.47 | 0.0 | 0.23 | 0.0 | 4 | 669 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-20 | 3191 | 0.64 | 12.7 | 0.6 | 20.8 | 1.01 | 0.36 | 0.31 | 0.0 | 0.0 | 0.0 | 4 | 733 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-21 | 3012 | 0.7 | 15.0 | 0.55 | 24.3 | 1.09 | 0.19 | 1.0 | 0.33 | 0.0 | 0.0 | 4 | 550 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-22 | 3958 | 0.64 | 12.8 | 0.62 | 36.0 | 0.83 | 0.09 | 0.0 | 0.25 | 0.0 | 0.0 | 3 | 801 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-23 | 3758 | 0.63 | 13.2 | 0.57 | 20.1 | 1.03 | 0.29 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 651 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-24 | 3135 | 0.57 | 13.2 | 0.61 | 25.9 | 1.05 | 0.23 | 0.0 | 0.0 | 0.32 | 0.0 | 3 | 973 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-25 | 2610 | 0.58 | 15.0 | 0.61 | 20.2 | 1.71 | 0.48 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 372 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-26 | 4261 | 0.64 | 12.6 | 0.62 | 27.3 | 0.85 | 0.26 | 0.23 | 0.23 | 0.23 | 0.23 | 3 | 588 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-27 | 3308 | 0.74 | 14.5 | 0.64 | 23.3 | 1.15 | 0.32 | 0.3 | 0.0 | 0.0 | 0.0 | 3 | 957 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-28 | 3327 | 0.6 | 14.7 | 0.64 | 20.2 | 1.03 | 0.34 | 0.0 | 0.3 | 0.3 | 0.0 | 3 | 921 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-29 | 3089 | 0.62 | 12.4 | 0.6 | 23.4 | 1.01 | 0.4 | 0.65 | 0.0 | 0.0 | 0.0 | 4 | 158 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-30 | 4051 | 0.74 | 13.2 | 0.52 | 23.7 | 1.08 | 0.37 | 0.0 | 0.49 | 0.25 | 0.0 | 3 | 1169 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, lexico_1k↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-31 | 2886 | 0.64 | 13.8 | 0.55 | 20.6 | 1.02 | 0.43 | 0.35 | 0.0 | 0.35 | 0.0 | 4 | 515 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-32 | 3813 | 0.64 | 13.1 | 0.58 | 31.5 | 0.93 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 798 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-33 | 4051 | 0.62 | 12.6 | 0.62 | 27.7 | 0.93 | 0.3 | 0.49 | 0.0 | 0.0 | 0.0 | 3 | 677 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-34 | 4008 | 0.67 | 11.6 | 0.58 | 20.0 | 1.02 | 0.19 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 321 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-35 | 2902 | 0.66 | 12.8 | 0.53 | 22.5 | 0.81 | 0.33 | 0.34 | 0.0 | 0.0 | 0.0 | 4 | 605 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-36 | 2669 | 0.64 | 12.8 | 0.51 | 21.0 | 0.87 | 0.37 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 308 | documento | narración | ref:oracion_media↓, oracion_cv↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-37 | 4025 | 0.73 | 13.7 | 0.58 | 27.9 | 0.87 | 0.26 | 0.5 | 0.25 | 0.0 | 0.0 | 4 | 415 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-38 | 3076 | 0.68 | 12.5 | 0.6 | 22.4 | 0.95 | 0.18 | 0.33 | 0.33 | 0.0 | 0.0 | 4 | 641 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| cap-99 | 2522 | 0.68 | 12.4 | 0.66 | 27.4 | 0.83 | 0.2 | 0.79 | 0.0 | 0.4 | 0.0 | 2 | 837 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:lexico_1k↓, ref:mente_1k↓, extensión<70% |
| **media** | | | 12.98 | 0.61 | 23.75 | 0.99 | 0.28 | 0.27 | 0.11 | 0.2 | 0.05 | | | | | |
| **σ** | | | 1.42 | 0.05 | 5.75 | 0.15 | 0.11 | 0.31 | 0.17 | 0.26 | 0.13 | | | | | |
| **referencia humana** | | | 24.8 | 0.58 | 122.5 | 0.53 | 0.0 | 1.17 | 1.17 | 0.0 | 3.5 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- acaso: 3
- consignar: 3
- quizá: 2
- umbral: 2
- harto: 2
- aguardar: 1
- crepúsculo: 1

## Léxico y cautelas por capítulo

- cap-00: léxico quizá×1, aguardar×1 · cautelas quizá×1, casi×2
- cap-01: léxico - · cautelas casi×1
- cap-02: léxico - · cautelas casi×2
- cap-03: léxico acaso×1 · cautelas acaso×1, casi×1
- cap-06: léxico acaso×1 · cautelas acaso×1
- cap-07: léxico umbral×1 · cautelas -
- cap-08: léxico - · cautelas casi×1
- cap-10: léxico - · cautelas casi×1
- cap-13: léxico - · cautelas casi×1
- cap-14: léxico quizá×1 · cautelas quizá×1
- cap-16: léxico - · cautelas casi×3
- cap-18: léxico - · cautelas parecía×1
- cap-19: léxico - · cautelas casi×1
- cap-21: léxico harto×1 · cautelas -
- cap-22: léxico umbral×1 · cautelas -
- cap-24: léxico - · cautelas casi×1
- cap-26: léxico crepúsculo×1 · cautelas casi×1
- cap-28: léxico consignar×1 · cautelas casi×1
- cap-30: léxico harto×1, consignar×1 · cautelas casi×1
- cap-31: léxico - · cautelas casi×1
- cap-37: léxico consignar×1 · cautelas -
- cap-38: léxico acaso×1 · cautelas -
- cap-99: léxico - · cautelas parecía×1
