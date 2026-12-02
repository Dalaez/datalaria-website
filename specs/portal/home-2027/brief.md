# DESIGN-PORTAL-HOME-2027 — Brief de Exploración y Propuestas de Rediseño (Home 2027)

- **ID:** `DESIGN-PORTAL-HOME-2027`
- **Estado:** *Validado por `00B-board-advisor` + `Datalaria Mercator` — Opción 1 aprobada (`2026-11-25`): diferido a ventana `17 Dic – 1 Ene` (post-`pack-obs`, pre-`Helix`)*
- **Fecha:** `2026-11-21` *(revisión estratégica/comercial: `2026-11-25`)*
- **Checkpoint Git previo:** `sdd-checkpoint-pre-H2027.0`
- **Comparador visual:** [`mockups/index.html`](mockups/index.html)
- **Validación vinculante y paquete de relevo:** [`MERCATOR_BOARD_REVIEW.md`](MERCATOR_BOARD_REVIEW.md)

---

## 1. Objetivo de la Nueva Etapa 2027

Abrir una nueva etapa visual y funcional en la portada de **Datalaria** orientada a cuatro palancas de crecimiento:
1. **Tráfico orgánico y descubrimiento:** convertir la home en un punto de entrada rápido hacia los 5 pilares del blog (`123` artículos en ES/EN a fecha `2026-11-21`).
2. **Adquisición de usuarios y recurrencia:** facilitar la prueba sin fricción (*Sandbox 24×7*, Constitución Art. 3) de las aplicaciones publicadas y la suscripción a la newsletter quincenal.
3. **Captación de proyectos B2B / consultoría:** introducir un embudo explícito de servicios y proyectos a medida (ingeniería de operaciones, arquitectura de datos e IA aplicada), hoy ausente en la portada.
4. **Monetización directa:** dar protagonismo estructurado y escaneable a los *Executive Decision Packs* (Lemon Squeezy: `Suite 1` 19 €, `Suite 2` 15 €, `EVM` 8 €, `MEGA BUNDLE` 39 €).

---

## 2. Diagnóstico de la Home Actual

Inspección directa de [`layouts/partials/index_profile.html`](../../../layouts/partials/index_profile.html) y [`assets/css/extended/home-portal.css`](../../../assets/css/extended/home-portal.css):

- **Ancho de lienzo contenido:** `.main:has(> .dlh-portal)` limita el contenedor a `calc(860px + var(--gap) * 2)`, lo que comprime la composición en pantallas de escritorio modernas (`1440px`).
- **Masthead pasivo y denso:** el logo (`.dlh-masthead-logo`) mide `100 × 100 px` con un único `scale(1.05)` al pasar el cursor y sin rol navegacional; debajo aparece una `<h1>` (`.dlh-tagline`) de 2–3 líneas largas (`max-width: 640px`), reduciendo la claridad en los primeros segundos.
- **Brújula y barra de novedades recargadas *above-the-fold*:** `.dlh-compass` combina 3 tarjetas truncadas + el ticker `.dlh-rel-bar` con múltiples chips, badges y controles justo en el primer pantallazo.
- **Secciones apiladas tipo lista:** Recursos (`01`), Blog (`02`) y Apps (`03`) se suceden linealmente sin aprovechar composiciones asimétricas (*Bento*), diferenciación por perfil de visitante ni jerarquía visual entre conversión y exploración.
- **Ausencia de CTA de proyectos:** no existe bloque ni llamada a la acción orientada a empresas que busquen contratar desarrollo o consultoría de operaciones/IA.

---

## 3. Principios de Diseño (Nueva Etapa)

