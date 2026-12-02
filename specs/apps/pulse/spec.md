# Especificación Técnica SDD: Datalaria Pulse (`pulse`)

> **ID de Especificación:** `SPEC-APP-PULSE`  
> **Versión:** `1.6.0`  
> **Estado:** `APPROVED`  
> **Propietario de Dominio:** Datalaria (Operations Engineering & Applied AI)  
> **Ubicación del Código Fuente:** `apps/pulse/web/` (Frontend SPA) · `ops/pulse/` (Motor Python ETL + Kit Factory)  
> **Ubicación del Artefacto Público:** `static/apps/pulse/` (Ruta web: `/apps/pulse/`)

---

## 1. Propósito Ejecutivo y Modelo de Monetización (Business Context)

### 1.1 Problema que Resuelve
Elimina la doble entrada manual y la desincronización de calendarios editoriales en herramientas externas (como Notion o Trello) para equipos de documentación técnica, SEO, marketing de contenidos B2B y medios digitales. **Datalaria Pulse** automatiza el gobierno de activos editoriales (*Content Ops as Code*) extrayendo directamente del repositorio (o de `sitemap.xml` / exports de Notion) el estado de cada Post, Aplicación y Kit, evaluando determinísticamente su paridad bilingüe (`ES ⇔ EN`), salud SEO, caducidad documental y cruzándolo con métricas de rendimiento orgánico (GA4 + Google Search Console).

### 1.2 Vínculo de Monetización (Dual-Mode Strategy — Constitución Art. 3)
- **Modo 1 — Executive Sandbox Público (Gratis / Instantáneo / 24x7):**
  - Accesible en `https://datalaria.com/apps/pulse/` sin registro ni llamadas a backends externos.
  - Carga el dataset público pre-calculado (`static/apps/pulse/data/public.json`), mostrando los activos publicados, programados y las ideas marcadas con `visibility: public`.
  - **Privacidad de Métricas por Diseño:** Expone métricas reales de GA4 y Search Console transformadas exclusivamente a **escalas relativas** (percentil `rank_pct`, índice base 100 sobre la mediana `index_100` y variación porcentual `trend_30d_pct`), ocultando cifras absolutas de negocio y activos prospectivos (`visibility: private`).
  - Permite además al visitante **cargar en memoria (100% en navegador) su propio CSV exportado de Notion** para visualizar al instante su propio tablero Tabla / Kanban / Calendario y auditoría de paridad/SEO antes de comprar el Kit.
- **Modo 2 — Vista Privada Local & Kit Descargable (v1 Sin Backend Cloud):**
  - La suscripción alojada Pro/Team con Supabase queda **aparcada (ADR-012 Ronda 3)** hasta validar tracción en el Hito 5.8.
  - En local (`npm run dev` o generador Excel privado), el propietario de Datalaria visualiza el 100% de sus activos (incluyendo `visibility: private` y métricas absolutas de GA4/GSC).
- **Upsell Directo (Lemon Squeezy):**
  - **Producto Vinculado:** **Datalaria Pulse — Content Ops & Notion Migration Kit** (plantilla maestra Excel `.xlsx` compatible con Excel 2016+/365 + importador automático de Notion por Power Query y script Python + generador Git/Hugo/Astro + guía paso a paso de conexión GA4 y Search Console con Service Account propia).
  - **Integración en Catálogo:** Publicado en `/es/recursos/` y `/en/resources/` e integrado con botones de conversión trazados en GA4 dentro de la App y de la serie de 5 artículos.

---

## 2. Arquitectura del Módulo y Flujo de Datos

```mermaid
flowchart LR
    subgraph Fuentes["Fuentes de Verdad (Repo + APIs)"]
        MD["content/{es,en}/posts/**\n(Front Matter + Cuerpo + Git Log)"]
        AP["data/apps/*.yaml\n(Catálogo de Apps)"]
        KT["data/pulse/kits.yaml\n(Catálogo de Kits B2B)"]
        BL["data/editorial/backlog.yaml\n(Ideas y Programados)"]
        NO["Export CSV de Notion\n(Migración Única / Usuario)"]
        GA["Google Analytics 4\n(Data API)"]
        GSC["Google Search Console\n(Search Analytics API)"]
    end

    subgraph Ops["El Músculo: ops/pulse/ (Python + Pydantic v2)"]
        MIG["migrate_notion.py"]
        IDX["build_index.py\n(Indexador + Paridad + SEO Score)"]
        MET["sync_metrics.py\n(Extractor GA4 + GSC)"]
        PUB["publish_public.py\n(Filtro Visibilidad + Relativización)"]
        XLS["kit/build_pulse_kit.py\n(Generador Excel .xlsx)"]
    end

    NO -.->|"Hito 5.2"| MIG --> BL
    MD & AP & KT & BL --> IDX --> FULL["data/pulse/private/index.json\n(Ignorado en static/)"]
    GA & GSC --> MET --> MPRIV["data/pulse/private/metrics.json\n(Métricas Absolutas)"]
    FULL & MPRIV --> PUB --> PUBLIC["static/apps/pulse/data/public.json\n(Solo public + Métricas Relativas)"]
    FULL & MPRIV --> XLS --> PRIVXLS["data/pulse/private/Pulse_Private_Tracker.xlsx\n(Uso Interno Datalaria - Fuera de packages/)"]
    XLS --> KITZIP["packages/pulse/Datalaria_Pulse_Kit.zip\n(Entregable Lemon Squeezy)"]

    PUBLIC --> WEB["Pulse Web App (React + Vite + TS)\n/apps/pulse/ (Tabla · Kanban · Calendario · Salud)"]
```

