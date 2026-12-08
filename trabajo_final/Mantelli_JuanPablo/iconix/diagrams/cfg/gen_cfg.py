#!/usr/bin/env python3
"""Genera los grafos de flujo de control (CFG) de las unidades CORE.

Entradas : especificación de cada grafo (abajo) + código fuente + nombres de tests.
Salidas  : cfg_<id>.dot / .svg / .png, cfg_data.json (lo lee el generador del Word),
           docs/06_vv/cfg_grafos_flujo_control.md y el bloque CFG de cada test_*.md.

Verificaciones automáticas (si algo no cierra, el script aborta):
  - V(G) = predicados + 1 = E - N + 2
  - cada camino sigue aristas que existen y la cantidad de caminos = V(G)
  - cada decisión existe en el código fuente (se busca el texto y se informa la línea)
  - cada test citado existe en backend/tests/

Uso:  python3 deploy/iconix/diagrams/cfg/gen_cfg.py
"""
from __future__ import annotations

import json
import re
import subprocess
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICONIX = HERE.parent.parent
REPO = ICONIX.parent.parent
SERVICES = REPO / "backend" / "app" / "services"
TESTS = REPO / "backend" / "tests"
DOC_OUT = ICONIX / "docs" / "06_vv" / "cfg_grafos_flujo_control.md"
VV = ICONIX / "docs" / "06_vv"

NF = "nf"  # rama no alcanzable (código defensivo)


def P(label, snippet, nth=1, T=None, F=None, extra=None):
    return dict(label=label, snippet=snippet, nth=nth, T=T, F=F, extra=extra)


# ───────────────────────── especificación de grafos ─────────────────────────

GRAPHS = []


def graph(**kw):
    GRAPHS.append(kw)


# ---- FIC-001 -------------------------------------------------------------
graph(
    id="fic001",
    cu="CU-FIC-001",
    test_md="test_fic_001_registrar_check_in.md",
    title="Cadena de validación de check-in",
    unit="punch_validation_chain.py — cadena de check-in (Asignación → Face → Entrada abierta → GPS → Persistir)",
    file="punch_validation_chain.py",
    nodes={
        1: ("s", "Inicio: se invoca la cadena"),
        2: ("p", "¿La sede existe?"),
        3: ("a", "Aborta 404: sede inexistente"),
        4: ("p", "¿Empleado asignado y activo en la sede?"),
        5: ("a", "Aborta 403: sin asignación"),
        6: ("p", "¿La fichada es check_in?"),
        7: ("p", "¿Reconocimiento facial configurado?"),
        8: ("a", "Aborta 503: facial no configurado"),
        9: ("p", "¿Token facial válido?"),
        10: ("a", "Aborta 400: verificación facial inválida"),
        11: ("p", "¿Hay una entrada abierta?"),
        12: ("a", "Aborta 400: doble entrada"),
        13: ("p", "¿Dentro del radio de la sede?"),
        14: ("a", "Aborta 400: fuera de la geocerca"),
        15: ("x", "Persiste la Fichada"),
        16: ("e", "Fin"),
    },
    succ={1: 2, 2: (4, 3), 3: 16, 4: (6, 5), 5: 16, 6: (7, 11), 7: (9, 8), 8: 16, 9: (11, 10),
          10: 16, 11: (12, 13), 12: 16, 13: (15, 14), 14: 16, 15: 16},
    preds={
        2: P("ValidarAsignacionHandler", "if not factory:", T="test_validar_asignacion_ok_carga_contexto", F="test_validar_asignacion_sede_inexistente_404"),
        4: P("ValidarAsignacionHandler", "if not fe:", T="test_validar_asignacion_ok_carga_contexto", F="test_validar_asignacion_sin_asignacion_403"),
        6: P("VerificarFaceHandler", 'if ctx.punch_type != "check_in":',
             T="test_face_handler_requires_aws", F="test_face_handler_skips_on_checkout"),
        7: P("VerificarFaceHandler", "if not ctx.face_aws_configured:",
             T="test_face_handler_rejects_bad_token", F="test_face_handler_requires_aws"),
        9: P("VerificarFaceHandler", "if not token or not verifier",
             T="test_face_handler_accepts_valid_token", F="test_face_handler_rejects_bad_token"),
        11: P("ExigirSinEntradaAbiertaHandler", "if reject:", nth=2,
              T="test_exigir_sin_entrada_abierta_aborts_when_open", F="test_exigir_sin_entrada_abierta_ok"),
        13: P("ValidarGPSHandler", "if not is_valid:",
              T="test_validar_gps_ok_inside", F="test_validar_gps_aborts_outside_radius"),
    },
    paths=[
        ([1, "2T", "4T", "6T", "7T", "9T", "11F", "13T", 15, 16], "Éxito: check-in persistido", "test_face_handler_rejects_bad_token + test_validar_gps_ok_inside"),
        ([1, "2F", 3, 16], "404 sede inexistente", None),
        ([1, "2T", "4F", 5, 16], "403 sin asignación", None),
        ([1, "2T", "4T", "6F", "11F", "13T", 15, 16], "Check-out: no exige facial", "test_face_handler_skips_on_checkout"),
        ([1, "2T", "4T", "6T", "7F", 8, 16], "503 facial no configurado", "test_face_handler_requires_aws"),
        ([1, "2T", "4T", "6T", "7T", "9F", 10, 16], "400 token facial inválido", "test_face_handler_rejects_bad_token"),
        ([1, "2T", "4T", "6T", "7T", "9T", "11T", 12, 16], "400 doble entrada", "test_exigir_sin_entrada_abierta_aborts_when_open"),
        ([1, "2T", "4T", "6T", "7T", "9T", "11F", "13F", 14, 16], "400 fuera de la geocerca", "test_validar_gps_aborts_outside_radius"),
    ],
    notes=[
        "Cada handler de la cadena decide una sola cosa; la cadena se corta en el primer abort.",
        "Los tests ejercitan cada handler por separado y además recorren la cadena completa (éxito y aborto); la sesión de base de datos se simula con un doble que responde por modelo.",
    ],
)

