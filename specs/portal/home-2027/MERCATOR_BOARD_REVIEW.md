# MERCATOR_BOARD_REVIEW — Validación Estratégica (`00B`) y Comercial (`Mercator`) de Home 2027

- **ID:** `REVIEW-PORTAL-HOME-2027`
- **Fecha de emisión:** `2026-11-25`
- **Estado:** `VALIDADO · OPCIÓN 1 APROBADA (Diferido a ventana 17 Dic – 1 Ene, pre-Helix)`
- **Autores:** 🦅 [`00B-board-advisor`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-os/00B-board-advisor.md) · 💰 [`M01`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-mercator/M01-revenue-orchestrator.md) · 💎 [`M02`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-mercator/M02-cro-pricing-revops.md) · 🔁 [`M03`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-mercator/M03-lifecycle-retention.md) · 🚀 [`M04`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-mercator/M04-distribution-marketplaces.md)
- **Propósito:** Paquete de relevo autocontenido (*Handoff Pack*) para evolucionar los mockups de [`specs/portal/home-2027/mockups/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/portal/home-2027/mockups/index.html) y abrir los Hitos **`H27.1`** (`spec.md` + `design.md`) y **`H27.2`** (implementación Hugo ES/EN) en la ventana **`17 Dic – 1 Ene`** sin perder coherencia con **Fase 9** ([`STRATEGY.md v1.1.0`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/STRATEGY.md) y [`_brand.md v1.1.0`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/_brand.md)).

---

## 1. Contexto y Tarjetas Oficiales de Gobernanza

Los prototipos de `Hito H27.0` (`a-neural-core.html`, `b-executive-bento.html`, `c-orbit-navigator.html`) fueron creados el `2026-11-21`, **antes** de completarse la **Fase 9**:
- `Hito 9.1` (`24 Nov`): Gobierno `Datalaria OS`, `STRATEGY.md`, `_brand.md` (3 verticales) y Escuadrón `Mercator`.
- `Hito 9.3` (`24 Nov`): CRO `/recursos/`, Licencias Equipo B2B (`99–149 €`), flujos Brevo evergreen y playbooks externos.
- `Hito 9.4` (`24 Nov`): Despliegue visual de las **3 Verticales Canónicas** en el Home actual (`index_profile.html`) y `/apps/`.
- `Hito 9.4b` (`25 Nov`): `ADR-035`, `00B-board-advisor` y telemetría en Doble Capa (`IMPACT_REPORT.md`).

### 1.1 Tarjeta Consultiva `BOARD BRIEF` (`00B-board-advisor`)

```text
BOARD BRIEF · Propuesta: Rediseño Home 2027 (H27.1–H27.2) · Veredicto: POSPONER ejecución / AJUSTAR diseño
Encaje 70/20/10 y Horizonte: Compite por el 70 % Mercator pero actúa hoy como inversión de Marca/Career (H1) sin impacto inmediato en 1.ª venta.
Coste de Oportunidad: Crítico — el 26 Nov arranca Hito 9.5 (sync_revenue real, Brevo, directorios, LinkedIn) y el 9 Dic es el Día D de pack-obs (19 €).
Realidad Doble Capa (ADR-035): 619 sesiones externas netas/30d (vs. 3.172 GA4 bruto) · 0 imp. marca real sin site: · 25 visitas GEO · 0 € verificados aún (sync_revenue pendiente).
Puente Comercial / GEO Obligatorio: La Home final debe ser 100 % data-driven en 3 verticales (Executive B2B → AI Systems → Open Lab), EN-first (72,1 % GSC) y checkout embebido.
Riesgo Principal + Contramedida: Over-engineering pre-venta + deshacer Hito 9.4 → Diferir H27.1/H27.2 a la ventana 17 Dic – 1 Ene (post-pack-obs y pre-Helix) con los 8 ajustes Mercator cerrados.
```

### 1.2 Tarjeta `TRIAGE MERCATOR`

```text
TRIAGE MERCATOR · Auditoría Diseño Home 2027 (Pre-H27.1) · Talla: M
Superficies afectadas: brand_positioning | cro_pricing | lifecycle_brevo | external_dist
Roles activados (4 de 4): 💰 M01 · 💎 M02 · 🔁 M03 · 🚀 M04 + Veto diferido a H27.1/H27.2: 🛡️ 10-security-privacy · ✅ 11-qa-verifier · ✅ E07-editorial-qa
Roles en banquillo: Ninguno (validación comercial integral previa a diseño final)
Verification Gate: Revisión documental sin cambios en producción (git status solo en /specs/ + hugo --renderToMemory exit 0 + pytest verde)
Presupuesto y Gobernanza: 1 ciclo consultivo · Cero cambios en código · Aprobación humana recibida: SÍ (Opción 1 · 2026-11-25)
```

### 1.3 Ventana de Ejecución Confirmada

- **Bloqueo táctico actual (`26 Nov – 16 Dic`):** Prioridad absoluta a `Hito 9.5` (`26 Nov – 3 Dic`), lanzamientos `pack-stock` (`26 Nov`), `suite-03` (`30 Nov`), `mega-bundle` (`3 Dic`), **Día D `pack-obs` (`9 Dic` — `Hito 9.6`)**, *BOARD BRIEF D+7* y estreno editorial de `reading` (`16 Dic`).
- **Ventana aprobada para `H27.1` → `H27.2`:** **`17 Dic 2026 – 1 Ene 2027`** (justo antes de arrancar `Hito 9.7` el `2 Ene` para el estreno global de **Datalaria Helix** el `19 Ene`). Así, todo el tráfico frío EN-first de *Product Hunt / Show HN / GitHub Helix Starter* aterrizará ya en la nueva Home **Executive Bento v2**.

---

## 2. Evaluación de Mockups `H27.0` y Dirección Elegida

| Mockup | Decisión | Qué se conserva | Qué se descarta o corrige |
| :--- | :---: | :--- | :--- |
| **A · Neural Core** ([`a-neural-core.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/portal/home-2027/mockups/a-neural-core.html)) | **Referencia estética (oscuro)** | Estética oscura ejecutiva (`#060a13`/`#0b0f17`) alineada con `_brand.md §3.3`; botón pausa WCAG 2.2.2. | Descartar `<canvas>` continuo 2D (LCP/INP `3/5` en móviles modestos); eliminar protagonismo de `LifeOps` (*Open Lab*) y menciones embargadas (`Lector Arcade`, `Helix 12 agentes`). |
| **B · Executive Bento** ([`b-executive-bento.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/portal/home-2027/mockups/b-executive-bento.html)) | **✅ Base estructural ganadora** | Claridad `< 3 s` (`5/5`), rendimiento LCP/INP (`5/5`), facilidad en Hugo (`4/5`), logo 3D en capas CSS/SVG sin `<canvas>`, buscador `Ctrl K` con chips por problema, Bento de entregables (`XLSX`/`PPTX`/`PDF`), explorador de pilares con *View Transitions*. | Añadir soporte **dual oscuro/claro PaperMod** (modo oscuro ejecutivo de primera clase); eliminar métrica inventada `+38 %` (`.f4`, viola `_brand.md §3.2`); sustituir `LifeOps` como app insignia y reconducir «Consultoría / Llamada 30 min» hacia Licencias Equipo B2B. |
| **C · Orbit Navigator** ([`c-orbit-navigator.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/portal/home-2027/mockups/c-orbit-navigator.html)) | **Extraer 2 patrones** | Bloque **«¿Por dónde empiezo?»** por perfil y estrategia nativa de tema dual (`light-dark()` / tokens). | Descartar navegación principal por 7 órbitas (`3/5` claridad, oculta contenido y mezcla `Apps & Lab` sin `Agentic Radar` ni `Pulse`). |

