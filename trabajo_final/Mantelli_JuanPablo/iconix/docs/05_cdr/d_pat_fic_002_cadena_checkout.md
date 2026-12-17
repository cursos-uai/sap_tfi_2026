# D-PAT-FIC-002 — CadenaValidacionCheckOut

> **CU:** [CU-FIC-002](../03_casos_uso/cu_fic_002_registrar_check_out.md) (showcase; misma CoR en FIC-001)  
> **Diagrama:** [`d_pat_fic_002_cadena_checkout.puml`](../../diagrams/plantuml/d_pat_fic_002_cadena_checkout.puml)  
> **Estándar:** Cristiá (2015) · [índice patrones](./00_patrones_cristia.md)

---

## Documentación del patrón (formato cátedra)

```
Pattern CadenaValidacionCheckOut based on Chain of Responsibility because

Cambios previstos: i) pueden agregarse o reordenarse validaciones antes
de persistir (asignación, jornada abierta, GPS, facial en check-in,
futuras reglas); ii) cada eslabón debe poder abortar sin que el cliente
conozca la cola completa; iii) tests unitarios por Handler independientes.

Funcionalidad: registrar check-out (y, en el par, check-in) solo si
todas las precondiciones de negocio se cumplen en secuencia.

Restricciones de diseño: no un único bloque opaco en el router; cada
regla es un Handler con process() + successor; la sesión JWT queda
fuera (FastAPI Depends = eslabón AUTH previo al módulo CoR).

where
    Handler                 is Handler (ABC · punch_validation_chain.py)
    Handler                 is interfaz process(ctx) / handle(ctx)
    ConcreteHandler         is ValidarAsignacionHandler
    ConcreteHandler         is ExigirCheckInAbiertoHandler
    ConcreteHandler         is ValidarGPSHandler
    ConcreteHandler         is PersistirPunchHandler
    ConcreteHandler         is VerificarFaceHandler (solo build_checkin_chain)
    ConcreteHandler         is ExigirSinEntradaAbiertaHandler (solo check-in)
    Client                  is RegistrarCheckOut (attendance.check_out_v2)
    Client                  is RegistrarCheckIn (attendance.check_in_v2)
    successor               is _next (Handler.set_next / handle encadenado)
    HandleRequest()         is Handler.handle(ctx) → process(ctx) → _next

comments
El Client arma la cadena (build_checkout_chain / build_checkin_chain) y
dispara handle() en el primer eslabón. Cualquier ConcreteHandler puede
lanzar PunchChainAbort y cortar antes de PersistirPunchHandler.

Handler y HandleRequest() se mapean a la clase abstracta; cada
ConcreteHandler se repite en cláusulas is (regla Cristiá: un elemento
del patrón puede aparecer varias veces). successor es el enlace _next.

Par check-in (FIC-001): misma CoR con VerificarFaceHandler y ExigirSinEntradaAbiertaHandler.
El check-out no tiene paso facial: en su lugar usa ExigirCheckInAbiertoHandler.
La sesión (ValidarSesion) no forma parte del módulo CoR documentado acá.

Verificación de completitud (Gamma et al., Chain of Responsibility):
Handler, ConcreteHandler(s), Client, successor y HandleRequest() mapeados.
```

---

## Diagrama y código

| | |
|--|--|
| **Diagrama de roles** | [`d_pat_fic_002_cadena_checkout.svg`](../../diagrams/plantuml/d_pat_fic_002_cadena_checkout.svg) |
| **Secuencia del patrón** | [`d_pseq_fic_002_chain_checkout.svg`](../../diagrams/plantuml/d_pseq_fic_002_chain_checkout.svg) |
| **Código** | `backend/app/services/punch_validation_chain.py` |
| **Tests** | `backend/tests/test_punch_validation_chain.py` · geocerca en `test_punch_rules.py` |

## Secuencia del patrón

![Secuencia de la Chain de check-out](../../diagrams/plantuml/d_pseq_fic_002_chain_checkout.svg)

`build_checkout_chain` arma los eslabones y `run_chain` los recorre; cualquier eslabón puede abortar con `PunchChainAbort` antes de persistir.

## Alternativas, beneficios y costos

### Alternativas consideradas

| Alternativa | Por qué no |
|-------------|------------|
| if/else secuenciales dentro del router o de `RegistrarCheckOut` | Bloque opaco: cada regla nueva toca el router y no se puede probar por separado. |
| Lista de funciones validadoras (pipeline simple) | Resuelve parte del problema, pero sin interfaz común (`handle`) ni sucesor; el orden y el aborto quedan implícitos y check-in / check-out no pueden armar cadenas distintas con los mismos eslabones. |
| Poner las reglas dentro de las entidades | Mezcla la decisión con los datos; las entidades dejarían de ser solo consultas (ver nota Parnas). |

### Beneficios

- Agregar o reordenar validaciones sin tocar al cliente (`build_checkin_chain` / `build_checkout_chain`).
- Check-in y check-out comparten handlers y arman cadenas distintas.
- Cada handler se prueba solo (`test_punch_validation_chain.py`) y cualquiera puede abortar con `PunchChainAbort` antes de persistir.

### Costos

- Más clases y archivos que un if/else corto.
- El flujo es menos evidente de leer: hay que seguir `set_next` para ver el orden.
- El orden importa y no lo verifica el compilador (queda cubierto por la prueba de orden CO-04); el aborto usa excepciones.
