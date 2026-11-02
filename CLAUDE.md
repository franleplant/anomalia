# Anomalía — reglas del proyecto

## Fuente de verdad
- La biblia (`biblia/`) manda. Si un capítulo contradice la biblia, se corrige el capítulo. La biblia solo cambia por decisión registrada en `decisiones.md`.
- `biblia/estilo.md` gobierna toda la prosa. Si está vacío o dice PENDIENTE, NO se escribe prosa final.

## Flujo
- Fase 0 Biblia → Fase 1 Escaleta → Fase 2 Escritura por Parte → Fase 3 Revisión global → Fase 4 Pulido.
- Pipeline por capítulo: ficha de beats (arquitecto) → dossier (investigador) → chequeo de reglas (guardian-sistema) → borrador (escritor) → continuidad → editor-estilo → lector-critico → vuelve al escritor si hace falta → commit.
- Al cerrar cada Parte: epigrafista escribe los epígrafes de esa Parte; contador-promesas audita el ledger.

## Corrida sin frenos
El libro se escribe de punta a punta sin detenerse a preguntarle a Fran. Nadie frena para esperar respuesta.

- **Puntos de control → informes.** Después de la escaleta completa, al cierre de cada Parte y antes del pulido se escribe `informes/NN-<nombre>.md` (por ejemplo `informes/01-escaleta.md`, `informes/02-parte-1.md`) con: qué se hizo, decisiones tomadas, problemas abiertos, puntajes del lector crítico y qué revisaría Fran primero. Se commitea y se sigue.
- **Decisiones de trama fuera de la biblia.** Las toma el arquitecto, con criterio de la biblia y de la guía de estilo, y las registra en `decisiones.md` (fecha, decisión, alternativas descartadas, archivos afectados). Si la decisión cambia algo de la biblia, se actualiza la biblia en el mismo commit y se anota en `decisiones.md`. Fran las revisa a la mañana.
- **Bucles de revisión.** Un capítulo vuelve al escritor como máximo tres veces. Si después de la tercera versión el lector crítico todavía no lo aprueba, se queda la mejor versión, se anota en el informe de la Parte y se sigue.
- **Estado.** `estado.md` dice siempre en qué fase y capítulo está la corrida y qué paso sigue, para poder retomar si la sesión se corta. Se actualiza en cada commit.
- **Commits frecuentes.** Commit al cerrar cada capítulo, cada informe y cada decisión de biblia. Si hay remoto configurado, push después de cada commit.

## Reglas duras
- Nunca presentar especulación como hecho histórico. Todo dossier separa: HECHO (con fuente) / LEYENDA / INVENCIÓN NUESTRA.
- El objeto obedece sus reglas (ver biblia): solo funciona fuerte dentro de la Anomalía del Atlántico Sur y cada uso cuesta tiempo perdido. Ninguna excepción sin aprobación.
- Ningún pago sin promesa previa en el ledger.
- Los nazis no se presentan como genios glamorosos. El objeto es un testigo que los juzga.
- Versionado: borradores como `borradores/parte-N/cap-NN-vX.md`. Commit al cerrar cada capítulo.
