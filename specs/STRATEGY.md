# STRATEGY.md — Estrategia Maestra y North Star de Datalaria (`Datalaria OS`)

> **Versión:** 1.4.0 · **Custodio:** [`00-chief-orchestrator`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-os/00-chief-orchestrator.md) + Red-Team [`00B-board-advisor`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-os/00B-board-advisor.md) · **Decisiones:** `ADR-034`, `ADR-035`, `ADR-036`, `ADR-038`  
> **Higiene Anti-Bloat:** Máximo `80` líneas. Solo se carga en decisiones estratégicas, lanzamientos o auditorías (`INV-OS-1`).

---

## 1. Misión, 3 Horizontes Coexistentes y Telemetría Dual
Convertir **Datalaria** en un ecosistema digital autofinanciado que genere ingresos pasivos crecientes preservando **coste fijo `0 €/mes`** (techo `<= 25–50 €/mes` solo si autofinanciado *cash-positive*) y operando simultáneamente 3 horizontes deliberados sin inversión externa:
1. **Hobby Premium / Career Equity:** Laboratorio personal/familiar y portfolio de ingeniería IA de élite (no prioritario, nunca a `0`).
2. **Estudio Bootstrapped (`Mercator Real`):** Motor actual hacia primeros ingresos reales en `€` con márgenes `> 90 %`.
3. **Spin-off SaaS B2B / Multi-Marca:** Evolución hacia software/agentes B2B y *Datalaria Media* financiada **100 % con ingresos propios**.

- **North Star:** **Ingresos Netos Mensuales (`€`, MoR actual Lemon Squeezy → migración pre-`31 Mar 2027`, Hito `9.7b`)** + **Suscriptores Activos (Brevo ES/EN)**.
- **Telemetría en Doble Capa (`ADR-035`):** GA4 producción permanece intacto hasta la **1.ª venta** (curva motivacional); todas las decisiones de negocio leen en paralelo el **Tráfico Externo Neto** (sin `localhost`, spam ni `site:`), tráfico AI/GEO y `sync_revenue.py`.

---

