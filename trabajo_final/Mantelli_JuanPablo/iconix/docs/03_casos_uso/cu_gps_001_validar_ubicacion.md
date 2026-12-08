# CU-GPS-001 — Validar ubicación GPS

## Nombre

**Validar ubicación GPS en geocerca de sede**

## Objetivo

El **Sistema SiCheck** **calcula** la distancia entre la ubicación del **Empleado** y una **Sede**, y **determina** si está dentro del `radioMetros` permitido.

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado** | Otorga coordenadas vía Geolocation API del dispositivo. |
| **Sistema SiCheck** | Calcula distancia y valida geocerca. |
| **Servicio GPS del dispositivo** | Provee latitud y longitud. |

## Disparador

El caso de uso comienza cuando un flujo de fichada (check-in o check-out) invoca la validación de ubicación con las coordenadas del dispositivo (`<<include>>`).

## Pre-condición

- La **Sede** tiene `latitud`, `longitud` y `radioMetros` configurados.
- El dispositivo entrega coordenadas `lat`, `lng` del **Empleado**.

## Post-condición

- El Sistema retorna `(esValido: boolean, distanciaMetros: float)`.
- Si `esValido = false`, el CU invocador (check-in/out) **no persiste** la **Fichada**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-FIC-FICHADA** | Solicita permiso GPS al presionar Check-in/Check-out. |
| **UI-FIC-ERROR-RADIO** | Muestra distancia vs radio cuando la validación falla. |

## Entidades de dominio

`Sede`, `Fichada` *(contexto)*

---

## Pasos trascendentes (camino feliz)

1. El CU invocador **solicita** coordenadas al **Servicio GPS del dispositivo**.
2. El **Servicio GPS** **devuelve** `lat` y `lng` del **Empleado**.
3. El Sistema **obtiene** `latitud`, `longitud` y `radioMetros` de la **Sede**.
4. El Sistema **calcula** distancia con fórmula **Haversine** entre ambos puntos.
5. El Sistema **compara** distancia con `radioMetros`.
6. El Sistema **retorna** `esValido = true` y `distanciaMetros`.

---

## Caminos alternativos y excepciones

### EX-01 — Fuera del radio

1. El Sistema **calcula** `distanciaMetros > radioMetros`.
2. El Sistema **retorna** `esValido = false`.
3. El CU invocador **muestra** **UI-FIC-ERROR-RADIO** con ambos valores.

### EX-02 — GPS no disponible

1. El **Servicio GPS** **rechaza** o **timeout**.
2. El CU invocador **muestra** error en **UI-FIC-FICHADA**.
3. El Sistema **no calcula** distancia.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-002 | Fichada requiere `distanciaMetros <= radioMetros`. |
| RN-016 | Distancia calculada con Haversine (metros). |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-FIC-001, CU-FIC-002 |

## Trazabilidad

REQ-FUN-021, REQ-FUN-022 · UI-FIC-ERROR-RADIO · D-ROB-GPS-001 ⏳
