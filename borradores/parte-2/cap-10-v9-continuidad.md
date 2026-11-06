# Continuidad: cap-10 v9 («Se procede»)

Revisado contra la ficha `escaleta/parte-2/cap-10.md`, `.trabajo/contexto-previo-cap-10.md` (foto después de cap-09 y quién sabe qué antes de cap-10), `biblia/sistema.md`, `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md` y `dossiers/cap-10.md`. Para cotejar: `capitulos/cap-05.md` y `cap-08.md` (la revisión), `decisiones.md` (2026-11-04, A-10; 2026-11-05, deriva de cap-10 v3, A-2), `cap-10-v9-cambios.md`, `cap-10-v8-mecanico.md` y el informe anterior `cap-10-v7-continuidad.md`. Las citas entre « » son copia exacta de `borradores/parte-2/cap-10-v9.md`; lo que viene de otros archivos va parafraseado o en cursiva.

La v9 es una corrección sin juez. Contra la v7, ya revisada (0 bloqueantes), cambian tres líneas: la 77 (Kreimer), la 133 (signos de la pregunta de Gastón, de la v8) y la 177 (sin el leísmo). Las líneas 133 y 177 no abren nada. El problema está en la 77.

## 1. Reglas del objeto (punto 3)

La escena 3 no cambió desde la v7. Se vuelve a comprobar en el texto de la v9:

**Uso único: el estacionamiento (escena 3).**
- R1, R3 y R5 (el pedido de quietud, la mano trabada sin «que la suelte»): «Lucía pidió, con la astilla entre los dedos, que esa mano dejara de tirar. La mano se trabó.» y «Él tiró con el hombro y la mano no vino. Quiso abrirla y no se abrió.»
- R2 y R17 (la ausencia empieza al soltar, sin la mano encima): «Ella aflojó primero. Los dedos se le abrieron adentro del bolsillo.»
- R9 (piel con piel en el instante de soltar): «Le agarró la muñeca con la mano desnuda, entre el puño de la campera y el bolsillo.» Al volver, «La mano de él seguía en la muñeca de ella, floja.»
- R10 (24 y 24, ven lo mismo): «En el mismo instante él parpadeó.», «el reloj de la entrada marcaba las siete y cuarenta» y «El reloj de la entrada marcaba las ocho y cuatro», y en la cabaña «Veinticuatro minutos yo y veinticuatro él.»
- El costo pesa (Segunda Ley): «Tenía sed, como las otras veces, y la muñeca derecha le ardía en un anillo parejo».
- R7 y R20 (un fragmento sin pedido de ver): «Una muchacha rapada, sentada, de frente esta vez.», en menos de 150 palabras. «¿Quién es la femenina?» encaja: Ibarra no la había visto nunca.
- R8: Bariloche, dentro de la Anomalía. Primera Ley: la quietud ya se vio antes (cap-05, cap-07, cap-09). La cadena aparece aquí por primera vez y no resuelve nada.
- Revelaciones: nada dice que la astilla esté viva ni que grabe.

**Escenas sin uso, confirmadas:**
- Escena 1: «La astilla estaba en el bolsillo de adentro, envuelta en el pañuelo, a la altura de la mano del comisario.»
- Escena 2: la lleva encima («¿La tiene encima?» / «Sí.») y no la toca. R8 aparece solo como hipótesis en papel, «en Constituyentes, la mitad», y las cifras de las servilletas coinciden con el dossier y con `sistema.md` §4.
- Escena 4: no hay uso; ella lo cuenta.

## 2. Bloqueantes

### B-1. Vuelve «de los veinte días», que una decisión registrada sacó del capítulo
- **Cita (línea 77):** «—La revisión de los veinte días la manejaba yo, querida, y te la podía cuidar; esto otro tiene un juez y no me pregunta nada.»
- **Qué contradice:**
  - `decisiones.md` (2026-11-05, deriva de cap-10 v3, A-2) dice «se corrige el capítulo»: la línea pierde *de los veinte días* y queda *La revisión la manejaba yo, querida*. Esa decisión rechazó a propósito la otra salida, sembrar el plazo en cap-05 en la alfa.
  - Ningún capítulo cerrado le pone plazo a la revisión. En cap-05 aparecen «mientras dura la revisión interna», «La revisión la lleva la gerencia» y «La revisión la manejo yo.», y en cap-08 «hasta que se aclare la revisión». Kreimer nombra como sabido un plazo que el lector nunca oyó.
- **Causa:** el escritor restauró la frase porque `libro.py siembras` marcó perdida el ancla de P-015 (`cap-10-v9-cambios.md`, punto 1). Pero esa ancla quedó vieja: la puso el cierre de la v6 y nadie la actualizó después de la decisión A-2. Lo que hay que corregir es el ancla, no el texto.
- **Sugerencia:** volver a la línea de la v7, *—La revisión la manejaba yo, querida, y te la podía cuidar; esto otro tiene un juez y no me pregunta nada.*, y cambiar el ancla del ledger (ver A-1). Sin el cambio del ledger, la siguiente pasada de `siembras` vuelve a marcar la siembra perdida y el ciclo se repite.