# ---- FIC-002 -------------------------------------------------------------
graph(
    id="fic002",
    cu="CU-FIC-002",
    test_md="test_fic_002_registrar_check_out.md",
    title="Cadena de validación de check-out",
    unit="punch_validation_chain.py — cadena de check-out (Asignación → Entrada abierta → GPS → Persistir)",
    file="punch_validation_chain.py",
    nodes={
        1: ("s", "Inicio: se invoca la cadena"),
        2: ("p", "¿La sede existe?"),
        3: ("a", "Aborta 404: sede inexistente"),
        4: ("p", "¿Empleado asignado y activo en la sede?"),
        5: ("a", "Aborta 403: sin asignación"),
        6: ("p", "¿Hay una entrada abierta?"),
        7: ("a", "Aborta 400: sin entrada abierta"),
        8: ("p", "¿Dentro del radio de la sede?"),
        9: ("a", "Aborta 400: fuera de la geocerca"),
        10: ("x", "Persiste la Fichada"),
        11: ("e", "Fin"),
    },
    succ={1: 2, 2: (4, 3), 3: 11, 4: (6, 5), 5: 11, 6: (8, 7), 7: 11, 8: (10, 9), 9: 11, 10: 11},
    preds={
        2: P("ValidarAsignacionHandler", "if not factory:", T="test_validar_asignacion_ok_carga_contexto", F="test_validar_asignacion_sede_inexistente_404"),
        4: P("ValidarAsignacionHandler", "if not fe:", T="test_validar_asignacion_ok_carga_contexto", F="test_validar_asignacion_sin_asignacion_403"),
        6: P("ExigirCheckInAbiertoHandler", "if reject:", nth=1,
             T="test_exigir_check_in_abierto_ok", F="test_exigir_check_in_abierto_aborts"),
        8: P("ValidarGPSHandler", "if not is_valid:",
             T="test_validar_gps_ok_inside", F="test_validar_gps_aborts_outside_radius"),
    },
    paths=[
        ([1, "2T", "4T", "6T", "8T", 10, 11], "Éxito: check-out persistido", "test_exigir_check_in_abierto_ok + test_validar_gps_ok_inside"),
        ([1, "2F", 3, 11], "404 sede inexistente", None),
        ([1, "2T", "4F", 5, 11], "403 sin asignación", None),
        ([1, "2T", "4T", "6F", 7, 11], "400 sin entrada abierta", "test_exigir_check_in_abierto_aborts"),
        ([1, "2T", "4T", "6T", "8F", 9, 11], "400 fuera de la geocerca", "test_validar_gps_aborts_outside_radius"),
    ],
    notes=["Misma cadena que el check-in sin el handler facial; la condición de la entrada abierta es la inversa."],
)

# ---- SUP-001a ------------------------------------------------------------
graph(
    id="sup001a",
    cu="CU-SUP-001",
    test_md="test_sup_001_ver_tablero_dia.md",
    title="Estado de asistencia del día (Strategy)",
    unit="attendance_status.py — resolve_attendance_status (selección de estrategia + cálculo del estado)",
    file="attendance_status.py",
    nodes={
        1: ("s", "Inicio: resolve_attendance_status"),
        2: ("p", "¿Turno nocturno?"),
        3: ("x", "Estrategia nocturna (sin alerta de salida anticipada)"),
        4: ("x", "Estrategia estándar (con alerta de salida anticipada)"),
        5: ("p", "¿Hay turno asignado?"),
        6: ("p", "¿Hay check-in? (sin turno)"),
        7: ("r", "present"),
        8: ("r", "no_shift"),
        9: ("p", "¿Hay check-in? (con turno)"),
        10: ("p", "¿El día es anterior a hoy?"),
        11: ("r", "absent"),
        12: ("p", "¿El día es posterior a hoy?"),
        13: ("r", "scheduled"),
        14: ("p", "¿Ahora dentro de la gracia del turno?"),
        15: ("r", "scheduled (en gracia)"),
        16: ("r", "absent (gracia vencida)"),
        17: ("p", "¿Aplica salida anticipada y hay check-out?"),
        18: ("p", "¿Salió ≥ umbral antes del fin de turno?"),
        19: ("r", "early_exit"),
        20: ("p", "¿Llegó tarde?"),
        21: ("r", "late"),
        22: ("r", "present"),
        23: ("e", "Fin"),
    },
    succ={1: 2, 2: (3, 4), 3: 5, 4: 5, 5: (9, 6), 6: (7, 8), 7: 23, 8: 23, 9: (17, 10),
          10: (11, 12), 11: 23, 12: (13, 14), 13: 23, 14: (15, 16), 15: 23, 16: 23,
          17: (18, 20), 18: (19, 20), 19: 23, 20: (21, 22), 21: 23, 22: 23},
    preds={
        2: P("select_estrategia_estado", "if shift is not None and is_overnight_shift(shift):",
             T="test_select_estrategia_diurno_vs_nocturno", F="test_select_estrategia_diurno_vs_nocturno"),
        5: P("calcular", "if not shift:", T="test_status_no_shift", F="test_status_absent_past_day"),
        6: P("calcular", "if has_check_in:", T="test_status_sin_turno_con_check_in_present", F="test_status_no_shift"),
        9: P("calcular", "if not has_check_in:", T="test_status_absent_past_day", F="test_status_late_and_present"),
        10: P("_status_without_check_in", "if target_day < today:", T="test_status_absent_past_day", F="test_status_scheduled_future"),
        12: P("_status_without_check_in", "if target_day > today:", T="test_status_scheduled_future", F="test_status_hoy_sin_check_in_gracia_vencida_absent"),
        14: P("_status_without_check_in", "if now_utc_naive <= grace_until:", T="test_status_hoy_dentro_de_gracia_scheduled", F="test_status_hoy_sin_check_in_gracia_vencida_absent"),
        17: P("_status_after_check_in", "if apply_early_exit and has_check_out",
              T="test_status_early_exit", F="test_overnight_strategy_skips_early_exit"),
        18: P("_status_after_check_in", "if early_secs >=", T="test_status_early_exit", F="test_status_salida_poco_antes_no_es_early_exit"),
        20: P("_status_after_check_in", "if is_late:", T="test_status_late_and_present", F="test_status_late_and_present"),
    },
    paths=[
        ([1, "2F", 4, "5T", "9T", "17F", "20F", 22, 23], "present (turno diurno)", "test_status_late_and_present"),
        ([1, "2T", 3, "5T", "9T", "17F", "20F", 22, 23], "present (turno nocturno)", "test_overnight_strategy_skips_early_exit"),
        ([1, "2F", 4, "5F", "6F", 8, 23], "no_shift", "test_status_no_shift"),
        ([1, "2F", 4, "5F", "6T", 7, 23], "present (sin turno, con check-in)", None),
        ([1, "2F", 4, "5T", "9F", "10T", 11, 23], "absent (día pasado)", "test_status_absent_past_day"),
        ([1, "2F", 4, "5T", "9F", "10F", "12T", 13, 23], "scheduled (día futuro)", "test_status_scheduled_future"),
        ([1, "2F", 4, "5T", "9F", "10F", "12F", "14T", 15, 23], "scheduled (hoy, en gracia)", None),
        ([1, "2F", 4, "5T", "9F", "10F", "12F", "14F", 16, 23], "absent (hoy, gracia vencida)", None),
        ([1, "2F", 4, "5T", "9T", "17T", "18T", 19, 23], "early_exit", "test_status_early_exit"),
        ([1, "2F", 4, "5T", "9T", "17T", "18F", "20F", 22, 23], "present (salida sin alerta)", None),
        ([1, "2F", 4, "5T", "9T", "17F", "20T", 21, 23], "late", "test_status_late_and_present"),
    ],
    notes=["La selección de estrategia (nodos 2–4) y el cálculo (nodos 5–22) se dibujan juntos porque el patrón Strategy solo cambia el valor de «aplica salida anticipada»."],
)