### 2.1 Manifiesto de Archivos (File Manifest)
| Archivo / Directorio | Rol y Responsabilidad |
| :--- | :--- |
| `specs/apps/pulse/spec.md` | Especificación técnica SDD canónica de Datalaria Pulse. |
| `data/pulse/kits.yaml` | Catálogo estructurado de Kits y Suites B2B de Datalaria (fuente única para Pulse y páginas de recursos). |
| `data/editorial/backlog.yaml` | Registro de ideas y artículos futuros sin fichero Markdown creado aún (`visibility: public \| private`). |
| `data/pulse/private/` | Directorio local (excluido de `static/` y protegido por `.gitignore` para datos sensibles) con `index.json`, `metrics.json`, `monthly_metrics.json`, `gsc_queries.json`, `channel_metrics.json`, `social_metrics.json`, `distribution_ledger.json`, `imports/linkedin/`, `impact_report.json` y (gitignored por `INV-PULSE-13`) `revenue_metrics.json`, `executive_state.json`, `REVENUE_REPORT.md`. |
| `ops/pulse/models.py` | Contratos Pydantic v2 estrictos (`ContentAsset`, `LanguageParity`, `SeoAudit`, `RelativeMetrics`, `AbsoluteMetrics`, `GscQueryMetric`, `ChannelAttributionMetric`, `NativePlatformMetric`, `DistributionLedgerEntry`, `CannibalizationAlertItem`, `PublicPulseDataset`, `RevenueMetricsReport`, `LemonSqueezySummary`, `BrevoAudienceSummary`, `ExecutiveStateSnapshot`). |
| `ops/pulse/migrate_notion.py` | Script determinista de migración desde el CSV exportado de Notion hacia `backlog.yaml` y validación contra los posts del repo. |
| `ops/pulse/build_index.py` | Escáner de `content/{es,en}/posts/`, `data/apps/*.yaml`, `data/pulse/kits.yaml` y `backlog.yaml`; calcula conteo real de palabras, paridad bilingüe, auditoría SEO y enlaces cruzados. |
| `ops/pulse/sync_metrics.py` | Extractor automatizado de métricas de GA4 (`screenPageViews` 30d/prev 30d, `totalUsers`, `userEngagementDuration`, adquisición por `sessionSource`/`sessionMedium`/`sessionCampaignName` y eventos clave de conversión) y Search Console paginado (`["page"]`, `["page", "query"]`, `["date"]`, ventana actual y previa) con desglose bilingüe ES/EN, auto-detección de propiedad y flags `--check-gsc` / `--strict-gsc`. |
| `ops/pulse/sync_social_metrics.py` | Extractor gratuito omnicanal (`ADR-033`): ingesta nativa de **Dev.to** (`GET /api/articles/me/published`), **CoderLegion** (`GET /api/v1/posts/{id}` con `X-API-Key` sobre `distribution_ledger.json`) y **LinkedIn Página de Empresa** (dual: API oficial `organizationalEntityShareStatistics` + `followerStatistics` cuando exista **Community Management API**, más parser determinista `openpyxl` para `.xlsx` oficiales). X/Twitter nativo permanece explícitamente en stand-by (coste `0 €`). |
| `ops/pulse/sync_revenue.py` | Extractor privado de ingresos y audiencia coste `0 €` (`ADR-034`, `INV-PULSE-13`): consulta **Lemon Squeezy API v1** (`GET /v1/orders`, `/v1/products`, `/v1/checkouts`) y **Brevo API v3** (`GET /v3/contacts/lists`, `/v3/emailCampaigns`), descarta el 100 % de PII en memoria antes de serializar, genera `revenue_metrics.json`, `executive_state.json` y `REVENUE_REPORT.md` (gitignored) con flags `--dry-run` y `--strict`. |
| `ops/pulse/publish_public.py` | Compilador de seguridad que filtra activos `private` y transforma métricas absolutas en índices relativos (`public.json`), bloqueando cualquier fuga de datos privados. |
| `ops/pulse/build_llms_txt.py` | Generador determinista GEO (`ADR-036` / Hito `9.5c`): lee `index.json`, `data/apps/*.yaml` y `data/pulse/kits.yaml` y emite `static/llms.txt` (`< 12 KB`) y `static/llms-full.txt` con filtro estricto de verticales `executive_b2b`/`ai_systems` (+ mención breve Open Lab), embargo `INV-AUTO-6` y cero PII/métricas privadas. |
| `ops/pulse/kit/build_pulse_kit.py` | Fábrica programática (`openpyxl`) que genera la plantilla maestra `Pulse_Content_Ops.xlsx` (para el Kit de clientes) y el tracker privado poblado de Datalaria. |
| `ops/pulse/tests/` | Suite `pytest` de validación de invariantes (paridad ES/EN, relativización, ausencia de fugas privadas, integridad de Excel, cimiento GEO `llms.txt`). |
| `apps/pulse/web/` | Código fuente de la SPA (React 19 + Vite + TypeScript + Tailwind/CSS variables de Datalaria): vistas Tabla, Kanban, Calendario, Salud Editorial e importador CSV de Notion en cliente. |
| `static/apps/pulse/` | Bundle estático compilado (`index.html`, `assets/`, `data/public.json`). Cero archivos `.py`, `.env` o datos privados. |
| `.github/workflows/pulse.yml` | Pipeline CI/CD ejecutado en cada `push` a `content/**` y mediante `schedule` diario para mantener `public.json` sincronizado. |
| `specs/apps/pulse/design.md` | Sistema de diseño UX/UI, tokens CSS, *Signature Wow Moment* y estados de interfaz (`04-ux-ui`). |
| `ops/pulse/kit/build_pdf_guide.py` | Generador determinista de `packages/pulse/GUIA_EJECUTIVA_PULSE.pdf` mediante PyMuPDF (`fitz`). |
| `ops/pulse/release_18nov.py` | Script de gobernanza de embargo (`--verify-embargo`) y preparación/activación atómica para el lanzamiento del 18 de noviembre. |

