# Métricas

Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) en la narración; tasas por 1.000 palabras.

| ID | palabras | vs_objetivo | oracion_media | oracion_cv | parrafo_media | parrafo_cv | dialogo | similes_1k | lexico_1k | cautelas_1k | mente_1k | escenas | escena_min | apertura | cierre | alertas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cap-00 | 4407 | 0.98 | 16.2 | 0.57 | 36.4 | 0.82 | 0.06 | 0.45 | 0.0 | 0.23 | 0.0 | 5 | 290 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-01 | 2251 | 0.83 | 13.9 | 0.64 | 26.5 | 1.0 | 0.25 | 0.0 | 0.0 | 0.44 | 0.0 | 3 | 242 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-02 | 3006 | 1.16 | 12.5 | 0.59 | 21.4 | 1.07 | 0.23 | 1.0 | 0.0 | 0.0 | 0.0 | 4 | 660 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-03 | 2181 | 0.99 | 12.7 | 0.57 | 18.8 | 0.98 | 0.46 | 0.46 | 0.0 | 0.46 | 0.0 | 5 | 226 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-04 | 2785 | 1.07 | 13.2 | 0.58 | 21.9 | 1.15 | 0.34 | 0.36 | 0.0 | 0.0 | 0.0 | 4 | 487 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-05 | 3283 | 0.99 | 13.6 | 0.6 | 20.4 | 0.94 | 0.39 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 226 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-06 | 2175 | 1.09 | 14.7 | 0.56 | 36.8 | 0.68 | 0.07 | 0.0 | 0.0 | 0.46 | 0.0 | 3 | 538 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, parrafo_cv↓, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-07 | 3604 | 1.13 | 12.6 | 0.61 | 22.4 | 0.96 | 0.32 | 0.28 | 0.0 | 0.0 | 0.0 | 4 | 456 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-08 | 2372 | 1.48 | 14.4 | 0.59 | 24.9 | 1.22 | 0.29 | 0.0 | 0.0 | 0.42 | 0.0 | 4 | 333 | documento | narración | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-09 | 2514 | 1.32 | 14.6 | 0.58 | 26.4 | 1.2 | 0.29 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 698 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-10 | 2876 | 1.37 | 13.5 | 0.58 | 32.3 | 0.87 | 0.19 | 0.35 | 0.0 | 0.35 | 0.0 | 5 | 270 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-11 | 1991 | 1.17 | 10.2 | 0.63 | 14.5 | 0.99 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 193 | narración | narración | oracion_media↓, ref:oracion_media↓, parrafo_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-12 | 2529 | 1.69 | 13.7 | 0.63 | 25.5 | 1.21 | 0.41 | 1.19 | 0.0 | 0.4 | 0.0 | 5 | 74 | diálogo | diálogo+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, parrafo_cv↑, ref:parrafo_cv↑, ref:dialogo↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-13 | 4149 | 1.48 | 13.8 | 0.65 | 28.0 | 0.99 | 0.28 | 0.0 | 0.0 | 0.0 | 0.24 | 4 | 412 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓, extensión>120% |
| cap-14 | 2263 | 1.26 | 14.5 | 0.62 | 29.3 | 0.98 | 0.16 | 0.89 | 0.89 | 0.89 | 0.0 | 4 | 194 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, lexico_1k↑, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓, extensión>120% |
| cap-15 | 2623 | 1.19 | 14.3 | 0.65 | 30.1 | 1.04 | 0.34 | 0.0 | 0.38 | 0.76 | 0.38 | 4 | 399 | diálogo | documento+pregunta+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, mente_1k↑, ref:mente_1k↓ |
| cap-16 | 2599 | 0.96 | 12.9 | 0.76 | 20.3 | 1.05 | 0.44 | 0.39 | 0.0 | 0.39 | 0.0 | 3 | 591 | diálogo | narración | ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-17 | 2672 | 1.21 | 15.3 | 0.51 | 26.4 | 1.04 | 0.21 | 0.37 | 0.0 | 0.75 | 0.0 | 1 | 2669 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, cautelas_1k↑, ref:cautelas_1k↑, ref:mente_1k↓, extensión>120% |
| cap-18 | 3333 | 1.08 | 12.2 | 0.73 | 25.4 | 0.92 | 0.18 | 0.3 | 0.0 | 0.3 | 0.3 | 5 | 369 | documento | diálogo+corta | ref:oracion_media↓, oracion_cv↑, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-19 | 4220 | 1.26 | 15.9 | 0.55 | 29.9 | 1.01 | 0.3 | 0.95 | 0.0 | 0.47 | 0.0 | 4 | 774 | narración | documento+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-20 | 3122 | 1.16 | 13.7 | 0.55 | 21.1 | 0.96 | 0.42 | 0.0 | 0.0 | 0.0 | 0.32 | 4 | 608 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, mente_1k↑, ref:mente_1k↓ |
| cap-21 | 2844 | 1.14 | 15.0 | 0.54 | 24.7 | 1.09 | 0.24 | 0.7 | 0.7 | 0.35 | 0.0 | 4 | 640 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, lexico_1k↑, ref:mente_1k↓ |
| cap-22 | 3974 | 1.07 | 14.5 | 0.61 | 37.5 | 0.86 | 0.09 | 0.5 | 0.25 | 0.25 | 0.0 | 3 | 733 | narración | narración | ref:oracion_media↓, parrafo_media↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-23 | 3259 | 1.3 | 15.1 | 0.64 | 22.5 | 1.02 | 0.38 | 0.0 | 0.0 | 0.0 | 0.0 | 5 | 378 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-24 | 2511 | 0.9 | 14.0 | 0.63 | 22.8 | 0.93 | 0.28 | 0.0 | 0.0 | 0.0 | 0.0 | 3 | 762 | documento | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-25 | 1890 | 0.99 | 13.6 | 0.6 | 20.7 | 0.94 | 0.44 | 0.0 | 0.0 | 0.0 | 0.0 | 4 | 251 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-26 | 4242 | 1.37 | 13.6 | 0.56 | 26.7 | 0.82 | 0.28 | 0.0 | 0.24 | 0.24 | 0.0 | 3 | 524 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-27 | 3149 | 1.02 | 14.1 | 0.61 | 21.8 | 1.1 | 0.46 | 0.32 | 0.0 | 0.64 | 0.0 | 3 | 740 | diálogo | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:cautelas_1k↑, ref:mente_1k↓ |
| cap-28 | 3230 | 1.15 | 13.3 | 0.67 | 23.4 | 0.91 | 0.46 | 0.31 | 0.93 | 0.0 | 0.0 | 3 | 905 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, lexico_1k↑, ref:mente_1k↓, léxico:consignar×2 |
| cap-29 | 3423 | 1.14 | 11.9 | 0.68 | 26.7 | 1.03 | 0.34 | 0.29 | 0.0 | 0.29 | 0.0 | 4 | 65 | narración | diálogo+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-30 | 3587 | 1.12 | 13.9 | 0.53 | 28.4 | 1.0 | 0.34 | 0.0 | 0.28 | 0.28 | 0.0 | 3 | 1041 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-31 | 3448 | 1.23 | 15.7 | 0.68 | 23.9 | 1.03 | 0.54 | 1.16 | 0.0 | 0.0 | 0.0 | 4 | 506 | narración | diálogo | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, dialogo↑, ref:dialogo↑, similes_1k↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-32 | 3926 | 1.03 | 15.2 | 0.55 | 34.1 | 0.88 | 0.16 | 0.0 | 0.0 | 0.25 | 0.0 | 3 | 930 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-33 | 4483 | 1.28 | 15.1 | 0.62 | 29.9 | 0.93 | 0.28 | 0.89 | 0.0 | 0.0 | 0.0 | 4 | 739 | diálogo | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-34 | 4170 | 1.1 | 13.9 | 0.57 | 26.5 | 0.98 | 0.2 | 0.0 | 0.0 | 0.24 | 0.0 | 6 | 393 | narración | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-37 | 5587 | 1.23 | 14.1 | 0.57 | 28.5 | 0.87 | 0.33 | 0.18 | 0.18 | 0.0 | 0.0 | 5 | 188 | narración | narración | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| cap-38 | 3771 | 1.08 | 13.1 | 0.58 | 21.9 | 0.97 | 0.27 | 0.27 | 0.0 | 0.0 | 0.0 | 6 | 193 | diálogo | narración+corta | ref:oracion_media↓, ref:parrafo_media↓, ref:parrafo_cv↑, ref:dialogo↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓ |
| cap-99 | 2679 | 1.25 | 14.7 | 0.71 | 28.5 | 0.89 | 0.21 | 0.37 | 0.0 | 0.0 | 0.0 | 2 | 885 | documento | narración | ref:oracion_media↓, ref:oracion_cv↑, ref:parrafo_media↓, ref:parrafo_cv↑, ref:similes_1k↓, ref:lexico_1k↓, ref:mente_1k↓, extensión>120% |
| **media** | | | 13.93 | 0.61 | 25.98 | 0.98 | 0.3 | 0.32 | 0.1 | 0.23 | 0.03 | | | | | |
| **σ** | | | 1.18 | 0.06 | 5.11 | 0.11 | 0.12 | 0.36 | 0.24 | 0.25 | 0.1 | | | | | |
| **referencia humana** | | | 24.8 | 0.58 | 122.5 | 0.53 | 0.0 | 1.17 | 1.17 | 0.0 | 3.5 | | | | | |

## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)

- umbral: 3
- consignar: 3
- acaso: 2
- quizá: 2
- harto: 2

## Léxico y cautelas por capítulo

- cap-00: léxico - · cautelas casi×1
- cap-01: léxico - · cautelas casi×1
- cap-03: léxico - · cautelas casi×1
- cap-06: léxico - · cautelas parecía×1
- cap-08: léxico - · cautelas casi×1
- cap-10: léxico - · cautelas casi×1
- cap-12: léxico - · cautelas casi×1
- cap-14: léxico acaso×1, quizá×1 · cautelas acaso×1, quizá×1
- cap-15: léxico quizá×1 · cautelas quizá×1, casi×1
- cap-16: léxico - · cautelas casi×1
- cap-17: léxico - · cautelas casi×2
- cap-18: léxico - · cautelas casi×1
- cap-19: léxico - · cautelas tal vez×1, casi×1
- cap-21: léxico harto×1, umbral×1 · cautelas casi×1
- cap-22: léxico umbral×1 · cautelas casi×1
- cap-26: léxico acaso×1 · cautelas casi×1
- cap-27: léxico - · cautelas parecía×1, casi×1
- cap-28: léxico consignar×2, umbral×1 · cautelas -
- cap-29: léxico - · cautelas casi×1
- cap-30: léxico harto×1 · cautelas casi×1
- cap-32: léxico - · cautelas casi×1
- cap-34: léxico - · cautelas casi×1
- cap-37: léxico consignar×1 · cautelas -