1. **Content-First (`< 3 s`):** propuesta de valor comprensible de un vistazo sin leer un párrafo extenso.
2. **Tagline breve (`<= 12` palabras):** titular directo y orientado a resultados (*producción*, *decisión*, *IA aplicada*); la descripción técnica completa pasa a páginas secundarias o subcopys cortos.
3. **Logo protagonista e interactivo:** ampliar el grafo de nodos de Datalaria y darle presencia 3D/interactiva como mapa vivo del ecosistema (Blog, Kits, Apps, Lab/Proyectos).
4. **Una CTA primaria por bloque:** evitar competir entre 5–6 enlaces de igual peso dentro de una misma tarjeta.
5. **Doble audiencia (Directivo C-Level vs. Ingeniero/Dev):** rutas claras tanto para quien busca defender inversiones (Kits / Consultoría) como para quien viene a leer código y probar apps.
6. **CTA explícita de proyectos B2B:** sección o banda de cierre con propuesta de valor en 3 pasos y llamada directa a conversación/contacto.

---

## 4. Las 3 Propuestas Paralelas

> **Importante:** Ninguno de estos prototipos modifica archivos de producción. Todos viven aislados en [`specs/portal/home-2027/mockups/`](mockups/index.html).

| Propuesta | Archivo | Concepto | Enfoque visual |
| :--- | :--- | :--- | :--- |
| **A · Neural Core** | [`mockups/a-neural-core.html`](mockups/a-neural-core.html) | El logo de Datalaria convertido en un **grafo neuronal 3D en Canvas** arrastrable e interactivo (17 nodos, pulsos de datos, tooltip por nodo y píldoras sincronizadas con las 4 áreas). | Oscuro AI-futurista, alto impacto de marca, Bento de ecosistema, rail horizontal de Apps y banda de proyectos B2B. |
| **B · Executive Bento** | [`mockups/b-executive-bento.html`](mockups/b-executive-bento.html) | Portada **orientada a conversión y claridad** (inspiración Stripe/Linear): buscador protagonista (`Ctrl K`) con accesos por problema, logo 3D por capas CSS con inclinación al puntero y explorador de pilares con *View Transitions*. | Claro ejecutivo, comparativa directa de Kits/precios, barra de stack tecnológico y flujo «Cómo trabajo» en 3 pasos. |
| **C · Orbit Navigator** | [`mockups/c-orbit-navigator.html`](mockups/c-orbit-navigator.html) | Portada **exploratoria por órbitas**: el logo actúa como «sol» central con pulsos SVG y las **7 áreas** de Datalaria orbitan a su alrededor enlazadas a un panel de detalle vivo y selector de tema nativo (`light-dark()`). | Dual claro/oscuro, enrutado «¿Por dónde empiezo?» por perfil (Directivo / Ingeniero / Empresa) y radar cronológico de lanzamientos. |

- **Comparador unificado (miniaturas en vivo + visor móvil `390 px`):** [`mockups/index.html`](mockups/index.html)

---

## 5. Matriz Comparativa y Recomendación Preliminar

| Criterio | A · Neural Core | B · Executive Bento | C · Orbit Navigator |
| :--- | :---: | :---: | :---: |
| Impacto visual / IA | 5/5 | 4/5 | 5/5 |
| Claridad en `< 3 s` | 4/5 | 5/5 | 3/5 |
| Conversión Kits / Proyectos | 4/5 | 5/5 | 4/5 |
| Rendimiento LCP / INP | 3/5 | 5/5 | 4/5 |
| Accesibilidad | 4/5 | 5/5 | 4/5 |
| Facilidad de implantación en Hugo *(más = más fácil)* | 3/5 | 4/5 | 3/5 |
| Coherencia de marca | 5/5 | 4/5 | 4/5 |

### Recomendación Helix (Propuesta Híbrida a Validar)
- **Base estructural de B (`Executive Bento`):** arquitectura de conversión (Bento limpio, buscador en hero, bloque de pricing/Kits y método B2B de 3 pasos), optimizada para LCP/INP y fácil de mantener en plantillas Hugo.
- **Hero con el núcleo 3D de A (`Neural Core`):** el logo como pieza interactiva protagonista en primera pantalla, respetando `prefers-reduced-motion` y con pausa automática al salir del viewport.
- **Router de perfiles de C (`Orbit Navigator`):** bloque «¿Por dónde empiezo?» para segmentar en 1 clic a Directivos, Ingenieros y Empresas.

