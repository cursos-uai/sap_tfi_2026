# V&V — Grafos de flujo de control (CORE)

> Generado por `diagrams/cfg/gen_cfg.py` a partir del código de `backend/app/services/` y de los nombres de los tests de `backend/tests/`. No editar a mano: se regenera.

## Cómo leerlos

- Cada **nodo numerado** es una decisión (rombo amarillo), una sentencia (azul), un aborto o error (rojo), un resultado (verde) o el inicio/fin (gris).
- Las aristas de una decisión se rotulan **sí / no**. Las aristas que vuelven hacia atrás cierran un bucle.
- **V(G)** (complejidad ciclomática) = decisiones + 1 = aristas − nodos + 2. Es la cantidad de **caminos independientes** que hay que recorrer.
- **Criterio declarado: cobertura de ramas.** Una rama es una salida (sí o no) de una decisión; el criterio se cumple cuando cada una la recorre al menos un test.
- Estado: ✅ cubierto por un test · ❌ sin prueba de unidad todavía · ⚪ no alcanzable (código defensivo que ninguna entrada puede ejecutar).
- Las condiciones compuestas (`a and b`) se modelan como una sola decisión; las asignaciones condicionales de una línea, como sentencias.
- **Alcance de los números de este documento:** cuentan las ramas de las decisiones modeladas en estos 9 grafos, asignando a cada una el test que la recorre (cada test citado figura PASSED en la [última corrida](evidence/pytest_last_run.txt)). Es una medición distinta de la de `pytest-cov`, que cuenta las ramas que detecta `coverage.py` en los 7 módulos completos (ver [evidencia](evidence/README.md)); no se usan como control cruzado una de otra.

## Resumen

| Grafo | CU | Unidad | V(G) | Ramas cubiertas |
|-------|----|--------|:----:|:---------------:|
| fic001 | CU-FIC-001 | Cadena de validación de check-in | 8 | 14/14 |
| fic002 | CU-FIC-002 | Cadena de validación de check-out | 5 | 8/8 |
| sup001a | CU-SUP-001 | Estado de asistencia del día (Strategy) | 11 | 20/20 |
| sup001b | CU-SUP-001 | Estado de completitud de la jornada | 4 | 6/6 |
| sup005a | CU-SUP-005 | Reparto de minutos trabajados (normal / 50 % / 100 %) | 10 | 16/16 |
| sup005b | CU-SUP-005 | Refrigerio y tope diario de extras | 4 | 6/6 |
| sup006a | CU-SUP-006 | Anomalías por recorrido de fichadas (concurrent_open / orphan_checkout) | 8 | 13/13 |
| sup006b | CU-SUP-006 | Anomalías por sesión (missing_checkout / long_open / late / early) | 12 | 21/21 |
| sup006c | CU-SUP-006 | Clasificación de una sesión abierta | 3 | 4/4 |
| **Total** | | | 65 | **108/108** (más 4 no alcanzables) |

Las 4 ramas no alcanzables son código defensivo que ninguna entrada válida ejecuta; cada una se justifica en la nota de su grafo (marcadas ⚪).

## CU-FIC-001 · Cadena de validación de check-in

Unidad: `punch_validation_chain.py` — cadena de check-in (Asignación → Face → Entrada abierta → GPS → Persistir).

![CFG fic001](../../diagrams/cfg/cfg_fic001.svg)

