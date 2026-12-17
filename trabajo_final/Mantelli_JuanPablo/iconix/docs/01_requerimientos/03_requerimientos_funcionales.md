# Requerimientos funcionales — SiCheck

> **Pregunta ICONIX:** ¿De qué puede ser capaz el sistema?  
> Formato: identificador trazable `REQ-FUN-xxx`. Cada ítem debe vincularse a uno o más casos de uso en la [matriz de trazabilidad](./05_matriz_trazabilidad_req_cu.md) y tiene **un criterio de aceptación** verificable (última columna).

---

## RF-AUT — Autenticación y sesión

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-001 | El sistema debe permitir al usuario **iniciar sesión** con email y contraseña y obtener un token de acceso. | Must | Con email y contraseña válidos la API responde 200 con `access_token`; con credenciales inválidas responde 401 y no emite token. |
| REQ-FUN-002 | El sistema debe **validar la sesión** en cada operación protegida y rechazar solicitudes no autenticadas. | Must | Una solicitud a un endpoint protegido sin token, vencido o inválido recibe 401; con token válido se ejecuta. |
| REQ-FUN-003 | El sistema debe **registrar el dispositivo** (fingerprint, user-agent, IP) al iniciar sesión para auditoría. | Should | Tras un login exitoso queda registrado el dispositivo (fingerprint, user-agent, IP) y es consultable por el supervisor. |
| REQ-FUN-004 | El sistema debe permitir al usuario **cerrar sesión** invalidando el contexto local de la aplicación. | Must | Tras cerrar sesión se elimina el token local y la app vuelve a la pantalla de login. |

---

## RF-ORG — Configuración organizacional (Dueño)

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-010 | El dueño debe poder **crear y administrar Empresas** bajo su cuenta. | Must | El dueño crea una empresa y la ve en su listado; no ve las empresas de otros dueños. |
| REQ-FUN-011 | El dueño debe poder **crear, editar y desactivar Sedes** con dirección, coordenadas GPS y radio en metros. | Must | Se crea, edita y desactiva una sede con dirección, latitud/longitud y radio; una sede desactivada no se ofrece para fichar. |
| REQ-FUN-012 | El dueño debe poder **crear y administrar Contratos** por empresa (agrupan turnos). | Must | Se crea un contrato por empresa y queda disponible para asignarlo a turnos y empleados. |
| REQ-FUN-013 | El dueño debe poder **definir Turnos** por contrato: día de semana, hora inicio/fin y minutos de tolerancia. | Must | Un turno guardado conserva día, hora de inicio/fin y minutos de tolerancia, y se usa al evaluar la jornada. |
| REQ-FUN-014 | El dueño debe poder **dar de alta Empleados y Supervisores** con código, email y contrato. El **código de empleado**, si se informa, debe ser **único por empresa** (mensaje claro al duplicar). | Must | Se da de alta un empleado o supervisor con código, email y contrato; un código repetido en la misma empresa se rechaza con mensaje claro. |
| REQ-FUN-015 | El dueño debe poder **asignar empleados a sedes** (relación EmpleadoSede). | Must | Tras asignar un empleado a una sede, esa sede aparece en su lista para fichar; sin asignación no aparece. |
| REQ-FUN-016 | El dueño debe poder **asignar turnos a empleados** por sede con vigencia desde/hasta. | Must | Un turno asignado con vigencia desde/hasta se aplica solo dentro de ese rango de fechas. |
| REQ-FUN-017 | El dueño debe poder **vincular supervisores con empleados** por sede (SupervisorAsignacion). | Must | Tras vincular un supervisor con empleados de una sede, el supervisor ve en el tablero solo a esos empleados. |

---