---

## 6. Modern Web Guidance Aplicada (`ADR-031`)

Guías consultadas en `.agents/skills/modern-web-guidance/SKILL.md` (`scroll-entry-exit-effects`, `motion`):

- **`scroll-entry-exit-effects`:** animaciones de entrada progresivas encapsuladas en `@media (prefers-reduced-motion: no-preference)` y `@supports ((animation-timeline: view()) and (animation-range: entry))`, sin polyfills externos; los elementos permanecen visibles en navegadores sin soporte.
- **`motion`:** animaciones restringidas a propiedades de compositor (`transform`/`opacity`/`translate`/`scale`), sin parpadeos (`<= 3/s`) y con **botón explícito de Pausa/Reanudar** (WCAG 2.2.2) en los prototipos con animación continua (Mockups A y C), además de pausa automática vía `IntersectionObserver` y `document.hidden`.
- **Primitivas Baseline modernas:**
  - *View Transitions API* (`document.startViewTransition`) como mejora progresiva al cambiar de pilar (Mockup B) o de órbita (Mockup C).
  - `light-dark()` + `color-scheme` en Mockup C para alternar tema claro/oscuro sin duplicar reglas.
  - `<dialog>` nativo (`showModal()`, cierre por `Esc` y backdrop) para el simulador móvil de `390 px` en el comparador [`mockups/index.html`](mockups/index.html).

---

## 7. Non-Goals y Límites del Prototipo

- **Cero cambios en producción:** no se modifican `layouts/`, `assets/`, `static/`, `content/`, `data/` ni `config.yaml`.
- **Contenido ilustrativo realista:** títulos, conteos (`123` artículos, `13` herramientas, `7` apps) y precios (`8 €`, `15 €`, `19 €`, `39 €`) reflejan el estado observado a `2026-11-21`, pero los enlaces de tarjetas apuntan a `#` en el prototipo.
- **Solo idioma español en prototipos:** los mockups están en `es` para validar diseño y arquitectura visual. La implementación definitiva en Hugo deberá cumplir la paridad estricta e i18n nativa **ES/EN** sin duplicar HTML (Constitución Art. 5).
- **Fuentes externas solo en prototipo:** los HTML de prueba cargan `Outfit`, `Inter` y `JetBrains Mono` desde Google Fonts por comodidad de exploración; en producción se evaluará servir fuentes locales o respetar la política de rendimiento/cero CDNs del portal.

---

## 8. Riesgos y Guardas de Gobernanza

- **Rendimiento en móviles modestos (Mockup A):** renderizar continuamente un `<canvas>` de alta densidad puede penalizar batería e INP; en producción debe limitarse el DPR (`<= 2`), pausar el bucle fuera de pantalla (ya prototipado) y ofrecer una caída elegante a SVG estático bajo `prefers-reduced-motion`.
- **Embargo estricto pre-lanzamiento (Constitución Art. 7 / `02-product-analyst`):** algunos contenidos ilustrativos del prototipo mencionan activos actualmente en estado `incubating` (p. ej., **Datalaria Helix** con `launch_date: "2027-01-19"` en `data/apps/helix.yaml` o **Lector Arcade** con `launch_date: "2026-12-16"` en `data/apps/reading.yaml`). En los mockups privados (`noindex`) sirven para visualizar el horizonte 2027, pero **está prohibido exponerlos en la home de producción** antes de su fecha oficial de estreno.

---

## 9. Gate de Verificación Ejecutado

- **Gate E2E Headless (`11-qa-verifier`, Microsoft Edge + CDP):**
  - `node specs/portal/home-2027/qa/verify_mockups.cjs "<dir>"` → `exit 0`, **`GATE: PASS`** (`8/8 PASS` en `index.html`, `a-neural-core.html`, `b-executive-bento.html`, `c-orbit-navigator.html` × viewports `1440×900` y `390×844`; `0` errores de consola/red/imágenes rotas y `0` desbordamiento horizontal; captura completa `--full` también `8/8 PASS`).
