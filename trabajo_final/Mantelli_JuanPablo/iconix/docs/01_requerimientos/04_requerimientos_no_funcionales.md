# Requerimientos no funcionales — SiCheck

> Requerimientos de calidad, restricciones técnicas y operativas.  
> Formato: `REQ-NFUN-xxx`.

---

## Seguridad

| ID | Requerimiento | Criterio de aceptación |
|----|---------------|------------------------|
| REQ-NFUN-001 | Las contraseñas deben almacenarse con hash seguro (bcrypt o equivalente). | En la base no hay contraseñas en texto plano: solo hashes bcrypt. |
| REQ-NFUN-002 | La API debe exigir token JWT válido en endpoints protegidos. | Un endpoint protegido sin JWT válido responde 401. |
| REQ-NFUN-003 | Cada rol solo debe acceder a operaciones autorizadas (dueño / supervisor / empleado). | Un empleado que invoca una operación de supervisor o dueño recibe 403 (cubierto por las pruebas de revisar/exportar pre-liquidación). |
| REQ-NFUN-004 | No deben exponerse credenciales ni datos sensibles en el repositorio de documentación. | Una búsqueda de credenciales en el repositorio de documentación no encuentra valores reales. |
| REQ-NFUN-005 | Toda comunicación entre cliente y servidor debe viajar por **HTTPS** (TLS terminado en el reverse proxy). | Las URLs públicas se sirven por HTTPS (TLS terminado en Nginx). |
| REQ-NFUN-006 | Los secretos (clave de firma del token, `DATABASE_URL`, credenciales AWS) deben inyectarse por variables de entorno y no versionarse. | `SECRET_KEY`, `DATABASE_URL` y las credenciales AWS se leen del entorno; `deploy/.env` no está versionado. |
| REQ-NFUN-007 | El enrolamiento facial debe informar al empleado la finalidad del tratamiento y registrar su aceptación (Ley 25.326). **Estado (nov 2026): implementado.** La pantalla de enrolamiento muestra el aviso y exige la casilla de aceptación; el servidor rechaza el enrolamiento sin aceptación y guarda fecha y versión del aviso (`users.face_consent_at`, `users.face_consent_version`, migración 022). Los empleados enrolados antes de esta versión no tienen aceptación registrada. | El servidor rechaza el enrolamiento sin aceptación del aviso; con aceptación guarda fecha y versión (`face_consent_at`, `face_consent_version`). |

---

## Usabilidad y accesibilidad móvil

| ID | Requerimiento | Criterio de aceptación |
|----|---------------|------------------------|
| REQ-NFUN-010 | La interfaz debe ser **mobile-first** y usable en navegadores de Android e iOS. | La app se usa completa desde un celular Android y uno iOS sin scroll horizontal ni controles inaccesibles. |
| REQ-NFUN-011 | La aplicación debe poder **instalarse como PWA** sin publicación en App Store. | El navegador ofrece instalar la app y esta abre en modo standalone. |
| REQ-NFUN-012 | Los mensajes de error de fichada (GPS, fuera de radio) deben ser **claros para el usuario final**. | Ante permiso GPS denegado y fuera de radio se muestra un mensaje en español que indica qué hacer (FA-01, FA-02). |

---

## Rendimiento y disponibilidad

| ID | Requerimiento | Criterio de aceptación |
|----|---------------|------------------------|
| REQ-NFUN-020 | La operación de fichada debe completarse en condiciones normales de red en **menos de 10 segundos**. | En red normal, el check-in o check-out completo tarda menos de 10 s (verificable cronometrando la operación). |
| REQ-NFUN-021 | El tablero del supervisor debe soportar equipos de **al menos 100 empleados** por sede sin degradación inaceptable. | Objetivo: con 100 empleados en una sede el tablero carga sin error y en pocos segundos; pendiente de medición formal con datos de prueba. |
| REQ-NFUN-022 | La API debe exponer un chequeo de salud (`/health`) y el contenedor debe reiniciarse automáticamente si falla. | `GET /health` responde 200 y, si el contenedor cae, Docker lo reinicia (`--restart unless-stopped`). |

---

## Persistencia y auditoría

| ID | Requerimiento | Criterio de aceptación |
|----|---------------|------------------------|
| REQ-NFUN-030 | Los datos de fichada deben persistirse en base de datos relacional (PostgreSQL). | Las fichadas se almacenan en la tabla `time_punches` de PostgreSQL. |
| REQ-NFUN-031 | Cada fichada debe conservar **trazabilidad de ubicación** (lat, lng, distancia) para auditoría. | Toda fichada de empleado guarda latitud, longitud y distancia (los cierres administrativos quedan marcados como tales). |
| REQ-NFUN-032 | Los timestamps deben almacenarse en UTC y presentarse en zona horaria operativa (`America/Argentina/Buenos_Aires`). | La base guarda UTC y la interfaz muestra la hora de Buenos Aires. |
| REQ-NFUN-033 | La base de datos debe tener **respaldo automático diario** con retención definida y un procedimiento de restauración probado. **Estado (nov 2026): pendiente.** La base corre hoy en el plan gratuito de Neon (etapa piloto); se resuelve con el plan pago. | Existe un respaldo automático diario con retención definida y se restauró uno con éxito. Estado actual: pendiente. |

---

## Integración y despliegue

| ID | Requerimiento | Criterio de aceptación |
|----|---------------|------------------------|
| REQ-NFUN-040 | El backend debe exponer API REST consumible por el frontend PWA. | El frontend consume la API REST en JSON; todos sus datos salen de endpoints HTTP. |
| REQ-NFUN-041 | El sistema debe desplegarse en infraestructura VPS con reverse proxy (Nginx) y contenedor API. | En el VPS Nginx sirve la estática y proxea a `sicheck-api` (puerto 5004); `deploy/update.sh` realiza el despliegue. |

---

## Mantenibilidad (TP / ICONIX)

| ID | Requerimiento | Criterio de aceptación |
|----|---------------|------------------------|
| REQ-NFUN-050 | La documentación del TP debe mantener **trazabilidad** REQ → CU → UI → ROB → SEC → CLA → TEST. | La matriz de trazabilidad de los 5 CU CORE no tiene celdas vacías en la cadena REQ → CU → UI → ROB → SEC → CLA → TEST. |
| REQ-NFUN-051 | Los diagramas UML deben generarse desde fuentes PlantUML versionadas en el repositorio. | Cada diagrama del TP tiene su fuente `.puml` versionada y se regenera con `plantuml`. |