## 2. Escalera de Monetización Híbrida (`EN-First`) y Doble Motor AGI (`ADR-036`)
El `71.9%` de impresiones GSC son en inglés (**EN**). Prioridad **EN-First** con paridad `ES ⇔ EN` y resiliencia ante la era agéntica/AGI (`2026–2030`, informe [`datalaria_roi_agi_evaluation.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/docs/strategy/datalaria_roi_agi_evaluation.md)):

| Peldaño | Oferta | Precio Objetivo | Rol Estratégico |
| :--- | :--- | :---: | :--- |
| **0. Captación (0B)** | Editorial 100 % abierto + `llms.txt` + **Mini-Simuladores Embebidos** + Sandboxes Dual-Mode + *Helix Starter* (MIT) + *MCP local MIT* | `0 €` | Demostrar rigor en `< 3 s`, validar demanda real antes de construir Apps, elevar retención/PTR Dev.to y captar citaciones GEO/leads Brevo. **0A (*Pay-Per-Crawl*) descartada.** |
| **1. Volumen** | Kits (`pack-dafo..stock`) y Kits Software (`pack-pulse`, `pack-obs`, `pack-sdd`) | `5 € – 19 €` | Primera compra sin fricción (Early-Bird `19 €`, PVP `39 €`) y lista de compradores `#7/#8`. |
| **2. Ticket Medio** | Suites (`suite-01..03`), `mega-bundle` (`39 €`), **Helix Pro Harness (`79 €`)** y **Datalaria Apex** | `15 € – 79 €` | **Foco #1 (`ai_systems`):** *Agentic Harnesses* con veto/FinOps. **Apex:** Consejo C-Level sobre Suites 1–3 + `pack-obs`. |
| **3. Margen B2B** | Licencias Equipo / Corporativas (`5–20` usuarios: Kits, Helix Harness y Apex) | `99 € – 299 €` | Multiplicar ingreso neto B2B sin soporte 1-a-1 (acceso a repo privado + factura VAT). |
| **4. High-Ticket / Escala** | **BYOD `/apps/` → *Deployable Architecture as a Service*** (VPC privada cliente) o SaaS/Pro | `3.500–15.000 €` / MRR | **Foco #2 (`executive_b2b`):** Embudo pasivo desde `OBS-Radar`/Apex BYOD sin prospección en frío. |

---

## 3. Estadios de Madurez, Reinversión Cash-Positive y Compuertas
- **Regla de Reinversión Cash-Positive (`ADR-035`):** Desde el `1.er €` neto, se autoriza reinvertir hasta `<= 50 %` del beneficio acumulado en capacidades agénticas (*Gemini Plus*, APIs, infra `<= 25–50 €/mes`) manteniendo siempre caja positiva y `0` deuda.
- **Compuertas de Descarte / Posposición (`ADR-036`):** **Opción 0A (*Pay-Per-Crawl*) descartada** (`0,92–8 €/mes` vs. `37×–48×` en 0B). **Opción 5 (Afiliación B2B + 1–2 Benchmarks DevRel)** opera como experimento asimétrico sin banners intrusivos. **MCP remoto de pago (`x402`)** pospuesto a `Q4 2027+` (tras validar 1 MCP local MIT) y **Suite EU AI Act/Evals** pospuesta a `H2 2027` (listas Brevo de validación en Enero `>= 15` leads). Publicidad display y **Datalaria Media** en *stand-by* hasta Estadio 2 (`> 500 €/mes` o `> 10.000` ses. netas/mes).

| Estadio | Horizonte | Meta Ingresos | Dotación y Desbloqueos Autorizados |
| :--- | :---: | :---: | :--- |
| **Estadio 1 (Actual)** | Q4 2026 – Q2 2027 | `0 → 500 €/mes` | **Capa 0** (`00` + `00B`) + **Helix** (12) + **Scriba** (8) + **Mercator** (`M01`–`M04`) · Dominio único `datalaria.com`. |
| **Estadio 2 (Escala)** | Q2 2027 – 2028 | `500 → 2.500 €/mes` | Desbloquea `M05`/`M06`, **Datalaria Media** / multi-marca, publicidad selectiva (`> 10k` netas) y primer tier SaaS/MRR. |
| **Estadio 3 (Autonomía)** | 2028+ | `> 2.500 €/mes` | Desbloquea Escuadrón **Aegis** (FinOps, Legal/Compliance, SLAs) y spin-off B2B Enterprise. |

---

## 4. Reglas de Foco (`70 / 20 / 10`) y Guilds Transversales
1. **Portfolio Balance `70 / 20 / 10` (`< 500 €/mes`):** **`70 %`** Armas B2B, Mercator y Doble Motor AGI (`pack-obs`, `Helix` + Harnesses, `OBS-Radar` BYOD / `Apex`, migración MoR `9.7b`) · **`20 %`** Blog semanal amplio + cimiento GEO `0B` + **Mini-Simuladores Embebidos** + experimento `Opción 5` · **`10 %`** *Open Lab* (máx. `1` hito ligero/mes).
2. **Estrategia *Validate-First* de Simuladores Embebidos → App Dedicada (`ADR-038`):** Todo simulador cuantitativo de negocio (Monte Carlo, Little/Kingman, ROP, Pareto/RICE, EVM/PERT) o técnico (Token/Context FinOps, pgvector) nace primero como **mini-activo interactivo Zero-CDN embebido en su artículo** (`<= 15 KB`, ES/EN, paridad matemática exacta con el post, telemetría GA4 `sim_interact` / `sim_cta_click` y puente directo al Kit). Solo se promueve a **App PWA B2B de Simulación Cuantitativa (`/apps/`, ventana objetivo Abril–Mayo 2027 · Hito `9.8c`)** si la cohorte supera a D+30/D+60 la compuerta de tracción (`>= 100` interacciones `sim_interact`, ratio de uso `>= 15 %`, o `>= 5` clics de conversión / `>= 2` compras atribuidas).
3. **Estrategia *Distribution Blitz + Launch Week* (Defecto Ene 2027 · Revisión Post-Diciembre):** Priorizar distribución externa (`M04`: *Show HN*, Reddit nicho, Product Hunt, GitHub MIT) y captura de tráfico ganado (CTR GSC + PTR Dev.to + CoderLegion) frente al volumen bruto de artículos. **Diciembre 2026 permanece íntegro** como experimento controlado (lanzamientos + `pack-obs` `9 Dic` + mini-simuladores) para evaluar tráfico externo neto y ventas reales al inicio de enero (`00`/`00B`); por defecto se adopta la **Helix Launch Week (`12–16 Ene 2027`, 5 entregas consecutivas)** con *Helix Starter MIT* y `<= 2` envíos Brevo.
4. **Validación Previa de Apex y Cero Releases Silenciosas (`INV-OS-3`):** Activar teaser/waitlist de **Datalaria Apex** al cierre de la *Helix Launch Week* (`16 Ene`) y autorizar desarrollo completo solo con `>= 3` señales reales de demanda; toda release `MAJOR`/`MINOR` dispara relevo a `E01` y `M01`.
5. **4 Guilds de Fuente Única:** **Revenue & Pricing** (`M02` → `09`/`E05`) · **SEO & Inteligencia** (`E02` + `ops/pulse/` Doble Capa → `00B`/`02`/`08`/`E04`/`M02`) · **Marca & Voz** (`specs/_brand.md`) · **Garantía & Privacidad** (`10`/`11`/`E07`, veto exclusivo `INV-HELIX-1`).