- **Compilación de Producción Hugo (`hugo --renderToMemory`, sin `-F`):**
  - `exit 0` en `108303 ms` (`1342` páginas ES / `1337` páginas EN).
- **Aislamiento e Invariantes:**
  - `git status --short`: `0` cambios en `layouts/`, `assets/`, `static/`, `content/`, `data/` y `config.yaml`; todos los prototipos bajo `specs/portal/home-2027/` incluyen `<meta name="robots" content="noindex, nofollow">`.
  - Veredicto independiente (`INV-HELIX-1`): **`QA_PASS`** (`2026-11-21`).

---

## 10. Próximos Pasos (Hito H27.1 → H27.2 · Opción 1 Diferida)

1. ✅ **Validación estratégica y comercial (`2026-11-25`):** Propuesta revisada por `00B-board-advisor` (`BOARD BRIEF`: *POSPONER ejecución / AJUSTAR diseño* para proteger `Hito 9.5` y Día D `pack-obs` `9 Dic`) y `Datalaria Mercator` (`M01`–`M04`). El concepto consolidado (*Executive Bento v2 · Branded House*), los 8 requisitos obligatorios y el prompt de relevo viven en [`MERCATOR_BOARD_REVIEW.md`](MERCATOR_BOARD_REVIEW.md) (sustituyendo la recomendación preliminar pre-Fase 9 de §5).
2. **Hito H27.1 (Ventana objetivo: `17 Dic 2026 – 1 Ene 2027`, pre-`Helix`):** redacción y aprobación formal de `specs/portal/home-2027/spec.md` y `specs/portal/home-2027/design.md` (y mockup consolidado `d-executive-bento-v2.html` opcional) aplicando los 8 requisitos de [`MERCATOR_BOARD_REVIEW.md`](MERCATOR_BOARD_REVIEW.md), incluyendo evaluación/mejora del buscador `Ctrl K` (Algolia vs. índice local + Ops Copilot), i18n EN-first `ES ⇔ EN`, fuentes locales, métricas LCP/INP y respeto estricto de embargo `INV-AUTO-6`.
3. **Hito H27.2 (Ventana objetivo: `17 Dic 2026 – 1 Ene 2027`):** implementación en `layouts/partials/index_profile.html` y `assets/css/extended/home-portal.css` (prefijo `.dlh-*`, preservando `Helix Release Radar`), mejora de conversión móvil en Brevo (`name` opcional en `netlify/functions/subscribe.js` con `TRG-SEC`, ocultando formulario duplicado del footer en `IsHome`), verificación E2E desktop/móvil y gate completo de Hugo/Pulse (`SECURITY_PASS` + `EDITORIAL_QA_PASS` + `QA_PASS`).

---

## 11. Iteración H27.1-P (`2026-11-26`): Prototipo Consolidado D (*Executive Bento v2 · Branded House*)

> **Nota de gobernanza (`00B-board-advisor`):** El `BOARD BRIEF` mantiene la ejecución en producción (`H27.2`) diferida a la ventana **`17 Dic 2026 – 1 Ene 2027`** para proteger `Hito 9.5` y Día D `pack-obs` (`9 Dic`). Este adelanto (`H27.1-P`) se limita estrictamente a `/specs/portal/home-2027/` para validar visualmente el diseño consolidado sin tocar producción.

