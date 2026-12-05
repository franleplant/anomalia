#!/bin/bash
# Cierre de continuidad de las vueltas 2 (fluidez) y 3 (claridad).
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs
out=informes/continuidad-refinado-v7.md
git diff manuscrito-v8 HEAD -- capitulos/ > .trabajo/diff-v7.txt
timeout 3600 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
  "Sos el agente continuidad de Anomalía (rol en .claude/agents/continuidad.md), en modo cierre para la vuelta 7 del refinado, pulido final sobre los MENORES de informes/refinado/libro-entero-v8.md (cap-01, 15, 17, 29, 31, 33, 34, 37; ver la sección «Vuelta 7» de cada -cambios.md). Los 38 capítulos cerrados están en capitulos/ (orden en escaleta/orden.md); el diff contra manuscrito-v8 está en .trabajo/diff-v7.txt y cada versión tiene su -cambios.md en borradores/. Modelo de informe: informes/continuidad-refinado.md. Tareas: (1) las citas de progreso y pago de ledger.md que ya no están en página: actualizalas con el texto vigente (las anclas de la columna ancla no se tocan; si alguna falta en su capítulo, reponela palabra por palabra en capitulos/ID.md Y en la versión cerrada de borradores que indica informes/versiones-finales.md); (2) contradicciones entre capítulos que introdujeron las aclaraciones de la vuelta 3 (cifras, fechas, lugares, quién sabe qué y cuándo): corregilas con el cambio mínimo en capitulos/ID.md y en su versión cerrada, igual; (3) actualizá resumenes/ID.md, quien-sabe-que.md, biblia/cronologia.md y biblia/glosario.md donde los cortes o las aclaraciones cambiaron algo. Al final corré python3 herramientas/libro.py siembras: tiene que dar 0 perdidas y 0 sin ancla. Escribí $out como el modelo, con BLOQUEANTES: n y AJUSTA: n al final (lo que quede sin resolver). Sin git." \
  < /dev/null > .trabajo/logs/continuidad-v7.txt 2>&1
grep -E '^(BLOQUEANTES|AJUSTA):' $out 2>/dev/null || echo FALLO
python3 herramientas/libro.py siembras | tail -1