## RF-FIC — Fichada (Empleado)

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-020 | El empleado debe poder **seleccionar una Sede** asignada para fichar. | Must | El empleado ve únicamente sus sedes asignadas y puede elegir una para fichar. |
| REQ-FUN-021 | El sistema debe **obtener la ubicación GPS** del dispositivo al intentar fichar. | Must | Al presionar Check-in la app solicita el GPS; si el permiso se deniega no se registra fichada y se informa que la ubicación es obligatoria (FA-01). |
| REQ-FUN-022 | El sistema debe **validar** que el empleado esté dentro del radio de la sede antes de registrar la fichada. | Must | Dentro del radio (incluido el límite exacto) la fichada se acepta; fuera del radio se rechaza e informa distancia y radio (FA-02; pruebas GPS-01 a GPS-04). |
| REQ-FUN-023 | El empleado debe poder **registrar entrada (check-in)** si no tiene jornada abierta. | Must | Sin jornada abierta, el check-in crea una fichada `check_in` y la pantalla muestra la jornada en curso. |
| REQ-FUN-024 | El empleado debe poder **registrar salida (check-out)** si tiene jornada abierta en la sede. | Must | Con jornada abierta en la sede, el check-out crea una fichada `check_out` y cierra la jornada. |
| REQ-FUN-025 | El sistema debe **rechazar check-in** si ya existe una entrada sin salida correspondiente **en esa sede**, sin importar el canal (`mobile` / `kiosk`), con mensaje en español. | Must | Con un check-in abierto en esa sede (móvil o kiosco), un nuevo check-in se rechaza con mensaje en español (FA-03). |
| REQ-FUN-026 | El sistema debe **rechazar check-out** si no existe entrada abierta. | Must | Sin entrada abierta, el check-out se rechaza y no se crea ninguna fichada. |
| REQ-FUN-027 | El sistema debe **persistir** en cada fichada: tipo, timestamp, coordenadas, distancia a la sede y **origen** (`mobile`, `kiosk`, etc.). | Must | Cada fichada guardada contiene tipo, timestamp, latitud/longitud, distancia a la sede y origen. |
| REQ-FUN-028 | El empleado debe poder **consultar el estado** de su jornada actual y fichadas recientes. | Must | El empleado ve si tiene jornada abierta, el tiempo transcurrido y sus fichadas recientes. |
| REQ-FUN-070 | En cada check-in (móvil o kiosco), tras validar geocerca, el empleado debe **verificar identidad** 1:1 con su foto enrolada. | Must | Un check-in no se persiste hasta que la verificación facial 1:1 resulta OK; con rostro rechazado se permite reintentar y no queda fichada (FA-06). El check-out móvil exige solo GPS. |
| REQ-FUN-071 | Si el reconocimiento facial está configurado, el empleado debe **enrolar** su foto frontal en el **primer login**; el kiosco no enrola. | Must | Con facial configurado, el primer login exige enrolar la foto con aceptación del aviso; el kiosco no enrola. |
| REQ-FUN-072 | El dueño debe poder **generar, listar y revocar** dispositivos kiosco por sede (código de emparejamiento con TTL). | Must | El dueño genera un código de emparejamiento con vencimiento, lista los kioscos de la sede y revoca uno; un kiosco revocado no puede fichar. |
| REQ-FUN-073 | Una tablet emparejada debe permitir **fichar** con código de empleado + facial + geocerca, sin login personal en la tablet. | Must | Una tablet emparejada ficha con código de empleado + facial + geocerca y la fichada queda con origen `kiosk`, sin login personal. |
| REQ-FUN-075 | La UI móvil de fichada **no garantiza** sincronización inmediata si el check-in fue en kiosco; al intentar check-in con jornada abierta el servidor **debe rechazar** (REQ-FUN-025). El aviso de fichada activa puede refrescarse periódicamente (~30 s). | Should | Con un check-in hecho en kiosco, un check-in desde el celular es rechazado por el servidor (REQ-FUN-025); el aviso de fichada activa se refresca cada ~30 s. |

**Escenario de aceptación (REQ-FUN-070/071):** el enrolamiento ocurre en el primer login (gate). Un check-in no persiste hasta verificación facial OK. Check-out móvil: solo GPS. Check-out kiosco: facial + GPS.

---

## RF-ASI — Asistencia y turnos

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-030 | El sistema debe **resolver el turno aplicable** al empleado según sede, contrato, día y vigencia de asignación. | Must | Dados sede, contrato, día y vigencias, el sistema selecciona el turno aplicable; si no hay turno el estado es "sin turno". |
| REQ-FUN-031 | El sistema debe **calcular el estado** de asistencia: presente, tarde, ausente, salida anticipada, en curso, incompleto. | Must | El tablero muestra por empleado exactamente uno de los estados: presente, tarde, ausente, salida anticipada, en curso, incompleto (pruebas ST-01 a ST-08). |
| REQ-FUN-032 | El sistema debe considerar **turnos nocturnos** (salida al día siguiente) al evaluar jornadas. | Must | Un turno nocturno con salida al día siguiente se evalúa como una sola jornada, no como ausencia más una salida suelta. |
| REQ-FUN-033 | El sistema debe aplicar **minutos de gracia** configurados en el turno para determinar tardanza. | Must | Una entrada dentro de los minutos de gracia del turno se marca presente; pasada la gracia, tarde. |

---