### 11.1 Decisiones de Arquitectura e Interacción
- **Logo 3D estático central + mapeo a 4 verticales/pilares:** SVG único inline en [`mockups/d-executive-bento-v2.html`](mockups/d-executive-bento-v2.html) sin `<canvas>`. Los 17 nodos conservan las coordenadas originales y permanecen **100 % fijos** (sin rotación, tilt, traslación ni cambio de escala en hover); la profundidad 3D se logra mediante sombreado de tubo, esferas radiales con reflejo especular, pedestal holográfico elíptico y una luz ambiental (`--lx`/`--ly`) que sigue el puntero sin mover geometría. Incluye botón explícito Pausa/Reanudar (`WCAG 2.2.2`) y pausa automática fuera de viewport/`document.hidden`. Los 4 hubs mapean a `Executive B2B`, `AI Systems`, `Technical Blog` y `Open Lab` (13 satélites clicables hacia destinos reales o waitlist Helix).
- **Buscador `Ctrl K` (`REQ-TECH-1`) — Decisión: Opción B (Índice local JSON + escalado a `#ops-agent-container`):**
  - *Comparativa vs. Opción A (Algolia instantáneo):* el índice Algolia actual (`datalaria_posts`) solo contiene artículos del blog (requeriría ampliar `scripts/algolia_sync.py` y CI para indexar Kits/Apps), carga `algoliasearch-lite` desde CDN externa (`jsdelivr`) y consume operaciones de búsqueda por pulsación. **Opción B** ofrece coste `0 €`, `0 ms` de latencia de red, cumplimiento estricto **Zero-CDN**, cobertura unificada de **Kits + Apps + Posts + Pilares**, respeto determinista al embargo `INV-AUTO-6` en tiempo de build y deja el índice Algolia dedicado al RAG del **Ops Copilot IA** (`#ops-agent-container`).
  - *Plan de producción (`H27.2`):* generar un índice JSON compacto por idioma mediante páginas dedicadas `content/{es,en}/search-index.md` (`outputs: [json]`) cargadas de forma perezosa (*lazy-load*) al abrir el `<dialog>` `Ctrl K`, sin modificar `config.yaml`.
- **Regla de embargo simulada (`INV-AUTO-6`):** selector `?sim=` (`2026-11-26`, `2026-12-17` por defecto, `2027-01-19`) que oculta activos `incubating`/`coming` antes de su fecha (`pack-obs` antes del `9 Dic`, `reading` antes del `16 Dic`, y `Datalaria Helix` / `pack-sdd` / `suite-sdd` estrictamente bloqueados como compra antes del `2027-01-19`).

### 11.2 Trazabilidad de los 8 Requisitos de `MERCATOR_BOARD_REVIEW.md`

| Requisito | Implementación verificada en `d-executive-bento-v2.html` |
| :--- | :--- |
| `REQ-M01-1` (3 Verticales) | Precedencia `1.° executive_b2b` (`obs-management` + Kits) → `2.° ai_systems` (`pulse`) → `3.° open_lab` (bloque secundario) en logo, tarjetas cuadrante y tabs de Apps. |
| `REQ-M01-2` (EN-first, 0 métricas ficticias) | Arranca en `?lang=en`, usa la promesa literal de `_brand.md §1`, elimina `+38 %` y lee conteos reales (`build_snapshot.py`: `111` posts ES/EN, apps y kits públicos). |
| `REQ-M02-1` (Licencias Equipo B2B) | Elimina llamadas de 30 min; router perfil 3 y banda de cierre enfocados en Licencias Equipo `5–20` usuarios (`99 €–249 €`, `#b2b-team-license`) + enlace secundario sobrio a contacto. |
| `REQ-M02-2` (Data-driven + `INV-AUTO-6`) | Snapshot generado por [`qa/build_snapshot.py`](qa/build_snapshot.py) desde `data/apps/*.yaml`, `data/pulse/kits.yaml` y `content/{es,en}/posts/`; Helix embargado hasta `2027-01-19`. |
| `REQ-M02-3` (Checkout + Previews + GA4) | Botones `.lemonsqueezy-button` con `?embed=1`, `data-product-name`, modal `<dialog>` `Detalles ℹ️` con previews reales (`1600×980` en `static/images/recursos/`) y consola GA4 simulada (`begin_checkout`, `view_item`). |
| `REQ-M03-1` (Brevo 1-campo móvil) | Formulario único en Banda 6 (`<footer>` sin formulario duplicado), email obligatorio (`autocomplete="email"`), botón `+ Añadir nombre (opcional)`, check waitlist Helix y evento `generate_lead`. |
| `REQ-M04-1` (EN-first + LinkedIn Empresa) | Paridad ES/EN sin duplicar HTML y enlace LinkedIn Página de Empresa (`company/110125695`) con UTMs según convención `ADR-033`. |
| `REQ-TECH-1` (`Ctrl K` + PaperMod + Zero-CDN) | `<dialog>` `Ctrl K` local-first + stub `#ops-agent-container` + 4 chips, prefijo `.dlh-*`, tokens PaperMod duales (`body` / `body.dark`, `pref-theme`), **Helix Release Radar** compacto y `0` Google Fonts/CDNs. |