# ---- SUP-001b ------------------------------------------------------------
graph(
    id="sup001b",
    cu="CU-SUP-001",
    test_md="test_sup_001_ver_tablero_dia.md",
    title="Estado de completitud de la jornada",
    unit="attendance_status.py — resolve_day_completion",
    file="attendance_status.py",
    nodes={
        1: ("s", "Inicio: resolve_day_completion"),
        2: ("p", "¿Hay check-in?"),
        3: ("r", "none"),
        4: ("p", "¿Hay check-out?"),
        5: ("r", "complete"),
        6: ("p", "¿El día es hoy o futuro?"),
        7: ("r", "in_progress"),
        8: ("r", "incomplete"),
        9: ("e", "Fin"),
    },
    succ={1: 2, 2: (4, 3), 3: 9, 4: (5, 6), 5: 9, 6: (7, 8), 7: 9, 8: 9},
    preds={
        2: P("resolve_day_completion", "if not has_check_in:", T="test_completion_complete", F="test_completion_none_without_in"),
        4: P("resolve_day_completion", "if has_check_out:", T="test_completion_complete", F="test_completion_in_progress_today"),
        6: P("resolve_day_completion", "if target_day >= today:", T="test_completion_in_progress_today", F="test_completion_incomplete_past"),
    },
    paths=[
        ([1, "2T", "4T", 5, 9], "complete", "test_completion_complete"),
        ([1, "2F", 3, 9], "none", "test_completion_none_without_in"),
        ([1, "2T", "4F", "6T", 7, 9], "in_progress", "test_completion_in_progress_today"),
        ([1, "2T", "4F", "6F", 8, 9], "incomplete", "test_completion_incomplete_past"),
    ],
    notes=[],
)

# ---- SUP-005a ------------------------------------------------------------
graph(
    id="sup005a",
    cu="CU-SUP-005",
    test_md="test_sup_005_consultar_horas_equipo.md",
    title="Reparto de minutos trabajados (normal / 50 % / 100 %)",
    unit="overtime_rules.py — split_worked_minutes (incluye _day_premium_pct en línea)",
    file="overtime_rules.py",
    nodes={
        1: ("s", "Inicio: split_worked_minutes"),
        2: ("p", "¿Salida anterior a la entrada?"),
        3: ("r", "Retorna (0, 0, 0)"),
        4: ("p", "¿Minutos trabajados ≤ 0?"),
        5: ("r", "Retorna (0, 0, 0)"),
        6: ("p", "¿Feriado con recargo 50/100?"),
        7: ("r", "Todo el día al recargo del feriado"),
        8: ("p", "¿Domingo con recargo 50/100?"),
        9: ("r", "Todo el día al recargo del domingo"),
        10: ("p", "¿Sábado con recargo 50/100?"),
        11: ("r", "Todo el día al recargo del sábado"),
        12: ("p", "¿El turno no tiene horario definido?"),
        13: ("r", "Todo normal"),
        14: ("p", "¿Turno nocturno (fin ≤ inicio)?"),
        15: ("x", "Fin de turno = día siguiente"),
        16: ("x", "Calcula minutos posteriores al fin de turno"),
        17: ("p", "¿Posteriores < 0?"),
        18: ("x", "Posteriores = 0"),
        19: ("p", "¿Posteriores > trabajados?"),
        20: ("x", "Posteriores = trabajados"),
        21: ("x", "Reparte: dentro del turno + extras según política"),
        22: ("e", "Fin"),
    },
    succ={1: 2, 2: (3, 4), 3: 22, 4: (5, 6), 5: 22, 6: (7, 8), 7: 22, 8: (9, 10), 9: 22,
          10: (11, 12), 11: 22, 12: (13, 14), 13: 22, 14: (15, 16), 15: 16, 16: 17,
          17: (18, 19), 18: 19, 19: (20, 21), 20: 21, 21: 22},
    preds={
        2: P("split_worked_minutes", "if co < ci:", T="test_checkout_before_checkin_returns_zero", F="test_weekday_within_shift_all_normal"),
        4: P("split_worked_minutes", "if worked <= 0:", T="test_zero_minutes_worked_returns_zero", F="test_weekday_within_shift_all_normal"),
        6: P("_day_premium_pct", "if is_holiday_ar(day) and", T="test_holiday_all_100", F="test_weekday_within_shift_all_normal"),
        8: P("_day_premium_pct", "if is_sunday(day) and", T="test_sunday_all_100", F="test_weekday_within_shift_all_normal"),
        10: P("_day_premium_pct", "if is_saturday(day) and", T="test_saturday_all_premium", F="test_weekday_within_shift_all_normal"),
        12: P("split_worked_minutes", "if start_t is None or end_t is None:", T="test_no_shift_times_all_normal", F="test_weekday_within_shift_all_normal"),
        14: P("split_worked_minutes", "if overnight:", T="test_overnight_shift_extends_to_next_day", F="test_weekday_within_shift_all_normal"),
        17: P("split_worked_minutes", "if after < 0:", T=NF, F="test_weekday_within_shift_all_normal",
              extra="Inalcanzable: «posteriores» sale de un condicional que ya devuelve 0 si la salida no supera el inicio de extras."),
        19: P("split_worked_minutes", "if after > worked:", T=NF, F="test_weekday_within_shift_all_normal",
              extra="Inalcanzable: el inicio de extras nunca es anterior a la entrada, por lo que posteriores ≤ trabajados."),
    },
    paths=[
        ([1, "2F", "4F", "6F", "8F", "10F", "12F", "14F", 16, "17F", "19F", 21, 22], "Lun–vie: dentro del turno y extras posteriores", "test_weekday_within_shift_all_normal + test_weekday_overtime_after_shift_50"),
        ([1, "2T", 3, 22], "Salida anterior a la entrada: ceros", "test_checkout_before_checkin_returns_zero"),
        ([1, "2F", "4T", 5, 22], "Cero minutos trabajados: ceros", None),
        ([1, "2F", "4F", "6T", 7, 22], "Feriado: todo al recargo", "test_holiday_all_100"),
        ([1, "2F", "4F", "6F", "8T", 9, 22], "Domingo: todo al recargo", "test_sunday_all_100"),
        ([1, "2F", "4F", "6F", "8F", "10T", 11, 22], "Sábado: todo al recargo", None),
        ([1, "2F", "4F", "6F", "8F", "10F", "12T", 13, 22], "Sin horario de turno: todo normal", "test_no_shift_times_all_normal"),
        ([1, "2F", "4F", "6F", "8F", "10F", "12F", "14T", 15, 16, "17F", "19F", 21, 22], "Turno nocturno", None),
        ([1, "2F", "4F", "6F", "8F", "10F", "12F", "14F", 16, "17T", 18, "19F", 21, 22], "Ajuste «posteriores < 0» (defensivo)", None),
        ([1, "2F", "4F", "6F", "8F", "10F", "12F", "14F", 16, "17F", "19T", 20, 21, 22], "Ajuste «posteriores > trabajados» (defensivo)", None),
    ],
    notes=[
        "Las condiciones compuestas (por ejemplo «es feriado y la política lo recarga») se modelan como una sola decisión; los condicionales en una línea (ternarios) se modelan como sentencias.",
    ],
)