**Concepto final consolidado:** ***Executive Bento v2 · Branded House*** (Base B + Logo 3D CSS/SVG de B + Modo Oscuro Ejecutivo de A/C con soporte dual PaperMod + Router de 3 Perfiles de C reorientado a `STRATEGY.md`).

---

## 3. Checklist de los 8 Requisitos Obligatorios (`Mercator` + Decisiones del Fundador)

Todo mockup consolidado (`d-executive-bento-v2.html`) y las futuras especificaciones `specs/portal/home-2027/{spec,design}.md` **DEBEN** cumplir estos 8 requisitos:

### 💰 `M01` — Arquitectura de Marca y 3 Verticales (`_brand.md v1.1.0`)
1. **`REQ-M01-1` · Precedencia Estricta de las 3 Verticales (no revertir `Hito 9.4`):**
   - Orden innegociable *above the fold* y en tarjetas: **1.° `executive_b2b`** (`Agentic Radar v2.0` + Kits/Suites B2B) → **2.° `ai_systems`** (`Datalaria Pulse v1.6`, y `Datalaria Helix` solo desde `2027-01-19`) → **3.° `open_lab`** (`LifeOps`, `Weather`, `Reading` desde `16 Dic`, `Neon Snake`, `Flashcards`, `Conversor`, `Maths`) en bloque secundario claramente etiquetado.
   - Los 4 nodos protagonistas del logo 3D CSS/SVG se mapean a: **`Executive B2B (Kits)` · `AI Systems (Apps)` · `Blog Técnico` · `Open Lab`**.