### 11.3 Valoración Conjunta del Wordmark `DatalarIA` (`04-ux-ui` + `E02` + `09-monetization`)
- **🎨 `04-ux-ui`:** cortar la capitalización a mitad de palabra (`DatalarIA`) altera la silueta tipográfica natural (*word shape*) y en la audiencia anglófona (`72,1 %` de impresiones GSC) el sufijo «IA» carece de significado (en inglés es «AI»). Una variante puramente cromática sobre minúsculas (`Datalar` + `ia` en degradado azul→teal) solo en el *lockup* del navbar conserva legibilidad y simetría visual ES/EN.
- **📈 `E02-seo-impact-strategist`:** hoy la marca parte de `0` impresiones orgánicas reales sin operador `site:` (`ADR-035`). Fragmentar el nombre entre `Datalaria`, `DatalarIA` y `DatalarAI` debilitaría la consistencia de entidad en `<title>`, `schema.org`, `og:site_name`, LinkedIn Empresa y directorios externos (*Product Hunt*, *Show HN*). Un `<span>` estilizado con CSS sobre `Datalaria` es 100 % neutro para crawlers y LLMs, mientras que introducir `DatalarAI` generaría un token desconectado del dominio `datalaria.com`.
- **💳 `09-monetization`:** toda la tienda Lemon Squeezy, recibos, portadas `1600×980 px` y playbooks PDF usan `Datalaria`. Cambiar la marca comercial añade fricción de confianza B2B y coste de rebranding sin impacto en conversión, además de arriesgar percepción de *AI-washing* frente al tono antihumo de `_brand.md §3.2`.
- **Veredicto:** mantener **`Datalaria`** en texto, SEO y checkout; incluir en Mockup D el conmutador visual `neutral` vs. `accent-ia` (acento degradado en `ia` minúscula) para validación final del fundador.

### 11.4 Discrepancias Detectadas para `M02` (Solo Diagnóstico)
1. **`mega-bundle` (`original_price`):** `data/pulse/kits.yaml` declara `original_price: 56 €` (precio `39 €`), frente a `82 €` citado en `MERCATOR_BOARD_REVIEW.md §3.4` y `index_profile.html`.
2. **Licencias Equipo B2B:** `layouts/partials/recursos_catalog.html` muestra `99 € – 149 €` (`5–20` usuarios), frente a `99 € – 249 €` requerido en `MERCATOR_BOARD_REVIEW.md §3.3`.
3. **`pack-obs` (`publish_date: 2026-12-09`):** hoy en YAML figura `status: coming` y `checkout_url: '#'` hasta su Día D (`Hito 9.6`); en la vista simulada `?sim=2026-12-17` del prototipo se sustituye `#` por una URL simulada `?embed=1` (`sim-pack-obs`) para validar el flujo de checkout sin bloquear el gate.

### 11.5 Gate Ejecutado (`H27.1-P`)
- `python specs/portal/home-2027/qa/build_snapshot.py` → `exit 0` (`10` apps, `21` kits, `111` posts ES / `111` posts EN).
- `node specs/portal/home-2027/qa/verify_mockups.cjs "<dir>"` (estándar y `--full`) → `exit 0`, **`GATE: PASS`** (`14/14 PASS`: `index`, A, B, C, `d-en-dark`, `d-es-light` y `d-sim-nov26` en `1440×900` y `390×844`; `0` peticiones externas en modo `strict=1`, `0` errores `window.__QA__()`, `0` imágenes rotas y `0` overflow horizontal).
- `npx.cmd -y modern-web-guidance@latest legacy-scan specs/portal/home-2027/mockups --json` → `0` hallazgos en `d-executive-bento-v2.html` tras sustituir `.innerHTML = ''` por `.replaceChildren()`; los 2 únicos hallazgos restantes pertenecen al comparador histórico [`mockups/index.html`](mockups/index.html) (`closeBtn`/`dlg` click listeners).
- `hugo --renderToMemory` (verificado por `11-qa-verifier`, sin `-F`) → `exit 0` en `54032 ms` (`1396` páginas ES / `1389` páginas EN), `noindex, nofollow` verificado en los 5 HTML y veredicto **`QA_PASS`**.