## 3. AJUSTA

- **A-1. Ledger, P-015: el ancla de cap-10 tiene que cambiar antes de la próxima verificación de siembras.**
  - En la columna `ancla`, *«La revisión de los veinte días la manejaba yo, querida, y te la podía cuidar»* pasa a ser *«La revisión la manejaba yo, querida, y te la podía cuidar»*.
  - En la nota «Cierre de cap-10» de esa fila, la cita se corrige igual.
  - De la columna de progreso sale la previsión *aparte, «La denuncia no la pude parar.»*, como pide `decisiones.md` (2026-11-05, A-2). La frase que cita cap-25 sigue siendo «No pude pararla» (cap-09).
  - Lo hace continuidad en el cierre. Si el script corre `siembras` antes del cierre, el script o el arquitecto tienen que aplicar este cambio primero, o registrar que la siembra perdida de P-015 es esperada.
  - Las demás anclas de cap-10 en el ledger (P-027, P-028, P-035, P-053, P-079, P-101, P-107) siguen en la v9 letra por letra, porque sus líneas no cambiaron desde la v7.
- **A-2. El auto de Lucía queda en la cabaña** (sigue de la v7). Se van en el auto de Pedro: «Lucía abrió la puerta de atrás y tiró el bolso sobre el asiento.» El de ella queda en Villa Los Coihues, un lugar que la Custodia conoce desde cap-09. Cap-11 y las siguientes tienen que contar con eso.
- **A-3. Qué queda dónde y qué sabe cada uno después de cap-10** (sigue de la v7, sin cambios).
  - Lucía: en la billetera, la nota de Raúl (ya copiada en la planilla) y la servilleta de la costa. En el bolso, la planilla, el cuaderno, la carpeta gris con el sobre (P-146) y el guante en la bolsa del pan (P-079).
  - Gastón: tiene las otras tres servilletas.
  - Ibarra: perdió el guante derecho, sabe que agarrarla en el instante en que suelta lo mete con ella y vio a la muchacha sin saber quién es.
  - Lucía no sabe su nombre y lo reconoció por los guantes, no por la cara. En el cierre, la nota de P-141 y P-162 pasa a decir *por los guantes*.

## 4. Notas (no cuentan)

- **N-1.** Gastón sigue diciendo dos veces lo del usuario («desde que no tengo la compartida» y «Me sacaron el usuario el 30 a la noche»). Quedó así por decisión (O-5).
- **N-2.** «debajo del renglón del 19/4»: la nota de 1997 queda entre el 19/4 y el sábado 9, igual que en la v7.
- **N-3.** Glosario, para el cierre: faltan «Fundación Pfister», «Ministerio Público Fiscal» y «Villa Los Coihues».

## 5. Datos, información y punto de vista

Todo lo demás coincide con lo que verificó el informe de la v7 (§4), porque el texto no cambió fuera de las tres líneas:
- **Fechas:** del miércoles 13 al sábado 16 de mayo; las sesiones del 22/4 a las 03:12 y del 3/5 a las 22.42.
- **La faja:** la nueva la pegó el de la gerencia (cap-08); la N.º 0031 está cortada, en un sobre.
- **El lote:** trescientas tres cajas, H-41 ausente, depósito judicial.
- **El procedimiento y los personajes:** coinciden con el dossier y con `personajes.md`; Ibarra no aparece como «rapado».
- **Punto de vista:** todo es de Lucía, sin anticipaciones.
- **Estado heredado:** coincide con la foto de cap-09 (A-7: la astilla, en el pañuelo, en el bolsillo de adentro).
- **Línea 177:** «Lucía había visto esos guantes una vez, detrás del vidrio de una cabina, mientras Pedro le decía bajo quién era.» Sigue de acuerdo con cap-07 (Pedro se lo señala en la cabina del camión).

## 6. Promesas

Las siembras, los pagos y las pistas de la ficha siguen en página igual que en la v7:
- **Siembras:** P-027, P-028, P-035, P-053, P-079, P-101 y P-107.
- **Pagos y progresos:** P-139, P-143, P-135, P-141, P-162, P-034, P-146, P-004 y P-119.
- **Pistas:** RV-02, RV-05, RV-06 y PF-02.

La única diferencia es el ancla de P-015 (B-1 y A-1).

## 7. Trama

No hay deriva ROMPE. El texto coincide con `facciones.md` (13-16/5). B-1 no es deriva de trama: es una contradicción con la página cerrada y con una decisión registrada.

## 8. Costuras

No corresponde, porque la v9 no la armó el juez. Las dos sustituciones se leyeron con sus párrafos vecinos y no dejan transiciones rotas.

BLOQUEANTES: 1
AJUSTA: 3