# ---- SUP-005b ------------------------------------------------------------
graph(
    id="sup005b",
    cu="CU-SUP-005",
    test_md="test_sup_005_consultar_horas_equipo.md",
    title="Refrigerio y tope diario de extras",
    unit="overtime_rules.py — finalize_hour_buckets (apply_break_minutes + apply_overtime_daily_cap)",
    file="overtime_rules.py",
    nodes={
        1: ("s", "Inicio: finalize_hour_buckets"),
        2: ("p", "¿Refrigerio ≤ 0?"),
        3: ("x", "Sin descuento de refrigerio"),
        4: ("x", "Descuenta refrigerio: normal → 50 % → 100 %"),
        5: ("p", "¿Tope diario ≤ 0?"),
        6: ("x", "Sin tope de extras"),
        7: ("p", "¿Extras ≤ tope?"),
        8: ("x", "Extras dentro del tope"),
        9: ("x", "Recorta extras al tope; el excedente vuelve a normal"),
        10: ("r", "Retorna los buckets"),
        11: ("e", "Fin"),
    },
    succ={1: 2, 2: (3, 4), 3: 5, 4: 5, 5: (6, 7), 6: 10, 7: (8, 9), 8: 10, 9: 10, 10: 11},
    preds={
        2: P("apply_break_minutes", "if remaining <= 0:", T="test_break_zero_minutes_no_deduction", F="test_break_minutes_deducts_from_normal_first"),
        5: P("apply_overtime_daily_cap", "if cap <= 0:", T="test_overtime_cap_disabled_when_zero", F="test_overtime_cap_moves_excess_to_normal"),
        7: P("apply_overtime_daily_cap", "if ot_total <= cap:", T="test_overtime_within_cap_unchanged", F="test_overtime_cap_moves_excess_to_normal"),
    },
    paths=[
        ([1, "2F", 4, "5F", "7F", 9, 10, 11], "Descuenta refrigerio y recorta extras", "test_finalize_break_then_cap"),
        ([1, "2T", 3, "5F", "7F", 9, 10, 11], "Sin refrigerio; recorta extras", None),
        ([1, "2F", 4, "5T", 6, 10, 11], "Con refrigerio; sin tope", None),
        ([1, "2F", 4, "5F", "7T", 8, 10, 11], "Con refrigerio; extras dentro del tope", None),
    ],
    notes=[],
)

# ---- SUP-006a ------------------------------------------------------------
graph(
    id="sup006a",
    cu="CU-SUP-006",
    test_md="test_sup_006_revisar_inconsistencias.md",
    title="Anomalías por recorrido de fichadas (concurrent_open / orphan_checkout)",
    unit="punch_inconsistencies.py — inconsistencies_from_punches, primer recorrido (pila de entradas abiertas)",
    file="punch_inconsistencies.py",
    nodes={
        1: ("s", "Inicio: recorrido lineal de fichadas"),
        2: ("p", "¿Quedan fichadas por recorrer?"),
        3: ("p", "¿Es check_in?"),
        4: ("p", "¿Hay una entrada abierta apilada?"),
        5: ("p", "¿El día de la entrada previa está en el período?"),
        6: ("x", "Registra concurrent_open"),
        7: ("x", "Apila la entrada"),
        8: ("p", "¿Es check_out?"),
        9: ("p", "¿Hay una entrada abierta apilada? (check_out)"),
        10: ("x", "Desapila (cierra la jornada)"),
        11: ("p", "¿El día de la salida está en el período?"),
        12: ("x", "Registra orphan_checkout"),
        13: ("e", "Fin del recorrido"),
    },
    succ={1: 2, 2: (3, 13), 3: (4, 8), 4: (5, 7), 5: (6, 7), 6: 7, 7: 2, 8: (9, 2),
          9: (10, 11), 10: 2, 11: (12, 2), 12: 2},
    preds={
        2: P("inconsistencies_from_punches", "for p in sorted_punches:", T="test_inconsistencies_from_open_session", F="test_inconsistencies_from_open_session"),
        3: P("inconsistencies_from_punches", 'if p.punch_type == "check_in":', T="test_inconsistencies_from_open_session", F="test_orphan_checkout"),
        4: P("inconsistencies_from_punches", "if open_stack:", nth=1, T="test_concurrent_open", F="test_inconsistencies_from_open_session"),
        5: P("inconsistencies_from_punches", "if from_day <= prev_day <= to_day:", T="test_concurrent_open", F="test_concurrent_open_ignored_when_previous_outside_period"),
        8: P("inconsistencies_from_punches", 'elif p.punch_type == "check_out":', T="test_orphan_checkout", F=NF,
             extra="Inalcanzable: una fichada solo puede ser check_in o check_out."),
        9: P("inconsistencies_from_punches", "if open_stack:", nth=2, T="test_late_and_early_vs_shift", F="test_orphan_checkout"),
        11: P("inconsistencies_from_punches", "elif from_day <= work_date <= to_day:", T="test_orphan_checkout", F="test_orphan_checkout_outside_period_is_ignored"),
    },
    paths=[
        ([1, "2F", 13], "Sin fichadas", "test_inconsistencies_from_open_session"),
        ([1, "2T", "3T", "4F", 7, "2F", 13], "Entrada sin jornada previa abierta", "test_inconsistencies_from_open_session"),
        ([1, "2T", "3T", "4T", "5T", 6, 7, "2F", 13], "concurrent_open", "test_concurrent_open"),
        ([1, "2T", "3T", "4T", "5F", 7, "2F", 13], "Entrada previa fuera del período", None),
        ([1, "2T", "3F", "8T", "9T", 10, "2F", 13], "Salida que cierra su entrada", "test_late_and_early_vs_shift"),
        ([1, "2T", "3F", "8T", "9F", "11T", 12, "2F", 13], "orphan_checkout", "test_orphan_checkout"),
        ([1, "2T", "3F", "8T", "9F", "11F", "2F", 13], "Salida huérfana fuera del período", None),
        ([1, "2T", "3F", "8F", "2F", 13], "Fichada de otro tipo (defensivo)", None),
    ],
    notes=["El recorrido es un bucle: las aristas que vuelven al nodo 2 cierran un ciclo; los 8 caminos son la base de ciclos independientes (V(G) = 8)."],
)

