# Guía de estudio — Patrones de diseño en SiCheck

> Para estudiar con el Atlas **sin** entrar en código.  
> Idea central: cada patrón responde una pregunta distinta. Si te preguntan “¿por qué este y no otro?”, contestá con esa pregunta.  
> **Documentación formal (Cristiá 2015):** [00_patrones_cristia.md](./05_cdr/00_patrones_cristia.md) — `Pattern … based on … because … where … comments`.

Orden sugerido de estudio (mismo orden del Tour Atlas):  
Check-in → Anomalías → Horas/Pre-liq → Tablero → (par) Check-out.

---

## Mapa rápido (pantalla → patrón)

| Dónde lo ves (Atlas / producto) | Caso de uso | Patrón | En una frase |
|---------------------------------|-------------|--------|--------------|
| Check-in móvil · verificar cara | FIC-001 / FACE | **Adapter** (+ **Chain**) | Adapter = módulo `face_rekognition` (lo llama `face.py`); Chain = validaciones en fila antes de persistir (misma idea que check-out). |
| Check-out (showcase Chain; también en check-in) | FIC-002 (+ FIC-001) | **Chain of Responsibility** | Varias validaciones en fila; cualquiera puede frenar antes de guardar. |
| Tablero del día | SUP-001 | **Strategy** | El tablero pide “estado del empleado”; la regla (diurno/nocturno) se elige aparte. |
| Horas / Pre-liq | SUP-005 | **Adapter** (export) | Exportar a CSV/sueldos = Adapter. Las horas N/50/100 son una política parametrizable (OvertimePolicy), no un patrón. |
| Anomalías · corregir fichada | SUP-006 | **Command** | “Corregir” es un pedido encapsulado: validar + cambiar + dejar auditoría. |

La **IA** de Anomalías **no** es un patrón GoF del CORE: es una capa opcional que sugiere (score / lee Doc). El patrón del CU es el **Command** de la corrección.

---

## 1. Adapter — “enchufe a un servicio externo”

### Dónde
- Pantalla: check-in → modal de cara / enrolamiento.
- Atlas: flow **1 · Check-in**.

### Pregunta que responde
¿Cómo usamos Rekognition (o mañana otro proveedor) **sin** llenar el check-in de detalles de AWS?

### Analogía
Como un **adaptador de enchufe**: el celular quiere “220 V identidad OK”; AWS habla otro idioma; el Adapter traduce.

### Qué decir en la defensa
- El check-in dice: “verificá la cara”.
- El **Client** es `face.py` (control VerificarIdentidadFacial); el **Adapter** es el módulo `face_rekognition`, que habla con Rekognition (+ S3 de la foto). El Target es implícito (funciones públicas del módulo).
- `VerificarFaceHandler` (Chain) no llama a AWS: solo verifica el token que emitió `face.py`.
- Si cambiamos de proveedor, tocamos el Adapter, no todo el flujo de fichada.

### No confundir con
- La geocerca GPS (eso es regla de negocio / include GPS, no Adapter).
- El export CSV de horas (ese es **otro** Adapter, en SUP-005).

---

## 2. Chain of Responsibility — “filas de control”

### Dónde
- Pantalla: check-out (y el check-in usa la misma idea + cara).
- Atlas: flow **Check-out** (par del check-in).

### Pregunta que responde
¿Cómo hacemos varias comprobaciones en serie (asignado a la sede → hay entrada abierta → estás en el radio → recién ahí guardar) sin un solo bloque gigante?

### Analogía
Como un **control de aeropuerto**: documento → seguridad → puerta. Si fallás en uno, no llegás al avión (no se persiste la fichada).

### Qué decir en la defensa
- Cada eslabón puede **abortar**.
- El orden importa.
- Sesión/login suele ir **antes** (el framework); la cadena empieza en “¿está asignado?” etc.
- Check-in agrega el eslabón de **Face**.

### No confundir con
- **Strategy**: ahí no hay “cola que frena”, hay “elegir una regla de cálculo”.
- **Command**: ahí el foco es encapsular una **acción** (corregir), no una fila de validaciones del punch.

---

## 3. Strategy — “misma pregunta, distinta regla”

### Dónde

#### Tablero del día (SUP-001)
- Atlas: flow **4 · Tablero**.
- Pregunta: ¿el empleado está present / late / early_exit / absent…?
- Variantes: turno **diurno** vs **nocturno** (el nocturno no trata igual la “salida temprana”).

### Analogía
Como el **navegador GPS**: “llevame a casa” es la misma petición; cambia si elegís “evitar peajes” o “más rápido”.

### Qué decir en la defensa
- El **tablero** no tiene hardcodeada toda la regla mezclada con armar la tabla.
- Se **elige** la estrategia y se calcula.
- Facilita testear la regla sola y cambiarla sin rehacer la pantalla.

### No confundir con
- **Command**: no estamos “ejecutando un pedido de corrección”, estamos **calculando un resultado**.

