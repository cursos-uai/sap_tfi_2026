# Minuta — Revisión de RRR y prototipo con interesados (M1)

> **Milestone ICONIX 1:** revisión de los requerimientos, los casos de uso y el prototipo con quienes van a usar o financiar el sistema.  
> Material revisado: [Índice RRR](./00_indice_rrr.md) (actores, requerimientos funcionales, CU CORE) y el prototipo navegable (Atlas + demo publicada).

---

## Reuniones

| # | Fecha | Participantes | Modalidad |
|---|-------|---------------|-----------|
| R1 | Semana del 16 al 20 de noviembre de 2026 | Autor del TP · el otro socio | Videollamada |
| R2 | Semana del 23 al 27 de noviembre de 2026 | Autor del TP · SIJAM (supervisor, usuario del tablero y de las anomalías) | Videollamada |

En ambas reuniones se hizo un **recorrido guiado del prototipo por cada perfil** (dueño, supervisor, empleado).

---

## Observaciones y resolución

| # | Quién | Observación | Resolución | Trazabilidad | Estado |
|---|-------|-------------|------------|--------------|--------|
| 1 | Socio y SIJAM | Dudas sobre si el **radio de la geocerca** alcanza para fichar en la sede. | Se probó en una **fábrica real** y funcionó correctamente. El radio queda configurable por sede. | REQ-FUN-011 · REQ-FUN-022 · CU-GPS-001 | Cerrado |
| 2 | SIJAM (supervisor) | Pidió que, en **Anomalías**, la IA **lea los documentos** adjuntos a las novedades. | Se incorporó: la IA revisa el archivo (texto de PDF o imagen) e indica si justifica la anomalía o no parece un certificado válido. | REQ-FUN-086 · CU-SUP-006 | Implementado |
| 3 | Socio y SIJAM | No tenían claro **cómo empezar** a usar el sistema. | Se hizo el recorrido guiado por cada perfil. Queda como señal de que conviene una guía de inicio dentro de la aplicación. | Prototipo GUI · tour por perfil (Atlas) | Abierto (trabajo futuro) |

---

## Resultado

- Las observaciones quedaron registradas y las que afectan al alcance (1 y 2) fueron resueltas o incorporadas.
- Ninguna observación cambió el conjunto de CU CORE ni sus requerimientos.