## RF-SUP — Supervisión y reportes

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-040 | El supervisor debe poder **ver el tablero del día** de sus empleados asignados filtrado por sede y fecha. | Must | El supervisor elige sede y fecha y ve solo a sus empleados asignados; una sede fuera de su alcance se rechaza. |
| REQ-FUN-041 | El tablero debe mostrar por empleado: **estado de jornada** y **estado vs turno**. | Must | Cada fila del tablero muestra el estado de jornada (completa, en curso, incompleta…) y el estado frente al turno. |
| REQ-FUN-042 | El supervisor debe poder **exportar reportes** de fichadas en PDF y CSV por rango de fechas, sede y empleado. | Must | Con un rango de hasta 62 días, sede y empleado opcional, se descarga un PDF o CSV con las fichadas del filtro. |
| REQ-FUN-043 | El supervisor debe poder **consultar dispositivos** registrados por los empleados de su equipo. | Should | El supervisor ve los dispositivos registrados solo por los empleados de su equipo. |
| REQ-FUN-044 | El dueño debe poder acceder a las **vistas de supervisión y reportes** de sus empresas. | Must | El dueño accede al tablero, las horas y los reportes de todas sus empresas. |
| REQ-FUN-045 | El supervisor (o dueño) debe poder **forzar el check-out** de un empleado con jornada abierta, con **motivo obligatorio** y **auditoría**, sin GPS ni facial. | Must | El supervisor o dueño cierra una jornada abierta solo si carga un motivo; queda auditoría (quién, cuándo, motivo) y no se exige GPS ni facial. |
| REQ-FUN-046 | El supervisor (o dueño) debe poder **consultar las horas del equipo** en un período, con desglose de horas **normales**, **extra 50%** y **extra 100%**, según la política del **contrato** del empleado/turno (refrigerio y tope de extras incluidos). | Must | Para un período, el sistema muestra por empleado horas normales, extra 50% y extra 100% según el contrato; el mismo input da siempre el mismo resultado (pruebas HR-01 a HR-10). |
| REQ-FUN-047 | El cálculo de horas extras debe considerar al menos: tiempo **después del fin de turno** (50%), **sábado** (50% o 100%, si el contrato le asigna recargo), **domingo** y **feriado** (100%), y el **redondeo** configurado en la empresa. | Must | El tiempo posterior al fin de turno cuenta 50%; si el contrato asigna recargo al sábado, todo el sábado trabajado cuenta con ese recargo (por defecto, el sábado no tiene recargo propio); domingo y feriado cuentan 100%; los totales respetan el redondeo configurado (HR-02, HR-03, HR-04, HR-07, HR-13). |
| REQ-FUN-048 | La vista de horas debe permitir **filtrar** por sede y empleado, mostrar **totales por empleado** con **detalle diario**, y agrupar en solapas **Horas / Anomalías / Pre-liq** (pre-liq: snapshot + export CSV o plantilla). | Should | Se filtra por sede y empleado, se ven totales con detalle diario y las solapas Horas / Anomalías / Pre-liq; una pre-liquidación se exporta (CSV o plantilla) solo si fue revisada. |

---

## RF-MSG — Mensajería

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-050 | Los usuarios autorizados deben poder **enviar mensajes directos** dentro del contexto de una sede. | Should | Un mensaje a un destinatario autorizado en la sede le llega; a uno no autorizado se rechaza. |
| REQ-FUN-051 | El dueño/supervisor debe poder **enviar comunicados masivos** a empleados de una sede (límite de destinatarios). | Should | Un comunicado llega a todos los empleados de la sede hasta el límite de destinatarios; superado el límite se rechaza. |
| REQ-FUN-052 | El destinatario debe poder **marcar mensajes como leídos**. | Should | Al abrir un mensaje queda marcado como leído para el destinatario. |

---

## RF-NOV — Novedades / documentos por día

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-060 | El empleado (o supervisor/dueño por él) debe poder **cargar una novedad** para una fecha (pasada, hoy o futura) con **motivo** y **archivo**, asociada a una sede. | Must | Se carga una novedad con motivo (mínimo 5 caracteres) y archivo (PDF, JPG, PNG o WEBP de hasta 10 MB) para una fecha; un archivo inválido se rechaza. |
| REQ-FUN-061 | El supervisor/dueño debe poder **aprobar o rechazar** una novedad pendiente (nota opcional), **sin** modificar fichadas ni horas. | Must | Aprobar o rechazar una novedad pendiente cambia su estado y no modifica fichadas ni horas. |
| REQ-FUN-062 | El sistema debe **mostrar un indicador** en el tablero / detalle de Horas / solapa **Anomalías** cuando exista novedad/documento para ese empleado y fecha. | Must | Si existe una novedad para el empleado y la fecha, se muestra un indicador en el tablero, en el detalle de Horas y en Anomalías. |
| REQ-FUN-063 | El sistema debe permitir **descargar** el archivo de una novedad a usuarios autorizados. | Must | Un usuario autorizado descarga el archivo de la novedad; uno no autorizado recibe error. |