### Las horas N/50/100 (SUP-005) NO son Strategy
- Se calculan en dos pasos seguidos (`split_worked_minutes` → `finalize_hour_buckets`), parametrizados por `OvertimePolicy` del Contrato.
- La variación entre contratos está en los **datos** (porcentajes, refrigerio, tope), no en el **algoritmo**: no hay familia de algoritmos intercambiables.
- Contraste: en el tablero (SUP-001) sí hay dos algoritmos con la misma interfaz (`EstadoVsTurnoEstandar` / `EstadoTurnoNocturno`).

---

## 4. Adapter (otra vez) — export de sueldos / CSV

### Dónde
- Pantalla: Pre-liquidación → exportar / plantilla CSV.
- Atlas: flow **3 · Horas / Pre-liq** (detalle Revisado / export).

### Pregunta que responde
¿Cómo sacamos un archivo para sueldos (CSV hoy; Libro de Sueldos Digital / ARCA mañana) sin atar la pre-liq a un formato eterno?

### Analogía
Otra vez el **enchufe**: adentro tenemos totales SiCheck; afuera quiere un CSV o un sistema externo.

### Qué decir en la defensa
- Es `PayrollExportTarget` (clase abstracta) con `CsvPayrollExporter` (producción) y `ArcaPayrollExporter` (stub → 501), más el selector `get_payroll_exporter`.
- Honestidad: estructuralmente se parece a un Strategy de formatos; se eligió Adapter porque el motivo es integrar un formato externo (ARCA) que no controlamos. Hoy el Adaptee real es solo `csv.DictWriter`.
- El export “con plantilla” (`custom_export`) queda fuera del patrón.
- El Libro de Sueldos Digital (ARCA) puede quedar como **stub** (pensado, no integrado) — está bien decirlo: el punto del patrón es el **borde**.

---

## 5. Command — “pedido encapsulado + historial”

### Dónde
- Pantalla: Anomalías → “Cerrar / corregir” (también “Editar” desde el detalle de Horas).
- Atlas: flow **2 · Anomalías** (login → lista → modal corregir → IA).

### Pregunta que responde
¿Cómo hacemos una corrección (cargar salida / ajustar horario) de forma que **siempre** valide, mute la fichada y deje **auditoría** (motivo, tipo de anomalía, etc.)?

### Analogía
Como un **formulario de pedido** sellado: no es “tocar la base a mano”; es “ejecutá este comando: set_checkout / adjust_punch”.

### Qué decir en la defensa
- Invoker = el botón / endpoint de corregir.
- Command = el pedido (`SetCheckout` o `AdjustPunch`).
- Receiver = fichada + registro de corrección.
- Sirve para auditoría y para el **semáforo de historial** (lo que pasó en 90 días).

### Capas que NO son el patrón (pero van en la misma pantalla)
| Capa | Qué es |
|------|--------|
| Reglas de anomalía | Detectar sin salida / tarde / etc. (cálculo) |
| Documento (Novedad) | Evidencia del día; no cambia la fichada sola |
| IA opcional | Sugiere score / lee PDF; **no corrige** |
| Semáforo % | Resume historial de correcciones ya hechas |

### No confundir con
- **Strategy** del tablero: ahí no hay “pedido de corrección”.
- **Chain** del check-out: ahí el empleado ficha; acá el **supervisor** corrige con motivo.

---

## Cómo estudiar (30–40 min)

1. Abrí Atlas → Tour en el orden 1→2→3→4→par check-out.  
2. En cada flow, mirá pantallas y preguntate: *¿qué patrón dije en la tabla?*  
3. Sin mirar apuntes, respondé: *pregunta del patrón + analogía + dónde se ve*.  
4. Solo después abrí el diagrama PAT de ese CU (Atlas → cadena ICONIX → PAT).

### Preguntas típicas del profesor

| Te preguntan | Respondé |
|--------------|----------|
| ¿Por qué Strategy y no Command en el tablero? | Porque calculamos un estado, no ejecutamos un pedido auditado. |
| ¿Por qué Command en anomalías? | Porque corregir debe validar + mutar + auditar como una unidad. |
| ¿Por qué Chain en check-out? | Porque varias validaciones pueden abortar antes de persistir. |
| ¿Por qué Adapter en la cara? | Para no acoplar el check-in a Rekognition. |
| ¿Qué patrón es el cálculo de horas extras? | Ninguno: es una política parametrizable (OvertimePolicy); la variación está en los datos, no en el algoritmo. |
| ¿Por qué el export es Adapter y no Strategy? | Porque el cambio previsto es traducir a un formato externo (ARCA) que no controlamos, no elegir entre algoritmos propios. |
| ¿La IA es el patrón de SUP-006? | No; es opcional. El patrón es Command. |

---

## Cheat sheet de una línea

- **Adapter** = enchufe a un afuera (cara / export).  
- **Chain** = controles en fila que pueden frenar (fichar).  
- **Strategy** = misma pregunta, distinta regla (estado del tablero).  
- **Command** = pedido encapsulado con efecto + auditoría (corregir).

Cuando estudies, siempre atá: **pantalla → pregunta → patrón → analogía**.