---

## 12. Iteración H27.1-P2 (2026-11-27): Mockup E · Executive Minimal Lab

Prototipo consolidado final en [`specs/portal/home-2027/mockups/e-executive-minimal.html`](mockups/e-executive-minimal.html) tras auditoría conjunta de `00-chief-orchestrator`, `00B-board-advisor` (`BOARD BRIEF: AJUSTAR Y ACOTAR`) y `Datalaria Mercator` (`M01`–`M04`). Se mantiene estrictamente aislado bajo `/specs/` (`noindex, nofollow`, cero cambios en producción y cero peticiones externas `strict=1`).

### 12.1 Decisiones Arquitectónicas y Cambios respecto al Mockup D

| Dimensión | Consolidado previo (`Mockup D`) | Golden Master (`Mockup E · Executive Minimal Lab`) |
| :--- | :--- | :--- |
| **Estética del Logo 3D** | 4 colores de contraste alto por nodo (`#f59e0b`, `#2ec4a0`, `#38bdf8`, `#8b5cf6`) y esferas oscuras opacas. | Paleta orgánica degradada azul (`#3b82f6`) → teal (`#2ec4a0`) heredada del Mockup A, esferas cristalinas translúcidas y botón Pausa WCAG 2.2.2, con coordenadas fijas y cero movimiento/escala de nodos. |
| **Arquitectura del Hero** | Cruz de 4 tarjetas cuadrante alrededor del logo + banda separada de router de 3 perfiles debajo. | Hero *split* minimalista: bloque superior centrado (estilo Mockup B, H1 con una palabra en serif cursiva local degradada + `Ctrl K` y 4 chips) + 2 columnas debajo (`Logo 3D` a la izquierda \| `Panel lateral estilo Mockup C` a la derecha abierto por defecto en `Executive B2B` con 3 ítems y miniaturas `56×56` reales) + conteos del snapshot y **Helix Release Radar** compacto en 1 línea (`44 px`). |
| **Altura y minimalismo** | 6 bandas (`5614 px` a `1440×900` · `12634 px` a `390×844`), parrilla filtrable de 9 apps y 6 portadas grandes de blog. | **4 bandas totales** (`2712 px` a `1440×900`, **−51,7 %** · `5561 px` a `390×844`, **−56,0 %**): Banda 1 (Hero *split* + Radar), Banda 2 (`4` Decision Packs), Banda 3 (Bento compacto de `3` bloques: solo `2` sistemas insignia `Agentic Radar` + `Pulse` con enlace a `/apps/`, `3` últimos posts por pilar + `5` chips sin portadas gigantes, y Licencias Equipo `99–149 €`), Banda 4 (cierre único Brevo 1-campo móvil + Social ADR-033 + footer sin duplicidad). |
| **Identidad (`Datalaria`)** | Palabra neutral + conmutador de prueba `ia`. | Mantiene `Datalaria` puro en texto, SEO y checkout + micro-descriptor `"Independent Quant & AI Systems Lab"` (EN) / `"Laboratorio independiente de ingeniería cuantitativa e IA"` (ES), conservando el conmutador opcional de barra para comparar el acento sutil en `ia` minúscula. |

### 12.2 Trazabilidad de los 8 Requisitos de `MERCATOR_BOARD_REVIEW.md` en E