# ---- SUP-006b ------------------------------------------------------------
graph(
    id="sup006b",
    cu="CU-SUP-006",
    test_md="test_sup_006_revisar_inconsistencias.md",
    title="Anomalías por sesión (missing_checkout / long_open / late / early)",
    unit="punch_inconsistencies.py — inconsistencies_from_punches, segundo recorrido (sesiones entrada–salida)",
    file="punch_inconsistencies.py",
    nodes={
        1: ("s", "Inicio: recorrido de sesiones"),
        2: ("p", "¿Quedan sesiones por recorrer?"),
        3: ("p", "¿La sesión no tiene entrada?"),
        4: ("p", "¿La entrada está fuera del período?"),
        5: ("p", "¿La sesión está abierta (sin salida)?"),
        6: ("x", "Clasifica con classify_open_session"),
        7: ("p", "¿No es anomalía (clasificación vacía)?"),
        8: ("p", "¿Ya hay concurrent_open sobre esa entrada?"),
        9: ("x", "Sin efecto (se reporta igual)"),
        10: ("x", "Registra missing_checkout / long_open"),
        11: ("p", "¿Sin turnos asignados o sin zona horaria?"),
        12: ("p", "¿Sin turno ese día?"),
        13: ("p", "¿Entró tarde (pasada la gracia)?"),
        14: ("x", "Registra late_checkin"),
        15: ("p", "¿Hay salida y el turno es diurno?"),
        16: ("p", "¿Salió ≥ umbral antes del fin de turno?"),
        17: ("x", "Registra early_checkout"),
        18: ("e", "Fin"),
    },
    succ={1: 2, 2: (3, 18), 3: (2, 4), 4: (2, 5), 5: (6, 11), 6: 7, 7: (2, 8), 8: (9, 10),
          9: 10, 10: 2, 11: (2, 12), 12: (2, 13), 13: (14, 15), 14: 15, 15: (16, 2),
          16: (17, 2), 17: 2},
    preds={
        2: P("inconsistencies_from_punches", "for cin, cout in sessions:", T="test_inconsistencies_from_open_session", F="test_inconsistencies_from_open_session"),
        3: P("inconsistencies_from_punches", "if cin is None:", T=NF, F="test_inconsistencies_from_open_session",
             extra="Inalcanzable: build_sessions_from_punches arma cada sesión a partir de una entrada (las salidas sin entrada previa no generan sesión), de modo que cin nunca es None."),
        4: P("inconsistencies_from_punches", "if work_date < from_day or work_date > to_day:", T="test_session_entry_outside_period_is_ignored", F="test_inconsistencies_from_open_session"),
        5: P("inconsistencies_from_punches", "if cout is None:", T="test_inconsistencies_from_open_session", F="test_late_and_early_vs_shift"),
        7: P("inconsistencies_from_punches", "if not kind:", T="test_open_session_in_progress_not_reported", F="test_inconsistencies_from_open_session"),
        8: P("inconsistencies_from_punches", "if any(", T="test_concurrent_open", F="test_inconsistencies_from_open_session"),
        11: P("inconsistencies_from_punches", "if not shift_by_day or tz is None:", T="test_closed_session_without_shifts_is_not_evaluated", F="test_late_and_early_vs_shift"),
        12: P("inconsistencies_from_punches", "if shift is None:", T="test_closed_session_without_shift_that_day", F="test_late_and_early_vs_shift"),
        13: P("inconsistencies_from_punches", "if late:", T="test_late_and_early_vs_shift", F="test_closed_session_on_time_has_no_anomaly"),
        15: P("inconsistencies_from_punches", "if cout is not None and not is_overnight_shift(shift):", T="test_late_and_early_vs_shift", F="test_overnight_session_has_no_early_checkout"),
        16: P("inconsistencies_from_punches", "if early_mins >= EARLY_EXIT_WARN_MINUTES:", T="test_late_and_early_vs_shift", F="test_closed_session_on_time_has_no_anomaly"),
    },
    paths=[
        ([1, "2F", 18], "Sin sesiones", "test_inconsistencies_from_open_session"),
        ([1, "2T", "3T", "2F", 18], "Sesión sin entrada (se ignora)", None),
        ([1, "2T", "3F", "4T", "2F", 18], "Entrada fuera del período (se ignora)", None),
        ([1, "2T", "3F", "4F", "5T", 6, "7T", "2F", 18], "Abierta sin anomalía todavía", None),
        ([1, "2T", "3F", "4F", "5T", 6, "7F", "8F", 10, "2F", 18], "missing_checkout / long_open", "test_inconsistencies_from_open_session"),
        ([1, "2T", "3F", "4F", "5T", 6, "7F", "8T", 9, 10, "2F", 18], "Abierta con concurrent_open previo", "test_concurrent_open"),
        ([1, "2T", "3F", "4F", "5F", "11T", "2F", 18], "Sesión cerrada sin turnos o sin zona horaria", None),
        ([1, "2T", "3F", "4F", "5F", "11F", "12T", "2F", 18], "Sesión cerrada sin turno ese día", None),
        ([1, "2T", "3F", "4F", "5F", "11F", "12F", "13T", 14, "15T", "16T", 17, "2F", 18], "late_checkin y early_checkout", "test_late_and_early_vs_shift"),
        ([1, "2T", "3F", "4F", "5F", "11F", "12F", "13F", "15T", "16T", 17, "2F", 18], "Solo early_checkout", None),
        ([1, "2T", "3F", "4F", "5F", "11F", "12F", "13F", "15F", "2F", 18], "Sin salida evaluable (turno nocturno)", None),
        ([1, "2T", "3F", "4F", "5F", "11F", "12F", "13F", "15T", "16F", "2F", 18], "Salida dentro de lo esperado", None),
    ],
    notes=[],
)

