# Prototipo GUI — Storyboard (M1)

> **ICONIX:** Los requerimientos de comportamiento se capturan con narrativa + secuencia de pantallas (GUI storyboard).  
> Fuente: Apunte ICONIX v0.2, sección *GUI Storyboarding*.

---

## Artefacto

| Campo | Valor |
|-------|-------|
| Archivo | [prototipo HTML publicado](https://sicheck.sicorpsrl.com.ar/prototipo-sicheck.html) · también pestaña **Prototipo GUI** del [Atlas](https://sicheck.sicorpsrl.com.ar/atlas/) |
| Tipo | Prototipo HTML estático navegable |
| Alcance | Demo comercial / Milestone 1 — **no es la app en producción** |

---

## Pantallas (Boundaries) identificadas

| ID UI | Pantalla | Rol | CU relacionados |
|-------|----------|-----|-----------------|
| UI-LOGIN | Iniciar sesión | Todos | CU-AUTH-002 |
| UI-FIC-FICHADA | Fichada — selector sede | Empleado | CU-FIC-001, CU-FIC-002, CU-FIC-003 |
| UI-FIC-CHECKIN | Botón Check-in + GPS OK | Empleado | CU-FIC-001, CU-GPS-001 |
| UI-FIC-FACE | Reconocimiento facial (enrol primer login con aviso de uso de la foto y aceptación / verify check-in) | Empleado | CU-FACE-001 |
| UI-FIC-CHECKOUT | Jornada en curso + Check-out | Empleado | CU-FIC-002 |
| UI-FIC-ERROR-RADIO | Fuera de sede | Empleado | CU-GPS-001 |
| UI-PERFIL | Perfil empleado | Empleado | CU-FIC-003 |
| UI-KIO-PAIR | Emparejar tablet (`/kiosk`) | Dueño | CU-KIO-001, CU-KIO-002 |
| UI-KIO-FICHADA | Legajo + cara en kiosco | Empleado (sin login) | CU-KIO-002 |
| UI-SUP-TABLERO | Tablero del día | Supervisor | CU-SUP-001, CU-SUP-004 |
| UI-SUP-HORAS | Fichadas → solapa **Horas** (N/50%/100%, detalle, Editar in/out) + solapa **Pre-liq** | Supervisor, Dueño | CU-SUP-005 (+ extend SUP-006 al editar) |
| UI-SUP-INCONSISTENCIAS | Fichadas → solapa **Anomalías** (filtros, Doc, semáforo %, Analizar con IA + Solo doc, overlay, corregir) | Supervisor, Dueño | CU-SUP-006 |
| UI-NOV-LISTA | Novedades (lista + estado) | Empleado, Supervisor | CU-NOV-001, CU-NOV-002 |
| UI-SUP-FORCE-OUT | Cerrar jornada (motivo) | Supervisor, Dueño | CU-SUP-004 |
| UI-SUP-REPORTES | Exportar PDF/CSV | Supervisor | CU-SUP-002 |
| UI-SUP-DEVICES | Dispositivos del equipo | Supervisor | CU-SUP-003 |
| UI-CFG-SEDES | Configuración sedes | Dueño | CU-CFG-002 |
| UI-CFG-KIOSCO | Configuración → Kiosco (código / revocar) | Dueño | CU-KIO-001 |
| UI-CFG-EMPLEADOS | Gestión empleados | Dueño | CU-CFG-004 |
| UI-CFG-SUPERVISION | Asignación supervisores | Dueño | CU-CFG-006 |
| UI-MSG | Mensajes / comunicados | Dueño, Supervisor | CU-MSG-001, CU-MSG-002 |

---

## Flujo storyboard — Fichada móvil (camino feliz)

```
UI-LOGIN
  → UI-FIC-FACE (enrol obligatorio si primer login)
  → UI-FIC-FICHADA (elige Sede)
  → UI-FIC-CHECKIN (GPS validado)
  → UI-FIC-FACE (verify — obligatorio)
  → UI-FIC-CHECKOUT (cronómetro, trabajo…)
  → UI-FIC-CHECKOUT (check-out; sin facial)
```

## Flujo storyboard — Kiosco

```
UI-CFG-KIOSCO (Dueño genera código)
  → UI-KIO-PAIR (tablet ingresa código)
  → UI-KIO-FICHADA (legajo)
  → UI-FIC-FACE (verify)
  → confirmación entrada/salida (origen=kiosk)
```

**Nota sync:** si el empleado tiene la app abierta y ficha en kiosco, **UI-FIC-FICHADA** no se actualiza sola; al intentar check-in el servidor rechaza (entrada abierta). Banner “fichada activa” ~30 s.

---

## Cómo usar en la presentación / informe

1. Abrir el HTML en navegador (pantalla completa).
2. Rol **Empleado** → Login → (enrol si aplica) → Fichada → Verify → Jornada.
3. Rol **Supervisor** → Tablero → Fichadas (solapas Horas / Anomalías / Pre-liq) → Novedades → Reportes.
4. Rol **Empleado** → Novedades (carga pending).
5. Rol **Dueño** → Config → Empleados / Kiosco.
6. Demo kiosco producción: ruta `/kiosk` en la app React.

El HTML es storyboard M1 (wireframe básico). La app en producción usa las mismas fronteras (`UI-FIC-FACE`, `UI-SUP-HORAS`, `UI-NOV-LISTA`, `UI-KIO-*`).
---

## Nota ICONIX

El apunte recomienda bocetos en papel o prototipo simple para explorar requerimientos. Este HTML cumple ese rol para SiCheck. Los boundaries nombrados aquí deben aparecer **explícitamente** en el texto de cada CU (PDR).
