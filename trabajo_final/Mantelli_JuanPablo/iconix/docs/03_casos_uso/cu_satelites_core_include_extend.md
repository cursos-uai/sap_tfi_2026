# Satélites CORE — include (Validar…) / extend (menú)

> Criterio del curso (oral): **`<<include>>` = Validar algo** obligatorio para el camino feliz; **`<<extend>>` = opción de menú / flujo opcional** del CU base.  
> Meta: **≥5 include y ≥5 extend por cada CU CORE**.  
> Diagrama: [`d_cu_core_include_extend.puml`](../../diagrams/plantuml/d_cu_core_include_extend.puml)  
> Los satélites **nuevos** (FIC-01x / SUP-01x) son CU de apoyo (especificación corta acá); no exigen CDR completo.

---

## CU-FIC-001 · Registrar check-in

### Include (Validar…)
| ID | Nombre |
|----|--------|
| CU-AUTH-001 | Validar sesión |
| CU-GPS-001 | Validar ubicación GPS |
| CU-FACE-001 | Verificar identidad facial |
| CU-FIC-010 | Validar asignación a sede |
| CU-FIC-011 | Validar transición de entrada (sin jornada abierta) |

### Extend (menú / opcional)
| ID | Nombre | Cuándo |
|----|--------|--------|
| CU-FIC-003 | Consultar estado de jornada | Ver sesiones / estado desde la UI de fichada |
| CU-FIC-012 | Gestionar fuera de radio | GPS inválido → UI error + reintento |
| CU-FIC-013 | Reintentar verificación facial | Face rechazada |
| CU-FIC-014 | Completar enrolamiento facial | Falta foto enrolada (gate) |
| CU-FIC-015 | Seleccionar / cambiar sede de fichada | Elegir otra sede asignada |

---

## CU-FIC-002 · Registrar check-out

### Include (Validar…)
| ID | Nombre |
|----|--------|
| CU-AUTH-001 | Validar sesión |
| CU-GPS-001 | Validar ubicación GPS |
| CU-FIC-010 | Validar asignación a sede |
| CU-FIC-016 | Validar jornada abierta |
| CU-FIC-017 | Validar rol empleado para fichar |

### Extend (menú / opcional)
| ID | Nombre | Cuándo |
|----|--------|--------|
| CU-FIC-003 | Consultar estado de jornada | Ver jornada en curso |
| CU-FIC-012 | Gestionar fuera de radio | GPS inválido |
| CU-FIC-015 | Seleccionar / cambiar sede | Otra sede |
| CU-FIC-018 | Confirmar salida temprana | Aviso si salida muy cerca de la entrada |
| CU-FIC-019 | Consultar historial reciente | Menú: ver últimas fichadas antes/después de salir |

> Tras cerrar, “nueva entrada” (`CU-FIC-001`) es navegación/ciclo de UI, **no** `<<extend>>` (mismo criterio que “Ir al tablero”).

---

## CU-SUP-001 · Ver tablero del día

### Include (Validar…)
| ID | Nombre |
|----|--------|
| CU-AUTH-001 | Validar sesión |
| CU-SUP-010 | Validar alcance de supervisión |
| CU-SUP-011 | Validar sede y fecha del tablero |
| CU-SUP-012 | Validar equipo asignado |
| CU-SUP-013 | Validar turno vigente para estado |

### Extend (menú / opcional)
| ID | Nombre |
|----|--------|
| CU-SUP-004 | Forzar check-out de empleado |
| CU-SUP-002 | Exportar reportes |
| CU-SUP-003 | Consultar dispositivos |
| CU-SUP-005 | Consultar horas / pre-liq |
| CU-SUP-006 | Revisar inconsistencias / anomalías |
| CU-MSG-001 | Enviar mensaje directo *(extra)* |

---

## CU-SUP-005 · Consultar horas / pre-liquidación

### Include (Validar…)
| ID | Nombre |
|----|--------|
| CU-AUTH-001 | Validar sesión |
| CU-SUP-010 | Validar alcance de supervisión |
| CU-SUP-014 | Validar período de consulta |
| CU-SUP-015 | Validar política de liquidación del contrato |
| CU-SUP-016 | Validar filtros (sede / empleado / contrato) |

### Extend (menú / opcional)
| ID | Nombre |
|----|--------|
| CU-SUP-006 | Corregir fichada / abrir Anomalías (Editar) |
| CU-SUP-017 | Generar pre-liquidación (snapshot) |
| CU-SUP-018 | Exportar pre-liquidación (CSV / plantilla) |
| CU-SUP-019 | Marcar pre-liq como revisada |
| CU-SUP-025 | Filtrar / ver detalle diario |

> Navegación “Ir al tablero” (CU-SUP-001) es UI; el `<<extend>>` entre CORE va **solo** Tablero → Horas (en SUP-001), no al revés.

---

## CU-SUP-006 · Revisar inconsistencias y corregir fichadas

### Include (Validar…)
| ID | Nombre |
|----|--------|
| CU-AUTH-001 | Validar sesión |
| CU-SUP-010 | Validar alcance de supervisión |
| CU-SUP-014 | Validar período de consulta |
| CU-SUP-021 | Validar corrección (motivo + horario) |
| CU-SUP-022 | Validar coherencia de la fichada a corregir |

### Extend (menú / opcional)
| ID | Nombre |
|----|--------|
| CU-SUP-023 | Analizar con IA (opc. Solo doc) |
| CU-SUP-024 | Abrir documento de novedad |
| CU-SUP-025 | Filtrar anomalías / historial empleado |
| CU-NOV-002 | Resolver novedad (aprobar/rechazar) |
| CU-MSG-001 | Enviar mensaje al empleado |

> SUP-006 **extiende** a SUP-005 (Editar desde Horas). El tablero (`CU-SUP-001`) extiende **hacia** SUP-006. “Ir al tablero” / “volver a Horas” es navegación UI + efecto de RN-032, **no** `<<extend>>` inverso.

---

## Glosario rápido de satélites nuevos

| ID | Una línea |
|----|-----------|
| FIC-010 | Comprueba Legajo/AsignacionSede activa en la sede elegida |
| FIC-011 | Rechaza check-in si ya hay entrada abierta |
| FIC-012 | UI/flujo cuando la geocerca falla |
| FIC-013 | Reintento de FaceCapture tras rechazo |
| FIC-014 | Gate de enrolamiento si no hay foto |
| FIC-015 | Selector de sede en la UI de fichada |
| FIC-016 | Exige check_in abierto para salir |
| FIC-017 | Solo rol empleado ficha (móvil) |
| FIC-018 | Modal de confirmación salida temprana |
| FIC-019 | Consultar historial reciente de fichadas (menú check-out) |
| SUP-010 | Supervisor/dueño con alcance sobre el empleado/sede |
| SUP-011 | Sede+fecha válidas para armar tablero |
| SUP-012 | Hay empleados bajo SupervisorAsignacion |
| SUP-013 | Hay turno vigente (o marca no_shift) |
| SUP-014 | from/to de período coherentes |
| SUP-015 | Lee política OT/break/cap del Contrato |
| SUP-016 | Aplica filtros de la solapa Horas |
| SUP-017 | Crea snapshot PreLiquidacion |
| SUP-018 | Descarga CSV/plantilla |
| SUP-019 | Pasa borrador → revisado |
| SUP-021 | Motivo obligatorio + horarios válidos en Command |
| SUP-022 | Punch/día coherente antes de mutar |
| SUP-023 | Análisis con IA opcional |
| SUP-024 | Abre archivo de la Novedad |
| SUP-025 | Filtros de lista / chip historial |