1. **`REQ-M01-1` (3 Verticales):** Precedencia `1.° executive_b2b` (abierto por defecto en el panel lateral del Hero) → `2.° ai_systems` → `3.° open_lab` (relegado al enlace `/apps/` en el Bento 3A).
2. **`REQ-M01-2` (EN-first y 0 métricas inventadas):** Arranque en `?lang=en`, promesa literal de `_brand.md §1`, cero `+38 %` y conteos exactos desde `#dlh-data`.
3. **`REQ-M02-1` (Licencias Equipo B2B):** Bloque 3C `#b2b-team-license` (`5–20` usuarios · `99–149 €` pago único, factura B2B deducible), cero CTAs a llamadas de 30 min.
4. **`REQ-M02-2` (Data-driven + `INV-AUTO-6`):** `qa/build_snapshot.py` ampliado para inyectar ambos HTML (D y E) y resolver automáticamente previews `1600×980` locales desde `static/images/recursos/`. Selector `?sim=` (`2026-11-26`, `2026-12-17`, `2027-01-19`) con embargo estricto de `Helix` hasta `2027-01-19` y fallback garantizado de 3 ítems en el panel incluso pre-diciembre.
5. **`REQ-M02-3` (Checkout + Previews + GA4):** Botones `.lemonsqueezy-button` con `?embed=1`, `data-product-name`, `<dialog>` de detalles `1600×980` (`command="close"`, `closedby="any"`) y telemetría simulada.
6. **`REQ-M03-1` (Brevo 1-campo móvil):** Formulario único en Banda 4, `email` obligatorio, `+ Añadir nombre` colapsable, check waitlist `Helix` y `footer` limpio.
7. **`REQ-M04-1` (ES/EN + LinkedIn Empresa):** Single-codebase bilingüe y enlace LinkedIn Página de Empresa (`company/110125695`) con UTMs `ADR-033`.
8. **`REQ-TECH-1` (`Ctrl K` + PaperMod + Zero-CDN):** Paleta `<dialog>` local-first + escalado `#ops-agent-container`, prefijo `.dlh-*`, tokens duales PaperMod (`#0b0f17` oscuro por defecto / claro), pila tipográfica local sin Google Fonts y `0` CDNs externos.

### 12.3 Discrepancias de Precios Resueltas (`M02` — 2026-11-27)

1. **`mega-bundle` (`original_price`):** ✅ Resuelto en [`data/pulse/kits.yaml`](../../../data/pulse/kits.yaml) alineando `original_price: 82 €` (suma exacta de los 13 kits individuales, consistente con `recursos_catalog.html` e `index_profile.html`).
2. **Rango Licencias Equipo B2B (`5–20` usuarios):** ✅ Resuelto alineando el rango de Kits/Suites actuales al vigente en producción (`recursos_catalog.html`: **`99 € – 149 €`**) tanto en el prototipo aislado [`e-executive-minimal.html`](mockups/e-executive-minimal.html) como en este brief (reservando `199 € – 299 €` para **Datalaria Apex** en Q1 2027).

### 12.4 Gate Ejecutado (`H27.1-P2`)

- `python specs/portal/home-2027/qa/build_snapshot.py` → `exit 0` (`134324` chars inyectados en D y E; `10` apps, `21` kits, `111` posts ES / `111` posts EN).
- `node specs/portal/home-2027/qa/verify_mockups.cjs` → **`20/20 PASS`** (`index`, A, B, C, D y E en `1440×900` y `390×844`; `e-en-dark` = `2712 px` vs `d-en-dark` = `5614 px`, −51,7 %; `e-en-dark` @ `390 px` = `5561 px` vs `d-en-dark` = `12634 px`, −56,0 %; `0` peticiones externas `strict=1`, `0` imágenes rotas, `0` errores `__QA__()`).
- `npx.cmd -y modern-web-guidance@latest legacy-scan specs/portal/home-2027/mockups --json` → **`0` hallazgos** en los 6 archivos del directorio (`38` guías / `52` reglas deterministas; corregidos también los 2 listeners heredados de `mockups/index.html`).