### 2.2 Triaje y Asignación del Escuadrón Datalaria Helix (`ADR-018`)
- **Rúbrica aplicable:** [`specs/squad/triage-rubric.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad/triage-rubric.md)
- **Roles Principales en la Operación Crisol (Hito 6.3):**
  - **Dirección:** `01-orchestrator`, `02-product-analyst`, `03-architect`
  - **Construcción:** `04-ux-ui` (`design.md`, UI shell), `05-frontend` (`App.tsx`), `06-backend-data` (`migrate_notion.py`, openpyxl), `07-apis-integrations` (GA4/GSC, Supabase), `08-media-i18n` (i18n, paridad bilingüe, PDF), `09-monetization` (pricing 19€, Lemon Squeezy, PLG)
  - **Garantía (Con Veto — `INV-HELIX-1`):** `10-security-privacy` (`TRG-SEC`), `11-qa-verifier` (`TRG-QA`)
  - **Entrega:** `12-release-devops` (empaquetado ZIP en 3 carpetas, embargo 18 nov, checkpoints)

---

## 3. Contratos de Datos y Modelo de Columnas (Hitos 5.0 y 5.1)

### 3.1 Entidad Unificada: `ContentAsset` (Pydantic v2 / JSON Schema)
Cada fila o tarjeta representa un **activo único bilingüe** (`post`, `app` o `kit`), emparejando automáticamente las versiones en español e inglés mediante su `translationKey` (para posts) o `slug` (para apps y kits).

| Campo | Tipo | Origen | En `public.json` | Equivalente Notion |
| :--- | :--- | :--- | :-: | :--- |
| `id` | `str` | Automático (`translationKey` o `slug`) | ✅ | *(No existía — mezclaba ES/EN)* |
| `asset_type` | `Literal["post", "app", "kit"]` | Automático (según directorio/fuente) | ✅ | *(No existía)* |
| `status` | `Literal["idea", "draft", "review", "scheduled", "published"]` | Automático (`draft`, `date` vs hoy) o `ops.status` / `backlog.yaml` | ✅ | `Status` |
| `visibility` | `Literal["public", "private"]` | Manual en `backlog.yaml` o `ops.visibility` (por defecto `public` en publicados) | Solo `"public"` | *(No existía)* |
| `title_es` / `title_en` | `str \| None` | Automático (front matter `title` / YAML) | ✅ | `Title` |
| `url_es` / `url_en` | `str \| None` | Automático (ruta canónica Hugo) | ✅ | `Link` |
| `publish_date` | `date \| None` | Automático (front matter `date` / `release_date`) | ✅ | `Publish Date` |
| `last_modified_es` / `en` | `datetime \| None` | Automático (`git log -1 --format=%cI` por archivo) | ✅ | `Last Updated` *(estaba vacío)* |
| `language_parity` | `Literal["complete", "missing_en", "missing_es", "outdated_en", "outdated_es"]` | Automático (existencia de par + comparación de `last_modified`) | ✅ | *(No existía)* |
| `category` | `str` | Automático (`category` o primera de `categories`) | ✅ | `Category` |
| `tags` | `list[str]` | Automático (front matter `tags`) | ✅ | `Tags` |
| `series` | `str \| None` | Automático (`series` o prefijo de slug `app-lifeops_part*`, `obs_parte*`) | ✅ | *(No existía)* |
| `brief_es` / `brief_en` | `str` | Automático (`description` o `summary`; o `brief` en `backlog.yaml`) | ✅ | `Content Brief` |
| `word_count_es` / `en` | `int` | Automático (conteo léxico real del cuerpo Markdown sin bloques de código/HTML) | ✅ | `Word Count` *(era manual)* |
| `reading_time_min` | `int` | Automático (`ceil(word_count / 200)`) | ✅ | *(No existía)* |
| `related_app` | `str \| None` | Automático (detección de shortcode `{{< app-ref slug="..." >}}`) | ✅ | *(No existía)* |
| `related_kit` | `str \| None` | Automático (detección de enlaces a `/recursos/` o checkout Lemon Squeezy) | ✅ | *(No existía)* |
| `seo_audit` | `SeoAudit` | Automático (`score_0_100` + flags: longitud de título, meta description, imagen de portada, enlaces internos, tags) | ✅ | `SEO Score` *(estaba vacío)* |
| `freshness_status` | `Literal["fresh", "review_soon", "stale"]` | Automático (según días desde `last_modified` frente a umbral de caducidad, por defecto 180/365 días) | ✅ | *(No existía)* |
| `owner` | `str` | Manual opcional (`ops.owner`, por defecto `"Daniel Alaez"`) | ✅ | `Author` |
| `campaign` | `str \| None` | Manual opcional (`ops.campaign` o `backlog.yaml`) | ✅ | `Related Campaign` |
| `social_channels` | `list[str]` | Manual/Autopilot (`ops.social` — ej. `["linkedin", "x"]`) | ✅ | `Social Networks` |
| `metrics_relative` | `RelativeMetrics \| None` | Automático (`publish_public.py` a partir de GA4 + GSC) | ✅ | `Performance Notes` |
| `metrics_absolute` | `AbsoluteMetrics \| None` | Automático (`sync_metrics.py`: visitas, usuarios, tiempo, impresiones, clics, CTR, posición media) | ❌ **(Prohibido en `public.json`)** | *(No existía)* |
| `version` | `str \| None` | Automático (`current_version`, versión de release o kit) | ✅ | *(No existía)* |
| `release_type` | `Literal["article", "initial_launch", "version_upgrade", "kit_launch", "kit_edition"] \| None` | Automático (clasificación canónica del evento de publicación) | ✅ | *(No existía)* |
| `parent_asset_id` | `str \| None` | Automático (ID del activo raíz en version upgrades o kit editions) | ✅ | *(No existía)* |
| `editorial_post_slug` | `str \| None` | Automático (slug del artículo del blog que acompaña la release) | ✅ | *(No existía)* |

> **Columnas eliminadas respecto a Notion:** `Related SEO Strategy` (100% vacía y redundante con `seo_audit` + `campaign`).

---

## 4. El Músculo Matemático e Invariantes de Dominio

> **Regla SDD (Constitución Art. 1.3):** Todas las métricas de paridad, auditoría SEO y relativización de tráfico se calculan mediante funciones deterministas en Python cubiertas por `pytest`.

### 4.1 Fórmulas y Reglas Deterministas
1. **Estado del Activo (`status`):**
   - Si proviene exclusivamente de `backlog.yaml`: usa el estado declarado (`idea`, `draft`, `review`, `scheduled`).
   - Si existe fichero en `content/`:
     - Si `ops.status` está definido en front matter → prevalece `ops.status`.
     - Si `draft: true` → `"draft"`.
     - Si `draft: false` y `date > CURRENT_DATE` → `"scheduled"`.
     - Si `draft: false` y `date <= CURRENT_DATE` → `"published"`.
2. **Paridad Bilingüe (`language_parity`):**
   - `"missing_en"` si existe versión ES pero no EN; `"missing_es"` si existe EN pero no ES.
   - Si existen ambas y `(last_modified_es - last_modified_en) > 7 días` → `"outdated_en"`.
   - Si `(last_modified_en - last_modified_es) > 7 días` → `"outdated_es"`.
   - En caso contrario → `"complete"`.
3. **Puntuación de Salud SEO (`seo_audit.score_0_100`):**
   - Suma ponderada de 5 checks deterministas (20 puntos cada uno):
     1. `title_ok`: longitud entre 35 y 75 caracteres.
     2. `description_ok`: presencia de `description` o `summary` entre 80 y 180 caracteres.
     3. `parity_ok`: `language_parity == "complete"`.
     4. `taxonomy_ok`: al menos 1 categoría y $\ge 3$ `tags`.
     5. `internal_links_ok`: cuerpo con $\ge 1$ enlace interno o shortcode `app-ref`.
4. **Relativización de Métricas para el Sandbox Público (`RelativeMetrics`):**
   - Sea $V_i$ el total de páginas vistas (ES + EN) del activo $i$ en los últimos 30 días, y $\tilde{V}$ la mediana de los activos publicados con $V > 0$:
     $$\text{index\_100}_i = \text{round}\left( \frac{V_i}{\max(\tilde{V}, 1)} \times 100 \right)$$
   - `rank_pct`: percentil de $V_i$ dentro del conjunto de activos publicados ($0..100$).
   - `trend_30d_pct`: variación porcentual respecto a la ventana previa de 30 días (`60daysAgo..31daysAgo`), acotada en `[-100%, +500%]` (si el periodo previo fue $0$ y el actual $>0$, devuelve $+100\%$).
   - `gsc_opportunity`: booleano `True` cuando el activo está en el cuartil superior de impresiones de Search Console (con mínimo `>= 30` impresiones) y (`4.0 <= gsc_avg_position <= 20.0` o `gsc_ctr_pct < 2.5%`), usando engagement como fallback únicamente si no existen impresiones GSC.
5. **Desglose Bilingüe ES/EN, Agregación URL y Posición Ponderada (`INV-PULSE-11`):**
   - Toda URL de Search Console se normaliza vía `urlsplit(url).path.rstrip("/")` (home a `"/"`), descartando query strings (`?utm_*`) y fragmentos (`#`). Las variantes colisionadas suman `clicks` e `impressions` y calculan la posición media **ponderada por impresiones** ($\sum (pos_i \cdot impr_i) / \sum impr_i$).
   - `AbsoluteMetrics` almacena tanto totales agregados como desglose `*_es_30d` / `*_en_30d` y top 5 consultas (`gsc_top_queries: List[GscQueryMetric]`).
   - Las consultas completas `["page", "query"]` (máx. 10.000 filas) se persisten exclusivamente en `data/pulse/private/gsc_queries.json`, y `monthly_metrics.json` se enriquece con `gsc_clicks` y `gsc_impressions` mensuales.
6. **Telemetría Omnicanal y Embudo de Audiencia Coste `0 €` (`ADR-033`, `INV-PULSE-12`):**
   - **Normalización de Canales GA4:** `linkedin` (`utm_source=linkedin` $\cup$ `linkedin.com`, `lnkd.in`, `com.linkedin.android`), `x` (`utm_source=x` $\cup$ `t.co`, `x.com`, `twitter.com`), `devto` (`utm_source=devto` $\cup$ `dev.to`), `coderlegion` (`utm_source=coderlegion` $\cup$ `coderlegion.com`), `newsletter` (`utm_source=newsletter` $\cup$ `brevo`), `google_organic` (`google / organic`), `direct` (`(direct) / (none)`).
   - **Tasa de Traspaso (*Pull-Through Rate*, PTR):** Para todo activo con vistas/impresiones nativas $> 0$ en Dev.to, CoderLegion o LinkedIn Empresa:
     $$\text{PTR}_{\text{canal}} = \text{round}\left(\frac{\text{Sesiones GA4 atribuidas al canal}}{\max(\text{Vistas o Impresiones nativas}, 1)} \times 100,\ 2\right)$$
   - **Reglas Deterministas de Crecimiento (`impact_analyzer.py`):**
     1. *Fuga de Traspaso:* Dev.to o CoderLegion $\ge 300$ vistas nativas y $\text{PTR} < 2.0\%$.
     2. *Ganador Oculto por Canal:* Canal social con `avg_engagement_sec >= 45` o conversiones (`join_waitlist_helix` / clic Kit) pero $< 30$ sesiones → proponer ola de reciclaje `+21d`.
     3. *Escudo Anti-Canibalización Canónica:* Activo sindicado con $\ge 500$ vistas nativas y `gsc_impressions_30d == 0` tras $> 21$ días → auditar `canonical_url` / ventana de Ola 3.
     4. *Alerta de Dark Social:* Incremento $> 50\%$ en `(direct) / (none)` en las 48h posteriores a un despacho de `dispatch_queue.yaml` sin incremento correlativo en el canal UTM.
     5. *Editorial ROI Score v2:* Pondera demanda SEO, fit de monetización, sinergia ecosistema y señal de tracción social validada.

### 4.2 Invariantes de Seguridad y Dominio
- **INV-PULSE-1 (Cero Fuga de Ideas Privadas):** Ningún registro con `visibility == "private"` puede aparecer en `static/apps/pulse/data/public.json`.
- **INV-PULSE-2 (Cero Fuga de Métricas Absolutas):** El archivo `static/apps/pulse/data/public.json` jamás debe contener claves de conteos absolutos (`views`, `users`, `clicks`, `impressions`, `revenue`, `gsc_top_queries`).
- **INV-PULSE-3 (Emparejamiento Bilingüe Exacto):** Todo par de artículos en `content/es/posts/<slug>` y `content/en/posts/<slug>` que comparta `translationKey` (o nombre de carpeta) debe consolidarse en un único `ContentAsset` sin duplicar filas.
- **INV-PULSE-4 (Firewall `static/` — Constitución Art. 2):** `static/apps/pulse/` solo puede contener HTML, JS, CSS, imágenes y `data/public.json`. Cero archivos `.py`, `.yaml`, `.xlsx` o `.env`.
- **INV-PULSE-5 (Compatibilidad Universal del Excel del Kit):** El libro `Pulse_Content_Ops.xlsx` debe generarse usando fórmulas compatibles con Excel 2016/2019/365 y Google Sheets (`COUNTIFS`, `SUMIFS`, `INDEX/MATCH`), sin depender de funciones exclusivas de insiders para garantizar que cualquier comprador B2B pueda abrirlo sin errores `#NAME?`.
- **INV-PULSE-6 (Determinismo y Privacidad del Motor de Impacto SEO/GA4):** `ops/pulse/impact_analyzer.py` cruza métricas privadas (`metrics.json`, `monthly_metrics.json`, `gsc_queries.json`, `index.json`) y exporta `data/pulse/private/impact_report.json` con `visibility: "private"`. Queda terminantemente prohibido alojar `impact_report.json`, `gsc_queries.json` o métricas absolutas dentro de `static/`.
- **INV-PULSE-7 (Coherencia Cronológica de Lanzamientos de Apps):** Ninguna app en incubación o en desarrollo utiliza fechas de versiones internas `v0.x` (`releases` con `state: "internal"`) como fecha de estreno público. El activo raíz de toda app toma obligatoriamente `launch_date` como su `publish_date`, asegurando que no aparezcan hitos de desarrollo pasados en el calendario público antes de su fecha de lanzamiento oficial al mercado.
- **INV-PULSE-8 (Trazabilidad y Normalización de Kits/Suites):** Todo Kit, Suite y Mega Bundle en `data/pulse/kits.yaml` debe contar con `publish_date` no nulo, versión semántica normalizada (por defecto `v1.0.0`) y un estado normalizado exclusivamente entre `"published"` o `"scheduled"`. Ningún activo puede ser exportado al índice público con estado ambiguo (`"coming"` queda prohibido en `public.json`).
- **INV-PULSE-9 (Filtro Público de Embargos, Borradores y Ventana de Roadmap +35d / 5 semanas):** Ningún post en estado `draft: true` (`status == "draft"`), ninguna app en `status: incubating` (p. ej. `helix`), ningún post/kit/suite vinculado a un proyecto embargado (`helix-*`, `pack-sdd`, `suite-sdd`) ni ningún lanzamiento programado con `publish_date > today + 35 días` puede recibir `visibility == "public"`. Permanecen íntegros en `data/pulse/private/index.json` (y en Supabase `pulse.private_snapshot` bajo RLS exclusivo Admin) y quedan excluidos de `static/apps/pulse/data/public.json`.
- **INV-PULSE-11 (Resiliencia Desacoplada GA4/GSC, Posición Ponderada y Cero Fuga de Queries):** El fallback de preservación ante fallos de red o API es estrictamente independiente entre GA4 y GSC (un fallo parcial de GSC nunca sobrescribe a `0` datos previos de GSC cuando GA4 responde); toda agregación de posición media entre variantes URL o idiomas se pondera por impresiones; y `gsc_queries.json` / `gsc_top_queries` tienen prohibida su exportación a `static/`.
- **INV-PULSE-12 (Telemetría Omnicanal Coste `0 €`, LinkedIn Solo Empresa, Stand-by X Nativo y Firewall Privado — `ADR-033`):**
  1. **Coste `0 €` Estricto:** Prohibido invocar endpoints de pago (X API v2 *pay-per-use* queda en **stand-by**; la atribución de X opera exclusivamente vía UTMs gratuitos en `X Web Intent` leídos en GA4).
  2. **Alcance LinkedIn:** La monitorización nativa de LinkedIn cubre únicamente la **Página de Empresa (`LINKEDIN_COMPANY_ID`)** vía API oficial gratuita (`organizationalEntityShareStatistics` / `followerStatistics`) y/o importación oficial `.xlsx` (`openpyxl`), quedando **terminantemente prohibido** cualquier scraping con cookies de sesión (`li_at`).
  3. **Degradación Desacoplada por Fuente:** Cada conector (`ga4_acquisition`, `gsc`, `devto`, `coderlegion`, `linkedin_company`) mantiene su propio snapshot y timestamp `last_synced_at`; el fallo o ausencia de credenciales de una fuente jamás sobrescribe a `0` el último snapshot válido ni bloquea el workflow.
  4. **Cero Fuga a `static/`:** `channel_metrics.json`, `social_metrics.json`, `distribution_ledger.json` y `imports/linkedin/` residen exclusivamente en `data/pulse/private/` (y `pulse.private_snapshot` bajo RLS Admin), prohibiendo su exportación a `static/apps/pulse/data/public.json`.
- **INV-PULSE-13 (Privacidad Financiera Máxima, Cero PII y Estado Ejecutivo Compartido — `ADR-034`, Hito 9.2):**
  1. **Cero PII en Memoria y Disco:** `ops/pulse/sync_revenue.py` descarta inmediatamente cualquier email, nombre, IP, dirección postal o identificador personal de comprador procedente de **Lemon Squeezy** o **Brevo** antes de construir los modelos Pydantic (`RevenueMetricsReport`, `LemonSqueezySummary`, `BrevoAudienceSummary`). Solo se persisten agregados anónimos (ingresos netos en `€`, pedidos, AOV, abandonos de checkout, desglose por producto/idioma/país/mes y conteos agregados de listas/campañas).
  2. **Aislamiento Total de Git y `/static/`:** Los ficheros `data/pulse/private/revenue_metrics.json`, `data/pulse/private/executive_state.json` y `data/pulse/private/REVENUE_REPORT.md` están explícitamente excluidos en `.gitignore`, prohibiéndose su commit en Git y su exportación a `static/apps/pulse/data/public.json` (`INV-PULSE-2`).
  3. **Sincronización Exclusiva RLS Admin:** Los agregados anónimos (`revenue_intelligence`) viajan únicamente hacia `pulse.private_snapshot` en Supabase (`sync_admin_snapshot.py`) bajo RLS exclusivo de Administrador. La vista pública *"Ingresos & Funnel"* de la SPA (`!isAdmin`) muestra exclusivamente un **Sandbox educativo sintético**.
  4. **Degradación Elegante (`INV-PULSE-11`):** Si faltan `LEMON_SQUEEZY_API_KEY`, `LEMON_SQUEEZY_STORE_ID` o `BREVO_API_KEY`, el conector emite `[INFO]`, marca la fuente como `"unavailable"` sin romper CI ni sobrescribir datos de la otra fuente.
- **INV-PULSE-14 (Cimiento GEO Técnico `llms.txt` / `llms-full.txt` — `ADR-036`, Hito 9.5c):**
  1. **Verticales y Tamaño Acotado:** `ops/pulse/build_llms_txt.py` genera `static/llms.txt` (`< 12 KB`) y `static/llms-full.txt` incluyendo exclusivamente activos publicados de `executive_b2b` y `ai_systems` (más mención secundaria breve a `open_lab`).
  2. **Embargo Estricto (`INV-AUTO-6`):** Excluye cualquier app, kit, suite o post con `status` en (`incubating`, `coming`, `draft`, `scheduled`, `idea`, `review`), `visibility != "public"` o cuya `publish_date`/`launch_date` sea posterior a la fecha de generación (`pack-obs` pre-9 Dic, `reading` pre-17 Dic, `helix`/`pack-sdd` pre-19 Ene).
  3. **Cero PII ni Métricas Privadas (`INV-PULSE-2`/`13`):** Prohibido incluir métricas absolutas (GA4/GSC/ingresos), emails o datos privados.

#### 4.2.1 Guía Operativa de LinkedIn Página de Empresa en Modo Dual (Hito 7.13)
Para alimentar las métricas nativas de LinkedIn Página de Empresa a coste `0 €`, se establecen dos carriles deterministas con prioridad `API fresca > export .xlsx más reciente > snapshot previo`:

- **Carril A — API Oficial Gratuita (Community Management API - Development Tier):**
  1. **Paso 1 (Crear / Asociar App):** En [LinkedIn Developer Portal](https://developer.linkedin.com), crear o seleccionar la app y vincularla a la Página de Empresa de Datalaria (`LINKEDIN_COMPANY_ID`) en la pestaña *Settings*.
  2. **Paso 2 (Solicitar Producto y Permisos OAuth):** En la pestaña *Products*, solicitar el producto gratuito **Community Management API**. Autorizar permisos `r_organization_social` / `rw_organization_admin` para generar `LINKEDIN_ACCESS_TOKEN` y `LINKEDIN_REFRESH_TOKEN`. Pulse ejecuta auto-refresh de tokens en cada ejecución periódica. Si la API está en revisión o devuelve `HTTP 403/401`, el sistema conmuta automáticamente al Carril B sin error.
- **Carril B — Importación Manual Oficial `.xlsx` (`openpyxl`):**
  3. **Paso 3 (Exportar desde LinkedIn):** Desde el panel de administración de LinkedIn, acceder a **Análisis > Contenido** (o *Updates*), seleccionar el rango deseado y pulsar **Exportar (.xlsx)**. Opcionalmente exportar también **Análisis > Seguidores**.
  4. **Paso 4 (Depositar y Sincronizar):** Depositar el archivo `.xlsx` (en inglés o español) en `data/pulse/private/imports/linkedin/` y ejecutar `python -m ops.pulse.sync_social_metrics`. El parser determinista extrae automáticamente impresiones, clics, CTR, reacciones, comentarios, compartidos y seguidores, fusionándolos en `social_metrics.json`.


### 4.3 Non-Goals y Límites (`SPEC-APP-PULSE v1.5.0`)
- ❌ No contratar APIs de pago ni SaaS externos de analítica social (X API v2 créditos prepago queda en stand-by).
- ❌ No monitorizar perfiles personales de LinkedIn ni emplear técnicas de scraping no oficiales.
- ❌ No exponer cifras absolutas sociales, `external_id` ni desgloses privados en `static/apps/pulse/data/public.json`.

---

### 4.4 Arquitectura Pro Cloud (Supabase pulse Schema — Hito 5.8 / ADR-015)

Para superar la limitación de almacenamiento exclusivamente en localStorage y dotar a la plataforma de sincronización bidireccional instantánea entre la Web (datalaria.com/apps/pulse/) y Localhost (http://localhost:1313/apps/pulse/), se formaliza la extensión **Pulse Pro Cloud**:

1. **Unificación en el Cluster Supabase (datalaria-core — Constitución Art. 4):**
   - Nuevo esquema dedicado: CREATE SCHEMA IF NOT EXISTS pulse;
2. **Tablas del Esquema pulse:**
   - **pulse.ideas:**
     - id UUID PRIMARY KEY DEFAULT gen_random_uuid()
     - user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE
     - 	itle TEXT NOT NULL
     - 
otes TEXT DEFAULT ''
     - category TEXT DEFAULT 'General'
     - 	ags TEXT[] DEFAULT '{}'
     - status TEXT DEFAULT 'idea' CHECK (status IN ('idea', 'draft', 'review', 'scheduled', 'published'))
     - 	arget_date DATE
     - created_at TIMESTAMPTZ DEFAULT NOW()
     - updated_at TIMESTAMPTZ DEFAULT NOW()
   - **pulse.content_schedule:** Reprogramaciones y excepciones manuales del calendario editorial.
   - **pulse.private_snapshot:** (`id TEXT PRIMARY KEY DEFAULT 'master'`, `payload JSONB NOT NULL`, `updated_at TIMESTAMPTZ DEFAULT NOW()`) — Snapshot maestro completo (`index.json` + `metrics_relative`, excluyendo `metrics_absolute`) sincronizado por `ops/pulse/sync_admin_snapshot.py` vía `service_role`.
3. **Seguridad y RLS (Row-Level Security):**
   - `ALTER TABLE pulse.ideas ENABLE ROW LEVEL SECURITY;`
   - Política estricta: `CREATE POLICY user_ideas_isolation ON pulse.ideas FOR ALL USING (auth.uid() = user_id);`
   - `ALTER TABLE pulse.private_snapshot ENABLE ROW LEVEL SECURITY;`
   - Política exclusiva Admin: `FOR SELECT TO authenticated USING ((auth.jwt() ->> 'email') IN ('dalaez1@gmail.com', 'datalaria@gmail.com'));` (cero acceso `anon` ni a clientes/demo).
   - **Invariante `INV-PULSE-10` (Cero Credenciales Hardcoded en Cliente o Scripts):** Está estrictamente prohibido incrustar contraseñas literales en código frontend (`apps/pulse/web/src/`), bundles compilados (`static/apps/pulse/`) o scripts versionados (`ops/pulse/seed_demo.py`). El modo Demo interactivo (`?demo=true` o botón 1-Clic) opera en **Sandbox Ejecutivo Local (`DEMO_SYNTHETIC_ASSETS` + `localStorage`)** sin contraseña compartida en JS; y `ops/pulse/seed_demo.py` exige `PULSE_DEMO_PASSWORD` por variable de entorno (Constitución Art. 4.3).
   - Permite a cualquier usuario visitante registrarse con su propia cuenta para gestionar su backlog en la nube sin interferir en los datos de otros usuarios ni en el repositorio maestro de Datalaria.
4. **Sincronización Bidireccional Web ↔ Localhost:**
   - La SPA React conecta con Supabase Auth.
   - En modo no autenticado: opera como Sandbox estático (public.json + localStorage).
   - En modo autenticado: sincroniza ideas y cambios de estado directamente contra la base de datos Supabase en tiempo real.

---

## 5. Requisitos No Funcionales (Seguridad, i18n, UI y Kit)
- **Internacionalización (i18n — Constitución Art. 5.1):** Diccionario único `es`/`en` en `apps/pulse/web/src/i18n/` con detección automática por `?lang=es|en`, `localStorage` o idioma del navegador.
- **Diseño y Vistas de la SPA (`apps/pulse/web/`):**
  1. **Vista Tabla Ejecutiva:** Ordenación multi-columna, búsqueda instantánea, filtros por tipo (`post`/`app`/`kit`), estado, categoría, paridad bilingüe y oportunidad SEO.
  2. **Vista Kanban por Estado:** Columnas `Idea` · `Draft` · `In Review` · `Scheduled` · `Published` con tarjetas que muestran insignias de idioma (`ES`/`EN`), serie, score SEO e índice de tráfico relativo.
  3. **Vista Calendario Editorial:** Navegación mensual/trimestral por `publish_date` diferenciando visualmente posts publicados, programados, lanzamientos de Apps y Kits.
  4. **Panel de Salud y ROI de Contenido:** Resumen de KPIs (cadencia mensual, % de paridad bilingüe, cola de refresco de contenidos antiguos y oportunidades de CTR en Search Console).
  5. **Modo "Prueba con tu CSV de Notion" (Client-Side Sandbox):** Botón que permite al visitante arrastrar su propio `.csv` exportado de Notion en el navegador (sin subirlo a ningún servidor) para poblar instantáneamente las 4 vistas y previsualizar lo que obtendrá con el Kit.
- **Variables de Entorno Opcionales (`ops/pulse/`):**
  - `GA4_PROPERTY_ID` y `GOOGLE_APPLICATION_CREDENTIALS` (JSON de Service Account en GitHub Secrets / `.env` local).
  - `GSC_SITE_URL` (ej. `sc-domain:datalaria.com`).
  - *Graceful Degradation:* Si las credenciales de GA4/GSC no están presentes en un entorno local de test, `sync_metrics.py` reutiliza el último snapshot o genera métricas relativas neutras sin romper el build.

---

## 6. Criterios de Aceptación y Comandos de Verificación (Verification Gates)

Para dar por completado cada hito de la Fase 5, deben superarse con código `0` los siguientes comandos:

1. **Verificación del Motor Python e Invariantes (`ops/pulse/`):**
   ```powershell
   pytest ops/pulse/tests -v
   ```
2. **Generación del Índice, Métricas Relativas y Kit Excel:**
   ```powershell
   python ops/pulse/build_index.py
   python ops/pulse/publish_public.py
   python ops/pulse/kit/build_pulse_kit.py
   ```
3. **Linting y Build del Frontend (`apps/pulse/web/`):**
   ```powershell
   cd apps/pulse/web; npm run lint; npm run build:portal
   ```
4. **Integración y Firewall del Portal Hugo:**
   ```powershell
   hugo --gc --minify
   ```
   - [ ] `static/apps/pulse/data/public.json` existe, es válido según `PublicPulseDataset` y supera los tests `INV-PULSE-1` y `INV-PULSE-2`.
   - [ ] Cero archivos `.py`, `.env`, `.sql` o `.xlsx` dentro de `static/apps/pulse/`.
   - [ ] El archivo `packages/pulse/Pulse_Content_Ops.xlsx` se genera sin errores y contiene las hojas `Instrucciones`, `Activos`, `Kanban`, `Calendario`, `Paridad_SEO`, `Metricas` y `Dashboard`.

---

## 7. Ficha Pública y Respaldo Editorial (Hito 5.7)

- **Fichero de datos:** `data/apps/pulse.yaml`
- **Tier:** `b2b` · **Status:** `incubating` (pasará a `live` en el Hito 5.7 al publicar la serie de artículos, cumpliendo el Art. 7 de la Constitución).
- **Serie de 5 artículos planificada (ES y EN):**
  1. `pulse-parte1-adios-notion-content-ops` — *Adiós Notion: presentamos Datalaria Pulse, la gestión editorial que se escribe sola desde Git*
  2. `pulse-parte2-indexador-pydantic-paridad-ci` — *Del front matter al índice: Pydantic, paridad ES/EN y automatización con GitHub Actions*
  3. `pulse-parte3-tablero-react-tabla-kanban-calendario` — *Tabla, Kanban y Calendario en React sobre un índice estático*
  4. `pulse-parte4-ga4-search-console-automatico` — *Cómo conectar Google Analytics 4 y Search Console para medir el ROI de cada Post, App y Kit*
  5. `pulse-parte5-kit-excel-migracion-notion-equipos` — *Gestión editorial para equipos de documentación, SEO y marketing: de Notion a Excel en 5 minutos*
     - **Apartado Especial al Cierre (Visión Pro & Fábrica Autónoma con IA):** Sección dedicada a exponer la automatización del ciclo de vida editorial completo con agentes de IA (Idea ➔ Generación asistida de Draft ➔ Review con Quality Gate determinista ➔ Programación inteligente por huecos de cadencia ➔ Publicación automática con CI/CD sin intervención manual), orientado como servicio de consultoría avanzada, despliegue en entornos corporativos o futura suscripción Pulse Pro/Enterprise, con llamada a la acción (CTA) directa para contactar y profundizar en implementaciones a medida.

---

## 8. Historial Evolutivo (Changelog SemVer)

| Versión | Fecha | Tipo | Cambios | Commit(s) |
| :--- | :--- | :--- | :--- | :--- |
| `v0.1.0` | 2026-10-28 | 📐 Spec | Aprobación de la especificación técnica SDD (`SPEC-APP-PULSE`), modelo unificado de activos (`post`/`app`/`kit`), privacidad por métricas relativas y diseño del Kit Excel + importador de Notion (Hitos 5.0 y 5.1). | *Completado* |
| `v0.2.0` | 2026-10-29 | ⚡ Pro Cloud | Arquitectura Pro Cloud sobre Supabase cluster datalaria-core (esquema pulse, RLS estricto auth.uid() = user_id, Auth en React SPA, sincronización bidireccional Web ↔ Localhost, usuario demo confirmado y suite pytest 18/18 verde — Hito 5.7 / ADR-015). | *Completado* |
| `v0.3.0` | 2026-11-03 | 🛡️ Operación Crisol | Auditoría integral del escuadrón Datalaria Helix (Hito 6.3): `design.md`, re-empaquetado del Kit en 3 carpetas numeradas, exportador Excel directo `.xlsx` en `migrate_notion.py`, Guía Ejecutiva PDF (`GUIA_EJECUTIVA_PULSE.pdf`), dataset de muestra `sample_notion_export.csv`, conectores duales Power Query M, evolución UX/PLG en React SPA (diagnóstico de Notion en 1 clic, enlace `← Datalaria`, avance rápido Kanban y URLs dinámicas del Kit), script de gobernanza de embargo `release_18nov.py` y suite de 20 tests pytest. | *Completado* |
| `v0.4.0` | 2026-11-08 | 📈 Impact Analyzer | Construcción del analizador de impacto SEO/GA4 (`ops/pulse/impact_analyzer.py`), contratos Pydantic v2 (`PulseImpactReport`, `QuickWinItem`, `MonetizationOrphanItem`), detección de 12 Quick Wins de CTR/SERP, 15 Huérfanos de Monetización, fórmula `Editorial ROI Score`, invariante `INV-PULSE-6` y primera auditoría estratégica en `specs/audit/IMPACT_REPORT.md` (Hito 7.2 / ADR-020). | *Completado* |
| `v1.0.0-rc1` | 2026-11-14 | 💎 Dual Kit & UX | Hitos P-LAUNCH-3B y P-LAUNCH-3C: Kit Comercial Dual completo (ES/EN) en `Datalaria_Pulse_Kit.zip` (38 archivos, 804 KB). Excel automatizado con cero duplicación (vínculos dinámicos Activos ↔ Métricas ↔ Kanban ↔ Dashboard), tablas nativas `TableStyleMedium2`, `freeze_panes`, 6 pestañas codificadas por color (Azul `0284C7`, Esmeralda `059669`, Ámbar `D97706`), Guías Ejecutivas PDF de 5 páginas exactas TrueType sin desbordamientos (`GUIA_EJECUTIVA_PULSE_ES.pdf` y `PULSE_EXECUTIVE_GUIDE_EN.pdf`), aislamiento estricto de tracker privado y suite pytest 104/104 verde. | *Completado* |
| `v1.0.0` | 2026-11-18 | 🚀 Release Oficial | Lanzamiento oficial de Datalaria Pulse v1.0.0 (Hitos P-LAUNCH-1 a P-LAUNCH-5): Ficha técnica enriquecida con deep-linking, Vitrina y App Web v1.0.0, 10 artículos de la serie con fechas Opción A y enlaces cronológicos anti-404, Kit comercial B2B Dual ES/EN, conectores Power Query M bilingües y script de activación atómica `release_18nov.py`. | `ec375859` |
| `v1.0.1` | 2026-11-18 | 🛡️ Seguridad (`INV-PULSE-10`) | Remediación de alerta GitGuardian (`Company Email Password`): eliminación de contraseña literal Demo en `apps/pulse/web/src/lib/supabase.ts`, bundle estático y `ops/pulse/seed_demo.py`, migrando el modo Demo 1-Clic a Sandbox local (`localStorage` + `DEMO_SYNTHETIC_ASSETS`) e inyección vía `PULSE_DEMO_PASSWORD` (Hito `P-LAUNCH-5C-SEC`). | *Completado* |
| `v1.4.0` | 2026-11-21 | 📈 GSC Full Telemetry | Hito 7.7: extracción paginada de Google Search Console (`["page"]`, `["page", "query"]`, `["date"]`), auto-detección de propiedad `sites().list()`, normalización URL segura con posición ponderada por impresiones, desglose bilingüe ES/EN + ventana GA4 60d (`trend_30d_pct` real), fallback desacoplado GA4 vs. GSC (`INV-PULSE-11`), detección de canibalización en `impact_analyzer.py` y actualización de `pulse.yml`. | *Completado* |
| `v1.5.0` | 2026-11-23 | 🌐 Omnichannel Spec & Release | Hitos 7.10–7.14 (`ADR-033`, `INV-PULSE-12`): especificación y entrega completa de Telemetría Omnicanal Coste `0 €` — UTMs LinkedIn/X, GA4 Acquisition + KeyEvents, Distribution Ledger, conectores gratuitos Dev.to/CoderLegion/LinkedIn Página de Empresa (dual API + `.xlsx`), stand-by explícito X nativo, `Editorial ROI Score v2`, `omnichannel_intelligence` bajo Supabase RLS Admin y panel bilingüe *"Canales & Audiencia"* con Sandbox sintético público. | *Completado* |
| `v1.6.0` | 2026-11-24 | 💰 Revenue & Funnel (`INV-PULSE-13`) | Hito 9.2 (`ADR-034`, `INV-PULSE-13`): módulo privado `ops/pulse/sync_revenue.py` conectando APIs gratuitas de Lemon Squeezy y Brevo sin PII, generación de `revenue_metrics.json`, `executive_state.json` y `REVENUE_REPORT.md` en `.gitignore`, bloque `revenue_intelligence` en `pulse.private_snapshot` (RLS Admin) y pestaña bilingüe *"Ingresos & Funnel"* con Sandbox educativo público en `apps/pulse/web/`. | *Completado (Hito 9.2)* |
| `v1.6.1` | 2026-11-29 | 🤖 Cimiento GEO (`INV-PULSE-14`) | Hito 9.5c (`ADR-036`, `INV-PULSE-14`): generador determinista `ops/pulse/build_llms_txt.py` (`static/llms.txt < 12 KB` y `static/llms-full.txt` bajo `INV-AUTO-6` y cero PII), integración en `.github/workflows/pulse.yml` y suite offline `ops/pulse/tests/test_llms_txt.py`. | *Completado (Hito 9.5c ✅)* |
