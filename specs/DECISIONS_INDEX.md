# Índice Rápido de Decisiones Arquitectónicas (`DECISIONS_INDEX.md`)

> **Propósito (`ADR-039` / Layer 1 Learn):** Mapa compacto de todos los ADRs registrados en [`specs/DECISIONS.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/DECISIONS.md) para localizar y leer **únicamente el rango de líneas** del ADR relevante sin cargar los `~125 KB` completos en contexto.

| ADR | Fecha | Estado | Línea | Título |
| :--- | :---: | :--- | :-: | :--- |
| **ADR-001** | `2026-10-24` | Aceptado | `L7` | Adopción de Spec-Driven Development (SDD) Agnóstico del Modelo |
| **ADR-002** | `2026-10-24` | En ejecución | `L16` | Expulsión del Código Fuente Backend fuera de `/static/` |
| **ADR-003** | `2026-10-24` | Aceptado | `L25` | Patrón de Monetización y Ejecución "Dual-Mode" (Executive Sandbox + Live Engine) |
| **ADR-004** | `2026-10-24` | Aceptado | `L36` | Consolidación de Persistencia en un Único Proyecto Supabase Multi-Esquema |
| **ADR-005** | `2026-10-24` | Aceptado | `L45` | Congelación ("Feature Freeze") de Micro-Apps Legacy |
| **ADR-006** | `2026-10-24` | Aceptado | `L54` | Sincronización Estricta entre Publicación Editorial y Catálogo de Apps (`Post ⇔ App`) |
| **ADR-007** | `2026-10-24` | Implementado | `L65` | Fichas de App Data-Driven con Historial Evolutivo (`apps-showcase`) |
| **ADR-008** | `2026-10-24` | Aceptado | `L83` | Despliegue Híbrido Serverless con Proxy Netlify para Apps de ETL Continuo (`weather`) |
| **ADR-009** | `2026-10-24` | Aceptado e Implementado | `L95` | Cuarentena de Código Inédito en `apps/_incubadora/` y Congelación de Apps Legacy (#4 a #7) |
| **ADR-010** | `2026-10-25` | Aceptado e Implementado | `L111` | Fichas Data-Driven, Portadas 16:10 y Estandarización de las 4 Apps Legacy (#4 a #7) |
| **ADR-011** | `2026-10-25` | Aceptado e Implementado | `L125` | Reorganización Visual del Escaparate de Apps, Botones Multi-Acción y Conexión B2B |
| **ADR-012** | `2026-10-25 (Consolidado el 2026-10-28)` | Aceptado — Especificación aprobada en [`specs/apps/pulse/spec.md`] | `L144` | Nueva App de nicho "Datalaria Pulse" (Content Ops as Code) para sustituir la gestión editorial en Notion |
| **ADR-013** | `2026-10-27` | Aceptado | `L166` | Motor Analítico 360° Nativo en React + Recharts con Agregación en Memoria vs. Herramienta BI Externa (Grafana / Metabase) |
| **ADR-014** | `2026-10-28` | Aceptado | `L185` | Guardia de Seguridad para Carga de Datos Sintéticos y Aislamiento Estricto de Cuentas de Producción (INV-11) |
| **ADR-015** | `2026-10-29` | Aceptado | `L211` | Evolución de Datalaria Pulse a Arquitectura Dual-Mode con Supabase (`pulse` schema) para Sincronización Web ↔ Localhost y Acceso Multi-Usuario Demo |
| **ADR-016** | `2026-10-31` | Aceptado | `L235` | Reestructuración de la Taxonomía Editorial en 5 Pilares con Blindaje SEO |
| **ADR-017** | `2026-11-01` | Aceptado | `L256` | Nuevo Producto "Datalaria Helix" (Kit SDD con Escuadrón de 12 Agentes) para Profesionales No Desarrolladores |
| **ADR-018** | `2026-11-03` | Aceptado | `L285` | Despliegue Interno (Dogfooding) del Escuadrón de 12 Agentes Datalaria Helix, Constitución v1.1.0 (Art. 9) y Compilador Multi-Herramienta (`ops/helix/build_adapters.py`) |
| **ADR-019** | `2026-11-04` | Aceptado | `L309` | Evolución Continua del Escuadrón Helix bajo Presupuesto Estricto de Contexto (INV-HELIX-8), Registro de Fricción Real ([USER-FIX]/[ENV-FIX]) y Debriefing Ejecutivo |
| **ADR-020** | `2026-11-07` | Aceptado | `L345` | Despliegue del Segundo Escuadrón "Datalaria Scriba" (8 Agentes Editoriales & Growth), Analista SEO/GA4 (`impact_analyzer.py`), Brevo Newsletter 2.0 y Autopilot 2.0 |
| **ADR-021** | `2026-11-08` | Aceptado | `L375` | Evolución de Weather Service a Observatorio Climático & Laboratorio ML (`v2.0.0`), Estrategia de Almacenamiento en 3 Etapas de Coste 0 € y Ejecución Híbrida Argon/Flash |
| **ADR-022** | `2026-11-08` | Aceptado | `L403` | Data Truth Pipeline: Derivados JSON en Upstream, Frontend Remote-First y Persistencia Local Opcional (`v3.0.0`) |
| **ADR-023** | `2026-11-09` | Aceptado | `L440` | Diagnóstico "¿Es normal?", Warming Stripes, Marcador Público IA vs OWM en Dos Capas y Corrección del Mapeo de Variables (`v3.1.0`) |
| **ADR-024** | `2026-11-12` | Aceptado | `L465` | Refactorización SDD de `Autopilot 2.0`, Retirada de `gh copilot` / CrewAI y Arquitectura `Brevo Newsletter 2.0 Anti-Churn` |
| **ADR-025** | `2026-11-12` | Aceptado | `L485` | Transformador Universal de Markdown (`markdown_syndicator.py`), API `CoderLegion` y Sindicación Canónica (`Hito 7.4`) |
| **ADR-026** | `2026-11-13` | Aceptado | `L505` | Buscador Bioclimático de Destinos, Clima Gemelo Z-Score y Enriquecimiento Retrocompatible de `climatology.json` (`Hito W3.5` / `v3.2.0`) |
| **ADR-027** | `2026-11-13` | Aceptado | `L525` | Motor de Crecimiento W3.6 y Solución Intermedia SEO (`v3.3.0`) |
| **ADR-028** | `2026-11-16` | Aceptado | `L545` | Orquestación Omnicanal Escalonada en 24h (Protocolo Híbrido de 3 Olas para SEO Canónico y Algoritmo LinkedIn) (`Hito 7.6` / `SPEC-OPS-AUTOPILOT v2.2.0`) |
| **ADR-029** | `2026-11-17` | Aceptado | `L565` | Arquitectura 100 % Client-Side Offline, Currículo Fonético Dual `ES ⇔ EN` y Verificación Lectora Determinista sin STT en Nube (`apps/reading/` / `v1.0.0`) |
| **ADR-030** | `2026-11-19` | Aceptado | `L586` | Paginación Server-Side `12/24/48` con Resumen Desacoplado (`include_summary`), Join Embebido PostgREST, Verificación JWT Local `ECC (P-256)` vía JWKS y Resiliencia Móvil en LifeOps (`v1.2.0` — Hitos 1.8 a 1.11) |
| **ADR-031** | `2026-11-21` | Aceptado | `L616` | Auditoría Integral y Actualización de Skills del Escuadrón Helix (`v2.0`), Integración de Google Chrome Modern Web Guidance 1.0 y Consolidación de Aprendizajes Empíricos (`2026-11-21`) |
| **ADR-032** | `2026-11-22` | Aceptado | `L643` | Arquitectura Zero-CDN Dual-Mode, Motor Determinista BOM/LTB en Cliente y Unificación FastAPI sobre `obs_radar` (`apps/obs-management/` v2.0.0 — Hitos `OBS-1` a `OBS-5`) |
| **ADR-034** | `2026-11-24` | Aceptado | `L691` | Federación en 3 Capas (`Datalaria OS`), Escuadrón `Datalaria Mercator` (`M01`–`M04`), Arquitectura de Marca en 3 Verticales y Privacidad Financiera (`INV-PULSE-13`) |
| **ADR-035** | `2026-11-25` | Aceptado | `L715` | Consultor Directivo en Capa 0 (`00B-board-advisor`), Portfolio Balance `70/20/10`, Telemetría Dual, Reinversión Cash-Positive y Hoja de Ruta `Datalaria Apex` / `Datalaria Media` (`Hito 9.4b`) |
| **ADR-036** | `2026-11-29` | Aceptado | `L737` | Consolidación Estratégica de Monetización Antifrágil AGI (2026–2030), Descarte de *Pay-Per-Crawl* (`0A`) y Plan Escalonado P0/P1/P2 (`Hito 9.5b`) |
| **ADR-037 (Reservado — Hito 9.7b, 2027-01-26)** | `-` | Reservado | `L761` | Sustitución de Merchant of Record (MoR) Post-Lemon Squeezy |
| **ADR-038** | `2026-11-30` | Aceptado | `L766` | Estrategia *Validate-First* de Mini-Activos Interactivos Embebidos en Artículos → App Dedicada (`Simuladores de Negocio y Técnicos`) |
| **ADR-039** | `2026-12-02` | Aceptado | `L792` | Evolución a *Datalaria Agent Harness 2.0* (Alineación con *Building Reliable AI Agents with Gemini Neon 4*, 4 Capas *Learn / Guard / Review / Score* y Plan en 3 Olas) |