# ---- SUP-006c ------------------------------------------------------------
graph(
    id="sup006c",
    cu="CU-SUP-006",
    test_md="test_sup_006_revisar_inconsistencias.md",
    title="Clasificación de una sesión abierta",
    unit="punch_inconsistencies.py — classify_open_session",
    file="punch_inconsistencies.py",
    nodes={
        1: ("s", "Inicio: classify_open_session"),
        2: ("p", "¿El día de trabajo es anterior a hoy?"),
        3: ("r", "missing_checkout"),
        4: ("p", "¿Antigüedad ≥ umbral de jornada larga?"),
        5: ("r", "long_open"),
        6: ("r", "None (no es anomalía aún)"),
        7: ("e", "Fin"),
    },
    succ={1: 2, 2: (3, 4), 3: 7, 4: (5, 6), 5: 7, 6: 7},
    preds={
        2: P("classify_open_session", "if work_date < today:", T="test_classify_missing_checkout_past_day", F="test_classify_long_open_today"),
        4: P("classify_open_session", "if age >= timedelta(hours=long_open_hours):", T="test_classify_long_open_today", F="test_classify_in_progress_not_anomaly"),
    },
    paths=[
        ([1, "2T", 3, 7], "missing_checkout", "test_classify_missing_checkout_past_day"),
        ([1, "2F", "4T", 5, 7], "long_open", "test_classify_long_open_today"),
        ([1, "2F", "4F", 6, 7], "None (en curso)", "test_classify_in_progress_not_anomaly"),
    ],
    notes=[],
)

# ───────────────────────────── utilidades ──────────────────────────────────

KIND_STYLE = {
    "s": dict(shape="ellipse", fillcolor="#E2E3E5"),
    "p": dict(shape="diamond", fillcolor="#FFF3CD"),
    "x": dict(shape="box", style="rounded,filled", fillcolor="#DCE9F9"),
    "a": dict(shape="box", style="rounded,filled", fillcolor="#F8D7DA"),
    "r": dict(shape="box", style="rounded,filled", fillcolor="#D4EDDA"),
    "e": dict(shape="ellipse", fillcolor="#E2E3E5", peripheries="2"),
}
KIND_NAME = {"s": "Inicio", "p": "Decisión", "x": "Sentencia", "a": "Aborto (error)", "r": "Resultado", "e": "Fin"}


def all_test_names() -> set[str]:
    names = set()
    for f in TESTS.glob("test_*.py"):
        names.update(re.findall(r"^def (test_\w+)", f.read_text(encoding="utf-8"), re.M))
    return names


def line_of(file: str, snippet: str, nth: int) -> int:
    lines = (SERVICES / file).read_text(encoding="utf-8").splitlines()
    hits = [i + 1 for i, ln in enumerate(lines) if snippet in ln]
    assert len(hits) >= nth, f"{file}: no encuentro «{snippet}» (ocurrencia {nth})"
    return hits[nth - 1]


def parse_tok(tok):
    if isinstance(tok, int):
        return tok, None
    return int(tok[:-1]), tok[-1]


def verify_and_enrich(g, known_tests):
    nodes, succ, preds = g["nodes"], g["succ"], g["preds"]
    pred_nodes = {n for n, (k, _) in nodes.items() if k == "p"}
    assert pred_nodes == set(preds), f"{g['id']}: predicados sin spec {pred_nodes ^ set(preds)}"
    assert set(succ) == set(nodes) - {max(nodes)}, f"{g['id']}: nodos sin sucesor"
    for n in pred_nodes:
        assert isinstance(succ[n], tuple), f"{g['id']}: {n} debe ser decisión"
    for n, s in succ.items():
        if n not in pred_nodes:
            assert isinstance(s, int)
    N = len(nodes)
    E = sum(2 if isinstance(s, tuple) else 1 for s in succ.values())
    Pn = len(pred_nodes)
    assert E - N + 2 == Pn + 1, f"{g['id']}: V(G) no cierra (E={E}, N={N}, P={Pn})"
    g.update(N=N, E=E, P=Pn, V=Pn + 1)
    assert len(g["paths"]) == g["V"], f"{g['id']}: {len(g['paths'])} caminos != V(G) {g['V']}"

    for n, p in preds.items():
        p["line"] = line_of(g["file"], p["snippet"], p["nth"])
        for k in ("T", "F"):
            v = p[k]
            if v not in (None, NF):
                assert v in known_tests, f"{g['id']}: test inexistente {v}"

    # caminos
    seen_edges = set()
    enriched = []
    for toks, result, tests in g["paths"]:
        assert parse_tok(toks[0])[0] == 1 and parse_tok(toks[-1])[0] == max(nodes)
        status = "ok"
        for a, b in zip(toks, toks[1:]):
            na, oa = parse_tok(a)
            nb, _ = parse_tok(b)
            if oa is None:
                assert succ[na] == nb, f"{g['id']}: arista {na}->{nb} inexistente"
            else:
                assert succ[na][0 if oa == "T" else 1] == nb, f"{g['id']}: {na}{oa}->{nb} inexistente"
            seen_edges.add((na, nb, oa))
        tl, missing, nfl = [], [], []
        for t in toks:
            n, o = parse_tok(t)
            if o:
                v = preds[n][o]
                lab = f"{n} {'sí' if o == 'T' else 'no'}"
                if v == NF:
                    nfl.append(lab)
                elif v is None:
                    missing.append(lab)
                elif v not in tl:
                    tl.append(v)
        status = "nf" if nfl else ("gap" if missing else "ok")
        if nfl:
            txt = "No alcanzable (" + ", ".join(nfl) + ")"
        elif missing:
            txt = "Sin test: " + ", ".join(missing)
        else:
            txt = "Todas con test"
        enriched.append(dict(nodes=[parse_tok(t)[0] for t in toks], toks=toks, result=result, tests=tl, status=status, text=txt))
    # todas las aristas deben estar en algún camino
    for n, s in succ.items():
        for i, tgt in enumerate(s if isinstance(s, tuple) else (s,)):
            o = None if not isinstance(s, tuple) else ("T" if i == 0 else "F")
            assert (n, tgt, o) in seen_edges, f"{g['id']}: arista {n}->{tgt} sin camino"
    g["paths_x"] = enriched

    tot = cov = 0
    for p in preds.values():
        for k in ("T", "F"):
            if p[k] == NF:
                continue
            tot += 1
            cov += p[k] is not None
    g.update(br_total=tot, br_cov=cov, br_nf=sum(1 for p in preds.values() for k in ('T','F') if p[k] == NF))


