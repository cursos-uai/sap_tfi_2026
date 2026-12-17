# Actores — SiCheck

> Según ICONIX: identificar actores humanos y sistemas externos **antes** del diagrama de casos de uso.

---

## Actores primarios (humanos)

| Actor | Descripción | Objetivos principales |
|-------|-------------|------------------------|
| **Dueño** | Administrador de una o más `Empresa`. Configura la operación y gestiona personal. | Configurar sedes/turnos/kioscos, dar de alta empleados, asignar supervisores, ver reportes globales, **autorizar Claude (MCP)**. |
| **Supervisor** | Responsable de un equipo en una o más `Sede`. No fichada. | Monitorear asistencia del día, exportar reportes, revisar dispositivos, mensajería con equipo, **consultar vía Claude (MCP)**. |
| **Empleado** | Trabajador de campo asignado a una o más `Sede`. | Fichar entrada/salida (app o **kiosco**), enrolar rostro en primer login, ver perfil e historial, mensajería. |

---

## Actores secundarios / sistemas externos

| Actor | Tipo | Descripción |
|-------|------|-------------|
| **Sistema SiCheck** | Sistema | Ejecuta validaciones, persiste datos, calcula estados de asistencia. Aparece como actor en flujos automáticos (cálculo de tardanza, export). |
| **Servicio GPS del dispositivo** | Sistema externo | Provee latitud/longitud al navegador (Geolocation API). |
| **Servicio de reconocimiento facial** | Sistema externo | Compara el rostro capturado 1:1 con la foto enrolada del Usuario (ej. AWS Rekognition + almacenamiento de la foto de referencia). |
| **Asistente Claude** | Sistema externo (cliente MCP) | Invoca tools del **Conector MCP** tras OAuth; presenta tablero/horas en el chat. No es actor de fichada. |
| **Conector MCP** | Sistema (borde SiCheck) | Servidor Streamable HTTP + OAuth; puente de solo lectura hacia la API SiCheck. |

---

## Matriz actor ↔ rol técnico

| Actor ICONIX | Rol en sistema (`User.role`) |
|--------------|------------------------------|
| Dueño | `owner` |
| Supervisor | `supervisor` |
| Empleado | `employee` |

---

## Notas para el diagrama de casos de uso

- El **Empleado** interactúa con **Fichada**, **Kiosco** (sin login en tablet) y **Perfil**.
- El **Supervisor** interactúa con **Supervisión**, **Reportes**, **Dispositivos** y **Mensajes**.
- El **Dueño** administra **Kiosco** (emparejar/revocar tablets por sede).
- El **Dueño** interactúa con **Configuración**, **Empleados**, **Supervisión** y comparte reportes con Supervisor.
- El **Dueño** / **Supervisor** autorizan el **Asistente Claude** (`CU-MCP-001`) y consultan asistencia vía tools (`CU-MCP-002`). El Empleado **no** usa MCP.
- **CU-AUTH-001** (Validar sesión) es candidato a `<<include>>` en la mayoría de los CU autenticados.
- **CU-GPS-001** (Validar ubicación) es candidato a `<<include>>` en check-in y check-out.

---

## Diagrama de actores (referencia)

Ver [`d_cu_gen_001_casos_uso.puml`](../../diagrams/plantuml/d_cu_gen_001_casos_uso.puml) — actores en el margen izquierdo del diagrama general de CU.