2. **`REQ-M01-2` · Promesa EN-First y Tolerancia Cero a Métricas Inventadas:**
   - Promesa basada en [`_brand.md §1`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/_brand.md):
     - **EN:** *"Deterministic engineering, quantitative decision models & production-ready AI systems."*
     - **ES:** *"Ingeniería determinista, modelos cuantitativos y sistemas de IA que llegan a producción."*
   - **Prohibido** incluir métricas ficticias (`+38 %` de Mockup B). Toda cifra mostrada en Hero o Bento debe emanar dinámicamente de Hugo/Pulse (`len $posts`, apps `live`/`active`, kits `available`, `ES/EN`).

### 💎 `M02` — CRO, Pricing, Embargos y Telemetría (`STRATEGY.md` + `kits.yaml`)
3. **`REQ-M02-1` · Sustituir «Consultoría / Llamada 30 min» por «Equipos & Licencias B2B»:**
   - Alineado con [`STRATEGY.md §2`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/STRATEGY.md) (Peldaños 1–3 pasivos sin soporte 1-a-1; Peldaño 4 solo tras tracción), se elimina la promesa de llamadas abiertas de 30 min.
   - El 3.er perfil del router y la banda de cierre se enfocan en **Equipos y Empresas: Licencias Corporativas (`5–20` usuarios, `99 € – 249 €`, factura B2B deducible)** con CTA principal hacia el catálogo/licencias y enlace secundario sobrio (*«¿Despliegue corporativo a medida? Contacto →»*).
4. **`REQ-M02-2` · Catálogo 100 % Data-Driven y Firewall de Embargo (`INV-AUTO-6`):**
   - Leer ofertas desde `data/pulse/kits.yaml` y apps desde `site.Data.apps`, filtrando estrictamente `status in ["live", "active", "available"]` y `publish_date <= now`.
   - En la ventana `17 Dic – 1 Ene`, el escaparate comercial de 4 slots en Home debe priorizar los activos de mayor margen/tracción ya liberados: **`Mega Bundle` (`39 €`, 13 kits valorados en `82 €`)**, **`pack-obs` (`19 €` Early-Bird / `39 €` PVP, live desde `9 Dic`)**, **`Datalaria Pulse Kit` (`19 €` / `39 €`)** y **`Suite 1` (`19 €` / `29 €`)** o **`Suite 3` (`22 €` / `34 €`)**.
   - **Embargo estricto:** `Datalaria Helix` (`pack-sdd` / `suite-sdd` / `apps/helix`) permanece **100 % oculto** como producto disponible hasta el `2027-01-19` (solo se admite enlace a su waitlist oficial si aplica).