def wrap(s, w=26):
    return "\\n".join(textwrap.wrap(s, w)) or s


def make_dot(g, compact=False) -> str:
    out = ["digraph G {", f'  rankdir=TB; nodesep={0.25 if compact else 0.3}; ranksep={0.18 if compact else 0.3};',
           '  node [fontname="Helvetica", fontsize=10, style=filled, color="#555555", margin="0.08,0.04"];',
           '  edge [fontname="Helvetica", fontsize=9, color="#444444"];']
    for n, (k, label) in g["nodes"].items():
        st = dict(KIND_STYLE[k])
        if compact:
            st.update(shape="circle", style="filled", fixedsize="true", width="0.4", height="0.4", margin="0", fontsize="11")
            if k == "e":
                st["peripheries"] = "2"
            attrs = ", ".join(f'{a}="{v}"' for a, v in st.items())
            out.append(f'  n{n} [label="{n}", {attrs}];')
            continue
        w = 20 if k == "p" else 26
        attrs = ", ".join(f'{a}="{v}"' for a, v in st.items())
        out.append(f'  n{n} [label="{n}\\n{wrap(label, w)}", {attrs}];')
    for n, s in g["succ"].items():
        if isinstance(s, tuple):
            for lab, tgt in zip(("sí", "no"), s):
                back = ", constraint=false" if tgt < n else ""
                out.append(f'  n{n} -> n{tgt} [label="{lab}"{back}];')
        else:
            back = " [constraint=false]" if s < n else ""
            out.append(f"  n{n} -> n{s}{back};")
    # hojas (aborto/resultado con un único predecesor decisión) al costado de su decisión
    indeg = {}
    for n, sc in g["succ"].items():
        for t in (sc if isinstance(sc, tuple) else (sc,)):
            indeg.setdefault(t, []).append(n)
    for n, (k, _) in g["nodes"].items():
        if k in ("a", "r") and len(indeg.get(n, [])) == 1:
            pr = indeg[n][0]
            if g["nodes"][pr][0] == "p":
                out.append(f"  {{rank=same; n{pr}; n{n};}}")
    out.append("}")
    return "\n".join(out)


def render(g):
    for compact, suffix in ((False, ""), (True, "_compacto")):
        dot = make_dot(g, compact)
        base = HERE / f"cfg_{g['id']}{suffix}"
        base.with_suffix(".dot").write_text(dot, encoding="utf-8")
        subprocess.run(["dot", "-Tsvg", str(base.with_suffix(".dot")), "-o", str(base.with_suffix(".svg"))], check=True)
        subprocess.run(["dot", "-Tpng", "-Gdpi=200", str(base.with_suffix(".dot")), "-o", str(base.with_suffix(".png"))], check=True)


ST_ICON = {"ok": "✅", "gap": "❌", "nf": "⚪"}


def cell(v):
    if v is None:
        return "❌ sin prueba"
    if v == NF:
        return "⚪ no alcanzable"
    return f"✅ `{v}`"


def md_graph(g, rel_img: str, heading="###") -> str:
    L = []
    L.append(f"{heading} {g['cu']} · {g['title']}")
    L.append("")
    L.append(f"Unidad: `{g['unit'].split(' — ')[0]}` — {g['unit'].split(' — ', 1)[1]}.")
    L.append("")
    L.append(f"![CFG {g['id']}]({rel_img}/cfg_{g['id']}.svg)")
    L.append("")
    L.append(f"**V(G) = {g['V']}** ({g['P']} decisiones + 1 = {g['E']} aristas − {g['N']} nodos + 2).")
    L.append("")
    L.append("**Decisiones y ramas** (cada decisión debe tener una prueba por cada salida):")
    L.append("")
    L.append("| Nodo | Decisión | Código | Sí | No |")
    L.append("|:----:|----------|--------|----|----|")
    for n, p in g["preds"].items():
        lab = g["nodes"][n][1]
        L.append(f"| {n} | {lab} | `{g['file']}:{p['line']}` | {cell(p['T'])} | {cell(p['F'])} |")
    L.append("")
    L.append("**Caminos independientes** (método del camino base). El criterio es de ramas: un camino queda al descubierto si alguna de sus ramas no tiene test.")
    L.append("")
    L.append("| Camino | Recorrido | Resultado | Tests de sus ramas | Ramas del camino |")
    L.append("|:------:|-----------|-----------|--------|--------|")
    for i, x in enumerate(g["paths_x"], 1):
        rec = "–".join(str(n) for n in x["nodes"])
        tests = "<br>".join(f"`{t}`" for t in x["tests"]) if x["tests"] else "—"
        L.append(f"| C{i} | {rec} | {x['result']} | {tests} | {ST_ICON[x['status']]} {x['text']} |")
    L.append("")
    L.append(
        f"Resumen: ramas cubiertas {g['br_cov']}/{g['br_total']}"
        + (f" (más {g['br_nf']} no alcanzable)" if g["br_nf"] else "")
        + "."
    )
    extras = [p["extra"] for p in g["preds"].values() if p["extra"]]
    for e in extras + g["notes"]:
        L.append("")
        L.append(f"> {e}")
    L.append("")
    return "\n".join(L)