**V(G) = 8** (7 decisiones + 1 = 22 aristas − 16 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿La sede existe? | `punch_validation_chain.py:89` | ✅ `test_validar_asignacion_ok_carga_contexto` | ✅ `test_validar_asignacion_sede_inexistente_404` |
| 4 | ¿Empleado asignado y activo en la sede? | `punch_validation_chain.py:102` | ✅ `test_validar_asignacion_ok_carga_contexto` | ✅ `test_validar_asignacion_sin_asignacion_403` |
| 6 | ¿La fichada es check_in? | `punch_validation_chain.py:120` | ✅ `test_face_handler_requires_aws` | ✅ `test_face_handler_skips_on_checkout` |
| 7 | ¿Reconocimiento facial configurado? | `punch_validation_chain.py:122` | ✅ `test_face_handler_rejects_bad_token` | ✅ `test_face_handler_requires_aws` |
| 9 | ¿Token facial válido? | `punch_validation_chain.py:129` | ✅ `test_face_handler_accepts_valid_token` | ✅ `test_face_handler_rejects_bad_token` |
| 11 | ¿Hay una entrada abierta? | `punch_validation_chain.py:156` | ✅ `test_exigir_sin_entrada_abierta_aborts_when_open` | ✅ `test_exigir_sin_entrada_abierta_ok` |
| 13 | ¿Dentro del radio de la sede? | `punch_validation_chain.py:175` | ✅ `test_validar_gps_ok_inside` | ✅ `test_validar_gps_aborts_outside_radius` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–4–6–7–9–11–13–15–16 | Éxito: check-in persistido | `test_validar_asignacion_ok_carga_contexto`<br>`test_face_handler_requires_aws`<br>`test_face_handler_rejects_bad_token`<br>`test_face_handler_accepts_valid_token`<br>`test_exigir_sin_entrada_abierta_ok`<br>`test_validar_gps_ok_inside` | ✅ Todas con test |
| C2 | 1–2–3–16 | 404 sede inexistente | `test_validar_asignacion_sede_inexistente_404` | ✅ Todas con test |
| C3 | 1–2–4–5–16 | 403 sin asignación | `test_validar_asignacion_ok_carga_contexto`<br>`test_validar_asignacion_sin_asignacion_403` | ✅ Todas con test |
| C4 | 1–2–4–6–11–13–15–16 | Check-out: no exige facial | `test_validar_asignacion_ok_carga_contexto`<br>`test_face_handler_skips_on_checkout`<br>`test_exigir_sin_entrada_abierta_ok`<br>`test_validar_gps_ok_inside` | ✅ Todas con test |
| C5 | 1–2–4–6–7–8–16 | 503 facial no configurado | `test_validar_asignacion_ok_carga_contexto`<br>`test_face_handler_requires_aws` | ✅ Todas con test |
| C6 | 1–2–4–6–7–9–10–16 | 400 token facial inválido | `test_validar_asignacion_ok_carga_contexto`<br>`test_face_handler_requires_aws`<br>`test_face_handler_rejects_bad_token` | ✅ Todas con test |
| C7 | 1–2–4–6–7–9–11–12–16 | 400 doble entrada | `test_validar_asignacion_ok_carga_contexto`<br>`test_face_handler_requires_aws`<br>`test_face_handler_rejects_bad_token`<br>`test_face_handler_accepts_valid_token`<br>`test_exigir_sin_entrada_abierta_aborts_when_open` | ✅ Todas con test |
| C8 | 1–2–4–6–7–9–11–13–14–16 | 400 fuera de la geocerca | `test_validar_asignacion_ok_carga_contexto`<br>`test_face_handler_requires_aws`<br>`test_face_handler_rejects_bad_token`<br>`test_face_handler_accepts_valid_token`<br>`test_exigir_sin_entrada_abierta_ok`<br>`test_validar_gps_aborts_outside_radius` | ✅ Todas con test |

Resumen: ramas cubiertas 14/14.

> Cada handler de la cadena decide una sola cosa; la cadena se corta en el primer abort.

> Los tests ejercitan cada handler por separado y además recorren la cadena completa (éxito y aborto); la sesión de base de datos se simula con un doble que responde por modelo.

## CU-FIC-002 · Cadena de validación de check-out

Unidad: `punch_validation_chain.py` — cadena de check-out (Asignación → Entrada abierta → GPS → Persistir).

![CFG fic002](../../diagrams/cfg/cfg_fic002.svg)

**V(G) = 5** (4 decisiones + 1 = 14 aristas − 11 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿La sede existe? | `punch_validation_chain.py:89` | ✅ `test_validar_asignacion_ok_carga_contexto` | ✅ `test_validar_asignacion_sede_inexistente_404` |
| 4 | ¿Empleado asignado y activo en la sede? | `punch_validation_chain.py:102` | ✅ `test_validar_asignacion_ok_carga_contexto` | ✅ `test_validar_asignacion_sin_asignacion_403` |
| 6 | ¿Hay una entrada abierta? | `punch_validation_chain.py:144` | ✅ `test_exigir_check_in_abierto_ok` | ✅ `test_exigir_check_in_abierto_aborts` |
| 8 | ¿Dentro del radio de la sede? | `punch_validation_chain.py:175` | ✅ `test_validar_gps_ok_inside` | ✅ `test_validar_gps_aborts_outside_radius` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–4–6–8–10–11 | Éxito: check-out persistido | `test_validar_asignacion_ok_carga_contexto`<br>`test_exigir_check_in_abierto_ok`<br>`test_validar_gps_ok_inside` | ✅ Todas con test |
| C2 | 1–2–3–11 | 404 sede inexistente | `test_validar_asignacion_sede_inexistente_404` | ✅ Todas con test |
| C3 | 1–2–4–5–11 | 403 sin asignación | `test_validar_asignacion_ok_carga_contexto`<br>`test_validar_asignacion_sin_asignacion_403` | ✅ Todas con test |
| C4 | 1–2–4–6–7–11 | 400 sin entrada abierta | `test_validar_asignacion_ok_carga_contexto`<br>`test_exigir_check_in_abierto_aborts` | ✅ Todas con test |
| C5 | 1–2–4–6–8–9–11 | 400 fuera de la geocerca | `test_validar_asignacion_ok_carga_contexto`<br>`test_exigir_check_in_abierto_ok`<br>`test_validar_gps_aborts_outside_radius` | ✅ Todas con test |

Resumen: ramas cubiertas 8/8.

> Misma cadena que el check-in sin el handler facial; la condición de la entrada abierta es la inversa.

## CU-SUP-001 · Estado de asistencia del día (Strategy)

Unidad: `attendance_status.py` — resolve_attendance_status (selección de estrategia + cálculo del estado).

![CFG sup001a](../../diagrams/cfg/cfg_sup001a.svg)

**V(G) = 11** (10 decisiones + 1 = 32 aristas − 23 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿Turno nocturno? | `attendance_status.py:186` | ✅ `test_select_estrategia_diurno_vs_nocturno` | ✅ `test_select_estrategia_diurno_vs_nocturno` |
| 5 | ¿Hay turno asignado? | `attendance_status.py:141` | ✅ `test_status_no_shift` | ✅ `test_status_absent_past_day` |
| 6 | ¿Hay check-in? (sin turno) | `attendance_status.py:142` | ✅ `test_status_sin_turno_con_check_in_present` | ✅ `test_status_no_shift` |
| 9 | ¿Hay check-in? (con turno) | `attendance_status.py:70` | ✅ `test_status_absent_past_day` | ✅ `test_status_late_and_present` |
| 10 | ¿El día es anterior a hoy? | `attendance_status.py:90` | ✅ `test_status_absent_past_day` | ✅ `test_status_scheduled_future` |
| 12 | ¿El día es posterior a hoy? | `attendance_status.py:92` | ✅ `test_status_scheduled_future` | ✅ `test_status_hoy_sin_check_in_gracia_vencida_absent` |
| 14 | ¿Ahora dentro de la gracia del turno? | `attendance_status.py:94` | ✅ `test_status_hoy_dentro_de_gracia_scheduled` | ✅ `test_status_hoy_sin_check_in_gracia_vencida_absent` |
| 17 | ¿Aplica salida anticipada y hay check-out? | `attendance_status.py:109` | ✅ `test_status_early_exit` | ✅ `test_overnight_strategy_skips_early_exit` |
| 18 | ¿Salió ≥ umbral antes del fin de turno? | `attendance_status.py:114` | ✅ `test_status_early_exit` | ✅ `test_status_salida_poco_antes_no_es_early_exit` |
| 20 | ¿Llegó tarde? | `attendance_status.py:117` | ✅ `test_status_late_and_present` | ✅ `test_status_late_and_present` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–4–5–9–17–20–22–23 | present (turno diurno) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_absent_past_day`<br>`test_overnight_strategy_skips_early_exit`<br>`test_status_late_and_present` | ✅ Todas con test |
| C2 | 1–2–3–5–9–17–20–22–23 | present (turno nocturno) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_absent_past_day`<br>`test_overnight_strategy_skips_early_exit`<br>`test_status_late_and_present` | ✅ Todas con test |
| C3 | 1–2–4–5–6–8–23 | no_shift | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_absent_past_day`<br>`test_status_no_shift` | ✅ Todas con test |
| C4 | 1–2–4–5–6–7–23 | present (sin turno, con check-in) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_absent_past_day`<br>`test_status_sin_turno_con_check_in_present` | ✅ Todas con test |
| C5 | 1–2–4–5–9–10–11–23 | absent (día pasado) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_late_and_present`<br>`test_status_absent_past_day` | ✅ Todas con test |
| C6 | 1–2–4–5–9–10–12–13–23 | scheduled (día futuro) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_late_and_present`<br>`test_status_scheduled_future` | ✅ Todas con test |
| C7 | 1–2–4–5–9–10–12–14–15–23 | scheduled (hoy, en gracia) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_late_and_present`<br>`test_status_scheduled_future`<br>`test_status_hoy_sin_check_in_gracia_vencida_absent`<br>`test_status_hoy_dentro_de_gracia_scheduled` | ✅ Todas con test |
| C8 | 1–2–4–5–9–10–12–14–16–23 | absent (hoy, gracia vencida) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_late_and_present`<br>`test_status_scheduled_future`<br>`test_status_hoy_sin_check_in_gracia_vencida_absent` | ✅ Todas con test |
| C9 | 1–2–4–5–9–17–18–19–23 | early_exit | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_absent_past_day`<br>`test_status_early_exit` | ✅ Todas con test |
| C10 | 1–2–4–5–9–17–18–20–22–23 | present (salida sin alerta) | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_absent_past_day`<br>`test_status_early_exit`<br>`test_status_salida_poco_antes_no_es_early_exit`<br>`test_status_late_and_present` | ✅ Todas con test |
| C11 | 1–2–4–5–9–17–20–21–23 | late | `test_select_estrategia_diurno_vs_nocturno`<br>`test_status_no_shift`<br>`test_status_absent_past_day`<br>`test_overnight_strategy_skips_early_exit`<br>`test_status_late_and_present` | ✅ Todas con test |

Resumen: ramas cubiertas 20/20.

> La selección de estrategia (nodos 2–4) y el cálculo (nodos 5–22) se dibujan juntos porque el patrón Strategy solo cambia el valor de «aplica salida anticipada».

## CU-SUP-001 · Estado de completitud de la jornada

Unidad: `attendance_status.py` — resolve_day_completion.

![CFG sup001b](../../diagrams/cfg/cfg_sup001b.svg)

**V(G) = 4** (3 decisiones + 1 = 11 aristas − 9 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿Hay check-in? | `attendance_status.py:70` | ✅ `test_completion_complete` | ✅ `test_completion_none_without_in` |
| 4 | ¿Hay check-out? | `attendance_status.py:72` | ✅ `test_completion_complete` | ✅ `test_completion_in_progress_today` |
| 6 | ¿El día es hoy o futuro? | `attendance_status.py:74` | ✅ `test_completion_in_progress_today` | ✅ `test_completion_incomplete_past` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–4–5–9 | complete | `test_completion_complete` | ✅ Todas con test |
| C2 | 1–2–3–9 | none | `test_completion_none_without_in` | ✅ Todas con test |
| C3 | 1–2–4–6–7–9 | in_progress | `test_completion_complete`<br>`test_completion_in_progress_today` | ✅ Todas con test |
| C4 | 1–2–4–6–8–9 | incomplete | `test_completion_complete`<br>`test_completion_in_progress_today`<br>`test_completion_incomplete_past` | ✅ Todas con test |

Resumen: ramas cubiertas 6/6.

## CU-SUP-005 · Reparto de minutos trabajados (normal / 50 % / 100 %)

Unidad: `overtime_rules.py` — split_worked_minutes (incluye _day_premium_pct en línea).

![CFG sup005a](../../diagrams/cfg/cfg_sup005a.svg)

**V(G) = 10** (9 decisiones + 1 = 30 aristas − 22 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿Salida anterior a la entrada? | `overtime_rules.py:232` | ✅ `test_checkout_before_checkin_returns_zero` | ✅ `test_weekday_within_shift_all_normal` |
| 4 | ¿Minutos trabajados ≤ 0? | `overtime_rules.py:235` | ✅ `test_zero_minutes_worked_returns_zero` | ✅ `test_weekday_within_shift_all_normal` |
| 6 | ¿Feriado con recargo 50/100? | `overtime_rules.py:205` | ✅ `test_holiday_all_100` | ✅ `test_weekday_within_shift_all_normal` |
| 8 | ¿Domingo con recargo 50/100? | `overtime_rules.py:207` | ✅ `test_sunday_all_100` | ✅ `test_weekday_within_shift_all_normal` |
| 10 | ¿Sábado con recargo 50/100? | `overtime_rules.py:209` | ✅ `test_saturday_all_premium` | ✅ `test_weekday_within_shift_all_normal` |
| 12 | ¿El turno no tiene horario definido? | `overtime_rules.py:244` | ✅ `test_no_shift_times_all_normal` | ✅ `test_weekday_within_shift_all_normal` |
| 14 | ¿Turno nocturno (fin ≤ inicio)? | `overtime_rules.py:249` | ✅ `test_overnight_shift_extends_to_next_day` | ✅ `test_weekday_within_shift_all_normal` |
| 17 | ¿Posteriores < 0? | `overtime_rules.py:254` | ⚪ no alcanzable | ✅ `test_weekday_within_shift_all_normal` |
| 19 | ¿Posteriores > trabajados? | `overtime_rules.py:256` | ⚪ no alcanzable | ✅ `test_weekday_within_shift_all_normal` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–4–6–8–10–12–14–16–17–19–21–22 | Lun–vie: dentro del turno y extras posteriores | `test_weekday_within_shift_all_normal` | ✅ Todas con test |
| C2 | 1–2–3–22 | Salida anterior a la entrada: ceros | `test_checkout_before_checkin_returns_zero` | ✅ Todas con test |
| C3 | 1–2–4–5–22 | Cero minutos trabajados: ceros | `test_weekday_within_shift_all_normal`<br>`test_zero_minutes_worked_returns_zero` | ✅ Todas con test |
| C4 | 1–2–4–6–7–22 | Feriado: todo al recargo | `test_weekday_within_shift_all_normal`<br>`test_holiday_all_100` | ✅ Todas con test |
| C5 | 1–2–4–6–8–9–22 | Domingo: todo al recargo | `test_weekday_within_shift_all_normal`<br>`test_sunday_all_100` | ✅ Todas con test |
| C6 | 1–2–4–6–8–10–11–22 | Sábado: todo al recargo | `test_weekday_within_shift_all_normal`<br>`test_saturday_all_premium` | ✅ Todas con test |
| C7 | 1–2–4–6–8–10–12–13–22 | Sin horario de turno: todo normal | `test_weekday_within_shift_all_normal`<br>`test_no_shift_times_all_normal` | ✅ Todas con test |
| C8 | 1–2–4–6–8–10–12–14–15–16–17–19–21–22 | Turno nocturno | `test_weekday_within_shift_all_normal`<br>`test_overnight_shift_extends_to_next_day` | ✅ Todas con test |
| C9 | 1–2–4–6–8–10–12–14–16–17–18–19–21–22 | Ajuste «posteriores < 0» (defensivo) | `test_weekday_within_shift_all_normal` | ⚪ No alcanzable (17 sí) |
| C10 | 1–2–4–6–8–10–12–14–16–17–19–20–21–22 | Ajuste «posteriores > trabajados» (defensivo) | `test_weekday_within_shift_all_normal` | ⚪ No alcanzable (19 sí) |

Resumen: ramas cubiertas 16/16 (más 2 no alcanzable).

> Inalcanzable: «posteriores» sale de un condicional que ya devuelve 0 si la salida no supera el inicio de extras.

> Inalcanzable: el inicio de extras nunca es anterior a la entrada, por lo que posteriores ≤ trabajados.

> Las condiciones compuestas (por ejemplo «es feriado y la política lo recarga») se modelan como una sola decisión; los condicionales en una línea (ternarios) se modelan como sentencias.

## CU-SUP-005 · Refrigerio y tope diario de extras

Unidad: `overtime_rules.py` — finalize_hour_buckets (apply_break_minutes + apply_overtime_daily_cap).

![CFG sup005b](../../diagrams/cfg/cfg_sup005b.svg)

**V(G) = 4** (3 decisiones + 1 = 13 aristas − 11 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿Refrigerio ≤ 0? | `overtime_rules.py:278` | ✅ `test_break_zero_minutes_no_deduction` | ✅ `test_break_minutes_deducts_from_normal_first` |
| 5 | ¿Tope diario ≤ 0? | `overtime_rules.py:308` | ✅ `test_overtime_cap_disabled_when_zero` | ✅ `test_overtime_cap_moves_excess_to_normal` |
| 7 | ¿Extras ≤ tope? | `overtime_rules.py:312` | ✅ `test_overtime_within_cap_unchanged` | ✅ `test_overtime_cap_moves_excess_to_normal` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–4–5–7–9–10–11 | Descuenta refrigerio y recorta extras | `test_break_minutes_deducts_from_normal_first`<br>`test_overtime_cap_moves_excess_to_normal` | ✅ Todas con test |
| C2 | 1–2–3–5–7–9–10–11 | Sin refrigerio; recorta extras | `test_break_zero_minutes_no_deduction`<br>`test_overtime_cap_moves_excess_to_normal` | ✅ Todas con test |
| C3 | 1–2–4–5–6–10–11 | Con refrigerio; sin tope | `test_break_minutes_deducts_from_normal_first`<br>`test_overtime_cap_disabled_when_zero` | ✅ Todas con test |
| C4 | 1–2–4–5–7–8–10–11 | Con refrigerio; extras dentro del tope | `test_break_minutes_deducts_from_normal_first`<br>`test_overtime_cap_moves_excess_to_normal`<br>`test_overtime_within_cap_unchanged` | ✅ Todas con test |

Resumen: ramas cubiertas 6/6.

## CU-SUP-006 · Anomalías por recorrido de fichadas (concurrent_open / orphan_checkout)

Unidad: `punch_inconsistencies.py` — inconsistencies_from_punches, primer recorrido (pila de entradas abiertas).

![CFG sup006a](../../diagrams/cfg/cfg_sup006a.svg)

**V(G) = 8** (7 decisiones + 1 = 19 aristas − 13 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿Quedan fichadas por recorrer? | `punch_inconsistencies.py:121` | ✅ `test_inconsistencies_from_open_session` | ✅ `test_inconsistencies_from_open_session` |
| 3 | ¿Es check_in? | `punch_inconsistencies.py:123` | ✅ `test_inconsistencies_from_open_session` | ✅ `test_orphan_checkout` |
| 4 | ¿Hay una entrada abierta apilada? | `punch_inconsistencies.py:124` | ✅ `test_concurrent_open` | ✅ `test_inconsistencies_from_open_session` |
| 5 | ¿El día de la entrada previa está en el período? | `punch_inconsistencies.py:127` | ✅ `test_concurrent_open` | ✅ `test_concurrent_open_ignored_when_previous_outside_period` |
| 8 | ¿Es check_out? | `punch_inconsistencies.py:145` | ✅ `test_orphan_checkout` | ⚪ no alcanzable |
| 9 | ¿Hay una entrada abierta apilada? (check_out) | `punch_inconsistencies.py:146` | ✅ `test_late_and_early_vs_shift` | ✅ `test_orphan_checkout` |
| 11 | ¿El día de la salida está en el período? | `punch_inconsistencies.py:148` | ✅ `test_orphan_checkout` | ✅ `test_orphan_checkout_outside_period_is_ignored` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–13 | Sin fichadas | `test_inconsistencies_from_open_session` | ✅ Todas con test |
| C2 | 1–2–3–4–7–2–13 | Entrada sin jornada previa abierta | `test_inconsistencies_from_open_session` | ✅ Todas con test |
| C3 | 1–2–3–4–5–6–7–2–13 | concurrent_open | `test_inconsistencies_from_open_session`<br>`test_concurrent_open` | ✅ Todas con test |
| C4 | 1–2–3–4–5–7–2–13 | Entrada previa fuera del período | `test_inconsistencies_from_open_session`<br>`test_concurrent_open`<br>`test_concurrent_open_ignored_when_previous_outside_period` | ✅ Todas con test |
| C5 | 1–2–3–8–9–10–2–13 | Salida que cierra su entrada | `test_inconsistencies_from_open_session`<br>`test_orphan_checkout`<br>`test_late_and_early_vs_shift` | ✅ Todas con test |
| C6 | 1–2–3–8–9–11–12–2–13 | orphan_checkout | `test_inconsistencies_from_open_session`<br>`test_orphan_checkout` | ✅ Todas con test |
| C7 | 1–2–3–8–9–11–2–13 | Salida huérfana fuera del período | `test_inconsistencies_from_open_session`<br>`test_orphan_checkout`<br>`test_orphan_checkout_outside_period_is_ignored` | ✅ Todas con test |
| C8 | 1–2–3–8–2–13 | Fichada de otro tipo (defensivo) | `test_inconsistencies_from_open_session`<br>`test_orphan_checkout` | ⚪ No alcanzable (8 no) |

Resumen: ramas cubiertas 13/13 (más 1 no alcanzable).

> Inalcanzable: una fichada solo puede ser check_in o check_out.

> El recorrido es un bucle: las aristas que vuelven al nodo 2 cierran un ciclo; los 8 caminos son la base de ciclos independientes (V(G) = 8).

## CU-SUP-006 · Anomalías por sesión (missing_checkout / long_open / late / early)

Unidad: `punch_inconsistencies.py` — inconsistencies_from_punches, segundo recorrido (sesiones entrada–salida).

![CFG sup006b](../../diagrams/cfg/cfg_sup006b.svg)

**V(G) = 12** (11 decisiones + 1 = 28 aristas − 18 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿Quedan sesiones por recorrer? | `punch_inconsistencies.py:168` | ✅ `test_inconsistencies_from_open_session` | ✅ `test_inconsistencies_from_open_session` |
| 3 | ¿La sesión no tiene entrada? | `punch_inconsistencies.py:169` | ⚪ no alcanzable | ✅ `test_inconsistencies_from_open_session` |
| 4 | ¿La entrada está fuera del período? | `punch_inconsistencies.py:172` | ✅ `test_session_entry_outside_period_is_ignored` | ✅ `test_inconsistencies_from_open_session` |
| 5 | ¿La sesión está abierta (sin salida)? | `punch_inconsistencies.py:175` | ✅ `test_inconsistencies_from_open_session` | ✅ `test_late_and_early_vs_shift` |
| 7 | ¿No es anomalía (clasificación vacía)? | `punch_inconsistencies.py:183` | ✅ `test_open_session_in_progress_not_reported` | ✅ `test_inconsistencies_from_open_session` |
| 8 | ¿Ya hay concurrent_open sobre esa entrada? | `punch_inconsistencies.py:186` | ✅ `test_concurrent_open` | ✅ `test_inconsistencies_from_open_session` |
| 11 | ¿Sin turnos asignados o sin zona horaria? | `punch_inconsistencies.py:220` | ✅ `test_closed_session_without_shifts_is_not_evaluated` | ✅ `test_late_and_early_vs_shift` |
| 12 | ¿Sin turno ese día? | `punch_inconsistencies.py:223` | ✅ `test_closed_session_without_shift_that_day` | ✅ `test_late_and_early_vs_shift` |
| 13 | ¿Entró tarde (pasada la gracia)? | `punch_inconsistencies.py:233` | ✅ `test_late_and_early_vs_shift` | ✅ `test_closed_session_on_time_has_no_anomaly` |
| 15 | ¿Hay salida y el turno es diurno? | `punch_inconsistencies.py:251` | ✅ `test_late_and_early_vs_shift` | ✅ `test_overnight_session_has_no_early_checkout` |
| 16 | ¿Salió ≥ umbral antes del fin de turno? | `punch_inconsistencies.py:255` | ✅ `test_late_and_early_vs_shift` | ✅ `test_closed_session_on_time_has_no_anomaly` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–18 | Sin sesiones | `test_inconsistencies_from_open_session` | ✅ Todas con test |
| C2 | 1–2–3–2–18 | Sesión sin entrada (se ignora) | `test_inconsistencies_from_open_session` | ⚪ No alcanzable (3 sí) |
| C3 | 1–2–3–4–2–18 | Entrada fuera del período (se ignora) | `test_inconsistencies_from_open_session`<br>`test_session_entry_outside_period_is_ignored` | ✅ Todas con test |
| C4 | 1–2–3–4–5–6–7–2–18 | Abierta sin anomalía todavía | `test_inconsistencies_from_open_session`<br>`test_open_session_in_progress_not_reported` | ✅ Todas con test |
| C5 | 1–2–3–4–5–6–7–8–10–2–18 | missing_checkout / long_open | `test_inconsistencies_from_open_session` | ✅ Todas con test |
| C6 | 1–2–3–4–5–6–7–8–9–10–2–18 | Abierta con concurrent_open previo | `test_inconsistencies_from_open_session`<br>`test_concurrent_open` | ✅ Todas con test |
| C7 | 1–2–3–4–5–11–2–18 | Sesión cerrada sin turnos o sin zona horaria | `test_inconsistencies_from_open_session`<br>`test_late_and_early_vs_shift`<br>`test_closed_session_without_shifts_is_not_evaluated` | ✅ Todas con test |
| C8 | 1–2–3–4–5–11–12–2–18 | Sesión cerrada sin turno ese día | `test_inconsistencies_from_open_session`<br>`test_late_and_early_vs_shift`<br>`test_closed_session_without_shift_that_day` | ✅ Todas con test |
| C9 | 1–2–3–4–5–11–12–13–14–15–16–17–2–18 | late_checkin y early_checkout | `test_inconsistencies_from_open_session`<br>`test_late_and_early_vs_shift` | ✅ Todas con test |
| C10 | 1–2–3–4–5–11–12–13–15–16–17–2–18 | Solo early_checkout | `test_inconsistencies_from_open_session`<br>`test_late_and_early_vs_shift`<br>`test_closed_session_on_time_has_no_anomaly` | ✅ Todas con test |
| C11 | 1–2–3–4–5–11–12–13–15–2–18 | Sin salida evaluable (turno nocturno) | `test_inconsistencies_from_open_session`<br>`test_late_and_early_vs_shift`<br>`test_closed_session_on_time_has_no_anomaly`<br>`test_overnight_session_has_no_early_checkout` | ✅ Todas con test |
| C12 | 1–2–3–4–5–11–12–13–15–16–2–18 | Salida dentro de lo esperado | `test_inconsistencies_from_open_session`<br>`test_late_and_early_vs_shift`<br>`test_closed_session_on_time_has_no_anomaly` | ✅ Todas con test |

Resumen: ramas cubiertas 21/21 (más 1 no alcanzable).

> Inalcanzable: build_sessions_from_punches arma cada sesión a partir de una entrada (las salidas sin entrada previa no generan sesión), de modo que cin nunca es None.

## CU-SUP-006 · Clasificación de una sesión abierta

Unidad: `punch_inconsistencies.py` — classify_open_session.

![CFG sup006c](../../diagrams/cfg/cfg_sup006c.svg)

**V(G) = 3** (2 decisiones + 1 = 8 aristas − 7 nodos + 2).

**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):

| Nodo | Decisión | Código | Sí | No |
|:----:|----------|--------|----|----|
| 2 | ¿El día de trabajo es anterior a hoy? | `punch_inconsistencies.py:82` | ✅ `test_classify_missing_checkout_past_day` | ✅ `test_classify_long_open_today` |
| 4 | ¿Antigüedad ≥ umbral de jornada larga? | `punch_inconsistencies.py:85` | ✅ `test_classify_long_open_today` | ✅ `test_classify_in_progress_not_anomaly` |

**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.

| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |
|:------:|-----------|-----------|--------|--------|
| C1 | 1–2–3–7 | missing_checkout | `test_classify_missing_checkout_past_day` | ✅ Todas con test |
| C2 | 1–2–4–5–7 | long_open | `test_classify_long_open_today` | ✅ Todas con test |
| C3 | 1–2–4–6–7 | None (en curso) | `test_classify_long_open_today`<br>`test_classify_in_progress_not_anomaly` | ✅ Todas con test |

Resumen: ramas cubiertas 4/4.