5. **`REQ-M02-3` · Checkout Embebido, Previews `1600×980` y Telemetría GA4:**
   - Todos los CTAs de compra usan `.lemonsqueezy-button`, URLs con `?embed=1` y atributos `data-product-name` compatibles con los selectores de [`layouts/partials/extend_footer.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/layouts/partials/extend_footer.html#L187-L250) (`begin_checkout`, `purchase`).
   - Cada tarjeta de Kit/Suite ofrece acceso secundario a **`Detalles ℹ️`** (`/{lang}/recursos/#<id>` con capturas reales `1600×980 px`) y **`Guía técnica 📖`**.

### 🔁 `M03` — Lifecycle Brevo y Conversión Móvil *(Decisión #2 confirmada)*
6. **`REQ-M03-1` · Captación Brevo Unificada y Optimizada para Móvil:**
   - **Sin duplicidad:** Ocultar la caja `.newsletter-section` de [`extend_footer.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/layouts/partials/extend_footer.html#L15-L47) cuando `{{ if not .IsHome }}` para que la Home tenga un único formulario de alta conversión.
   - **Mejora de conversión móvil (aprobada):** Evolucionar [`netlify/functions/subscribe.js`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/netlify/functions/subscribe.js#L47) en `H27.2` para que el campo `name` sea **opcional** (permitiendo alta en 1 solo campo `email` en móvil, auto-inyectando `language: site.Language.Lang` y preservando 100 % retrocompatibilidad cuando `name` sí se envíe). *Dispara obligatoriamente `TRG-SEC` (`10-security-privacy`) + test de validación.*
   - **Propuesta de valor real:** Sustituir *"Quincenal, sin ruido"* por **Digest Semanal Curado + nuevos modelos cuantitativos y Sandboxes**, con micro-puente opcional hacia la **Waitlist Early-Bird de `Datalaria Helix`** (`list: 'helix'`, listas Brevo `#5/#6`).

### 🚀 `M04` + Ingeniería — Adquisición EN-First, Buscador `Ctrl K` Mejorado y Frontera Hugo *(Decisión #1 confirmada)*
7. **`REQ-M04-1` · EN-First, PLG Sandbox-First y LinkedIn Página de Empresa:**
   - Diseñar y probar longitudes de copys primero en **inglés (`en`)** (`72,1 %` de impresiones GSC) garantizando paridad exacta `ES ⇔ EN` sin duplicar plantillas (Constitución Art. 5).
   - Hero con doble ruta clara sin fricción: **Probar Sandboxes gratis (`0` login)** + **Explorar Kits B2B**.
   - Bloque social enlazado a la **Página de Empresa de LinkedIn** con UTMs `ADR-033` para cerrar las `10` alertas de *Dark Social* y hacer crecer la página desde `0` seguidores.
8. **`REQ-TECH-1` · Buscador `Ctrl K` Mejorado + Frontera PaperMod + Zero-CDN:**
   - **Buscador `Ctrl K` (Decisión #1 aprobada):** En `H27.1` realizar una evaluación comparativa rápida y especificar una **mejora real del buscador** frente al estado actual, valorando:
     - *Opción A (Algolia Instant + Ops Copilot):* aprovechar el índice Algolia existente (coste `0 €`) para mostrar resultados instantáneos agrupados por tipo (`Kits · Apps · Posts`) dentro de un `<dialog>` nativo `Ctrl K` + botón directo *"Preguntar al Ops Copilot IA"* que abre `#ops-agent-container` ([`algolia-agent.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/layouts/partials/algolia-agent.html)).
     - *Opción B (Híbrido Zero-CDN local + Copilot):* paleta `Ctrl K` sobre el `index.json` generado por Hugo (0 latencia de red, `0 €`, funciona offline) + botón de escalado al Copilot IA.
     - En ambos casos, acompañar el input con 4 chips por problema real que resuelvan a activos vivos (*Stock de seguridad*, *Obsolescencia BOM*, *DAFO Cuantitativo*, *Content Ops*).
   - **Aislamiento en PaperMod:** Confinar los cambios de `H27.2` a [`layouts/partials/index_profile.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/layouts/partials/index_profile.html) y [`assets/css/extended/home-portal.css`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/assets/css/extended/home-portal.css) (ampliando `.main:has(> .dlh-portal)` de `860px` a `1200px` y manteniendo prefijo `.dlh-*` + variables PaperMod), sin reescribir `<header>`/`<footer>` globales en esta iteración.
   - **Conservar componentes críticos:** Preservar el **Helix Release Radar** (`INV-PORTAL-REL-1..4`) en formato compacto y usar fuentes locales/stack optimizado (sin Google Fonts externas que penalicen LCP).

---

## 4. Arquitectura Objetivo en 6 Bandas (*Executive Bento v2 · Branded House*)

1. **Banda 1 · Hero Dual-Mode (`1200px`, oscuro ejecutivo por defecto + soporte claro PaperMod):**
   - Eyebrow dinámico del último lanzamiento vivo (`pack-obs` / `Agentic Radar v2.0`).
   - Titular corto (`<= 12` palabras) + subtítulo de 1 línea alineado a `_brand.md`.
   - **Buscador mejorado (`Ctrl K`)** + 4 chips por problema real + doble CTA PLG (*Sandboxes gratis* / *Kits B2B*) + conteos reales Hugo/Pulse.
   - **Logo 3D en capas CSS/SVG** (de Mockup B, sin `<canvas>`) con 4 núcleos clicables (`Executive B2B`, `AI Systems`, `Blog`, `Open Lab`) y fallback estático bajo `prefers-reduced-motion`.
2. **Banda 2 · Router de 3 Perfiles («¿Por dónde empiezo?» — de C, adaptado a `STRATEGY.md`):**
   - *Directivo / Operaciones* → Kits B2B & `Agentic Radar v2.0`.
   - *Ingeniero / AI Builder* → `Datalaria Pulse`, Blog técnico & Sandboxes.
   - *Equipos & Empresas* → Licencias Equipo B2B (`5–20` usuarios, `99–249 €`) y despliegues.
3. **Banda 3 · Escaparate Comercial `Executive Decision Packs` (de B, 100 % data-driven `kits.yaml`):**
   - 4 tarjetas activas con badges `XLSX`/`PPTX`/`PDF`, precios exactos, `.lemonsqueezy-button` (`?embed=1`), `Detalles ℹ️` (`1600×980 px`) y CTA `Ver catálogo completo →`.
4. **Banda 4 · Apps & Sistemas por las 3 Verticales (preservando `Hito 9.4`) + Helix Release Radar:**
   - Pestañas `Todas · Executive B2B · AI Systems · Open Lab` con `Agentic Radar` y `Pulse` siempre primeros, doble botón (`Probar Sandbox ↗` + `Ficha →`) y barra compacta minimizada del **Helix Release Radar** (`INV-PORTAL-REL-1..4`).
5. **Banda 5 · Explorador del Blog en 5 Pilares (de B con *View Transitions*):**
   - Pestañas con conteos reales de Hugo, 3–6 últimos artículos por pilar con portada y tiempo de lectura, y acceso al archivo completo.
6. **Banda 6 · Cierre Unificado (Newsletter Brevo 1-campo móvil + Licencias Equipo B2B + Social LinkedIn Empresa):**
   - Reemplaza el formulario del footer en `IsHome`, integra captación optimizada móvil (`subscribe.js` con `name` opcional), micro-puente a waitlist `Helix` y enlace trazado con UTMs a LinkedIn Empresa.

---

## 5. Contratos de Integración y Gates para `H27.1` / `H27.2`

| Superficie | Archivo Fuente / Contrato | Regla Crítica |
| :--- | :--- | :--- |
| Plantilla Home | `layouts/partials/index_profile.html` | Data-driven ES/EN sin duplicar HTML (Constitución Art. 5). |
| Estilos Home | `assets/css/extended/home-portal.css` | Prefijo `.dlh-*`, tokens PaperMod (`--theme`, `--entry`, `--primary`, `--border`), `.dark` nativo. |
| Catálogo Kits | `data/pulse/kits.yaml` | Respeto estricto a `status: available` y `publish_date <= now` (`INV-AUTO-6`). |
| Catálogo Apps | `data/apps/*.yaml` | Fuente única de versiones y `brand_vertical` (Constitución Art. 8.2). |
| Checkout & GA4 | `layouts/partials/extend_footer.html` | Mantener `.lemonsqueezy-button`, `?embed=1`, `data-product-name` y ocultar `.newsletter-section` si `.IsHome`. |
| Buscador / IA | `layouts/partials/algolia-agent.html` | Evaluar paleta `<dialog>` `Ctrl K` (Algolia instantáneo vs. `index.json` local) + puente a `#ops-agent-container`. |
| Brevo Serverless | `netlify/functions/subscribe.js` | Hacer `name` opcional (`TRG-SEC` obligatorio con `10-security-privacy`), mantener allowlist `['newsletter', 'helix']`. |

### Verification Gates Obligatorios al Ejecutar `H27.1` y `H27.2`
- `python -m ops.helix.cli verify --spec specs/portal/home-2027/spec.md` (`100/100`)
- `modern-web-guidance` `legacy-scan` (`0` hallazgos)
- Suite E2E Edge Headless `1440×900` y `390×844` en `/es/` y `/en/` (modos claro y oscuro, `0` errores consola/red, `0` overflow horizontal, `0` fuga de activos `incubating`)
- `python -m ops.pulse.build_index` + `python -m ops.pulse.publish_public` + `python -m pytest ops/helix/tests ops/pulse/tests -q`
- `hugo --renderToMemory` (exit `0`, paridad ES/EN)
- Veredictos independientes (`INV-HELIX-1` / `INV-OS-2`): **`SECURITY_PASS`** (`10`), **`EDITORIAL_QA_PASS`** (`E07`) y **`QA_PASS`** (`11`).

---

## 6. Prompt de Relevo (Listo para Copiar y Pegar en la Conversación de Diseño)

> Copia este bloque en la conversación de diseño de los mockups de la Home cuando abras la ventana **`17 Dic – 1 Ene`** (o cuando quieras generar el mockup consolidado `d-executive-bento-v2.html`):

```text
Retomamos el diseño de Home 2027 (Hito H27.1) tras validar los mockups A/B/C con 00B-board-advisor y Datalaria Mercator.

Lee obligatoriamente antes de proponer o editar nada:
1. specs/portal/home-2027/MERCATOR_BOARD_REVIEW.md (fuente vinculante con los 8 requisitos obligatorios y las 3 decisiones afinadas).
2. specs/portal/home-2027/brief.md y specs/portal/home-2027/mockups/b-executive-bento.html (base estructural ganadora).
3. specs/_brand.md, specs/STRATEGY.md y specs/portal/spec.md (jerarquía de 3 verticales ya desplegada en Hito 9.4).

Objetivo de esta sesión:
- Evolucionar los prototipos hacia el diseño consolidado "Executive Bento v2 · Branded House" (Base B + logo 3D en capas CSS/SVG sin <canvas> + tema dual oscuro/claro PaperMod + router de 3 perfiles de C adaptado a Licencias Equipo B2B en lugar de consultoría 1-a-1).
- Cumplir estrictamente los 8 requisitos de MERCATOR_BOARD_REVIEW.md:
  1. Jerarquía 3 verticales (1.° Executive B2B: Agentic Radar + Kits -> 2.° AI Systems: Pulse -> 3.° Open Lab).
  2. Promesa EN-first de _brand.md y cero métricas inventadas (eliminar "+38 %").
  3. Sustituir llamadas de 30 min por Licencias Equipo B2B (99–249 €).
  4. Catálogo 100 % data-driven (kits.yaml + data/apps/*.yaml) con embargo estricto INV-AUTO-6 (Helix oculto hasta 19 Ene).
  5. Checkout .lemonsqueezy-button (?embed=1) + Detalles 1600x980 + telemetría GA4.
  6. Newsletter Brevo unificada (sin duplicar footer en Home) y optimizada para conversión móvil (email-only con name opcional en subscribe.js).
  7. Buscador Ctrl K mejorado: evaluar y proponer la mejor opción entre paleta <dialog> sobre Algolia existente vs. búsqueda instantánea local index.json + escalado al Ops Copilot IA (#ops-agent-container), a coste 0 €.
  8. Aislamiento en index_profile.html + home-portal.css (prefijo .dlh-*), preservando Helix Release Radar y sin Google Fonts externas en producción.

Paso 1: Genera el prototipo consolidado (d-executive-bento-v2.html o spec.md + design.md de H27.1) con soporte ES/EN y dual oscuro/claro para validación visual antes de lanzar H27.2.
```