def passed_tests() -> set[str]:
    """Tests que figuran PASSED en la última corrida registrada (evidence/pytest_last_run.txt)."""
    f = VV / "evidence" / "pytest_last_run.txt"
    return set(re.findall(r"::(test_\w+) PASSED", f.read_text(encoding="utf-8")))


def main():
    known = all_test_names()
    ok = passed_tests()
    for g in GRAPHS:
        verify_and_enrich(g, known)
        used = {p[k] for p in g["preds"].values() for k in ("T", "F") if p[k] not in (None, NF)}
        not_run = sorted(used - ok)
        assert not not_run, f"{g['id']}: tests que no figuran PASSED en pytest_last_run.txt: {not_run}"
        render(g)

    # JSON para el Word
    data = []
    for g in GRAPHS:
        data.append(dict(
            id=g["id"], cu=g["cu"], title=g["title"], unit=g["unit"], png=f"cfg_{g['id']}_compacto.png",
            legend=[[n, KIND_NAME[k], lab] for n, (k, lab) in g["nodes"].items()],
            V=g["V"], P=g["P"], N=g["N"], E=g["E"],
            br_cov=g["br_cov"], br_total=g["br_total"], br_nf=g["br_nf"],
            paths=[[f"C{i}", "–".join(str(n) for n in x["nodes"]), x["result"], x["text"]]
                   for i, x in enumerate(g["paths_x"], 1)],
        ))
    (HERE / "cfg_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    # documento general
    tb = sum(g["br_total"] for g in GRAPHS)
    cb = sum(g["br_cov"] for g in GRAPHS)
    head = [
        "# V&V — Grafos de flujo de control (CORE)",
        "",
        "> Generado por `diagrams/cfg/gen_cfg.py` a partir del código de `backend/app/services/` y de los nombres de los tests de `backend/tests/`. No editar a mano: se regenera.",
        "",
        "## Cómo leerlos",
        "",
        "- Cada **nodo numerado** es una decisión (rombo amarillo), una sentencia (azul), un aborto o error (rojo), un resultado (verde) o el inicio/fin (gris).",
        "- Las aristas de una decisión se rotulan **sí / no**. Las aristas que vuelven hacia atrás cierran un bucle.",
        "- **V(G)** (complejidad ciclomática) = decisiones + 1 = aristas − nodos + 2. Es la cantidad de **caminos independientes** que hay que recorrer.",
        "- **Criterio declarado: cobertura de ramas.** Una rama es una salida (sí o no) de una decisión; el criterio se cumple cuando cada una la recorre al menos un test.",
        "- Estado: ✅ cubierto por un test · ❌ sin prueba de unidad todavía · ⚪ no alcanzable (código defensivo que ninguna entrada puede ejecutar).",
        "- Las condiciones compuestas (`a and b`) se modelan como una sola decisión; las asignaciones condicionales de una línea, como sentencias.",
        "- **Alcance de los números de este documento:** cuentan las ramas de las decisiones modeladas en estos 9 grafos, asignando a cada una el test que la recorre (cada test citado figura PASSED en la [última corrida](evidence/pytest_last_run.txt)). Es una medición distinta de la de `pytest-cov`, que cuenta las ramas que detecta `coverage.py` en los 7 módulos completos (ver [evidencia](evidence/README.md)); no se usan como control cruzado una de otra.",
        "",
        "## Resumen",
        "",
        "| Grafo | CU | Unidad | V(G) | Ramas cubiertas |",
        "|-------|----|--------|:----:|:---------------:|",
    ]
    for g in GRAPHS:
        head.append(f"| {g['id']} | {g['cu']} | {g['title']} | {g['V']} | {g['br_cov']}/{g['br_total']} |")
    nfb = sum(g["br_nf"] for g in GRAPHS)
    head.append(f"| **Total** | | | {sum(g['V'] for g in GRAPHS)} | **{cb}/{tb}** (más {nfb} no alcanzables) |")
    head.append("")
    head.append(
        f"Las {nfb} ramas no alcanzables son código defensivo que ninguna entrada válida ejecuta; cada una se justifica en la nota de su grafo "
        "(marcadas ⚪)."
    )
    head.append("")
    body = [md_graph(g, "../../diagrams/cfg", "##") for g in GRAPHS]
    DOC_OUT.write_text("\n".join(head) + "\n" + "\n".join(body), encoding="utf-8")

    # bloque en cada test_*.md
    by_md: dict[str, list] = {}
    for g in GRAPHS:
        by_md.setdefault(g["test_md"], []).append(g)
    start, end = "<!-- CFG:start -->", "<!-- CFG:end -->"
    for name, gs in by_md.items():
        f = VV / name
        txt = f.read_text(encoding="utf-8")
        blk = [start, "## Grafo de flujo de control (criterio: ramas)", ""]
        blk.append(
            "Los grafos de las unidades de este CU se generan desde el código (ver "
            "[todos los grafos](cfg_grafos_flujo_control.md)). V(G) = decisiones + 1."
        )
        blk.append("")
        blk.append("| Grafo | Unidad | V(G) | Ramas cubiertas |")
        blk.append("|-------|--------|:----:|:---------------:|")
        for g in gs:
            blk.append(f"| {g['title']} | `{g['unit'].split(' — ')[0]}` | {g['V']} | {g['br_cov']}/{g['br_total']} |")
        blk.append("")
        for g in gs:
            blk.append(f"**{g['title']}**")
            blk.append("")
            blk.append(f"![CFG {g['id']}](../../diagrams/cfg/cfg_{g['id']}.svg)")
            blk.append("")
        blk.append(end)
        new = "\n".join(blk) + "\n"
        if start in txt:
            txt = re.sub(re.escape(start) + r".*?" + re.escape(end) + r"\n", lambda m: new, txt, flags=re.S)
        else:
            txt = txt.replace("\n## Casos\n", "\n" + new + "\n## Casos\n", 1)
            assert new in txt
        f.write_text(txt, encoding="utf-8")

    print(f"{len(GRAPHS)} grafos · ramas {cb}/{tb}")
    for g in GRAPHS:
        print(f"  {g['id']:8s} V={g['V']:2d} ramas {g['br_cov']}/{g['br_total']}")


if __name__ == "__main__":
    main()