---

## RF-KIO — Kiosco de fichaje

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| *(ver REQ-FUN-071…075 en RF-FIC / arriba)* | Emparejamiento, fichada por legajo+cara, sync celu↔kiosco. | — | — |

---

## RF-MCP — Conector Claude (asistente)

| ID | Requerimiento | Prioridad | Criterio de aceptación |
|----|---------------|-----------|------------------------|
| REQ-FUN-080 | El dueño/supervisor debe poder **autorizar** un conector MCP (Claude) con login SiCheck (OAuth); el empleado no puede autorizar. | Must | Dueño o supervisor completa OAuth con su login SiCheck y el conector queda autorizado; un empleado no puede autorizarlo. |
| REQ-FUN-081 | El conector debe exponer tools de **solo lectura**: sedes, activos ahora, tablero del día, resumen de horas y datos de reporte JSON (sin crear fichadas). | Must | Las tools del conector solo leen (sedes, activos, tablero, horas, reporte); ninguna crea ni modifica fichadas. |
| REQ-FUN-082 | El catálogo de tools debe **publicarse siempre** en `tools/list`; las sesiones OAuth deben **persistir** reinicios y el `refresh_token` debe funcionar tras expirar el access. | Must | `tools/list` devuelve siempre el catálogo; tras reiniciar el servicio la sesión sigue válida y el `refresh_token` funciona luego de expirar el access. |
| REQ-FUN-083 | Consultas de “hoy” / tablero / activos deben usar el día laboral **America/Argentina/Buenos_Aires** (no UTC del host). | Must | Una consulta de "hoy" hecha entre las 21:00 y las 24:00 de Argentina usa el día laboral de Buenos Aires y no el día UTC. |
| REQ-FUN-084 | El supervisor/dueño debe poder **listar inconsistencias** de fichada (tipos: sin salida, jornada larga abierta, concurrente, huérfana, tarde, salida temprana) filtrando por período, sede, empleado, contrato y tipo, y **corregir** la jornada (salida administrativa u ajuste de horario) con **motivo auditado**, sin GPS/FACE — desde la solapa **Anomalías** o editando entrada/salida en el **detalle diario de Horas**. En Anomalías debe verse si ese día tiene **novedad/documento**. | Must | El listado filtra por período, sede, empleado, contrato y tipo; la corrección (salida administrativa o ajuste) exige motivo y no pide GPS ni facial; la jornada corregida deja de figurar como anomalía y se ve si hay novedad. |
| REQ-FUN-085 | Al **corregir** una anomalía, el sistema debe **persistir** el tipo (`anomaly_kind`) en la auditoría y mostrar un **semáforo/historial** por empleado (score % últimos 90 días; 🟢🟡🔴), alimentado solo por correcciones (no por anomalías abiertas en vivo). | Should | Al corregir, la auditoría guarda `anomaly_kind`; el semáforo del empleado (últimos 90 días) cuenta solo correcciones, no anomalías abiertas. |
| REQ-FUN-086 | El supervisor/dueño debe poder **Analizar con IA** (OpenAI) las anomalías listadas: score/explicación sugeridos **sin** mutar fichadas; opción **Solo con documento**; si hay archivo de novedad, la IA debe **revisarlo** (texto PDF o imagen) y decir si justifica o si **no parece** un certificado válido. | Should | "Analizar con IA" devuelve score y explicación sin modificar fichadas; con "Solo con documento" omite las anomalías sin archivo; si hay PDF o imagen, indica si justifica o si no parece un certificado válido. |

**Escenario de aceptación (REQ-FUN-080…083):** con URL `{MCP_BASE_URL}/mcp` vigente, Claude completa OAuth, `ping` responde sin auth, y con sesión puede armar un resumen de horas de una sede (ej. REX). Un host ngrok viejo → 404 en todo (incl. ping).

---

## Resumen

| Paquete | Cantidad Must | Cantidad Should | Cantidad Could |
|---------|---------------|-----------------|----------------|
| AUT | 3 | 1 | 0 |
| ORG | 8 | 0 | 0 |
| FIC (+ facial/kiosco) | 12 | 2 | 0 |
| ASI | 4 | 0 | 0 |
| SUP | 7 | 2 | 0 |
| MSG | 0 | 3 | 0 |
| NOV | 4 | 0 | 0 |
| MCP | 4 | 0 | 0 |
| **Total** | **42** | **8** | **0** |
