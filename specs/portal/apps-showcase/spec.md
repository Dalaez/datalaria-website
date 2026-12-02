# Especificación Técnica SDD: Sistema de Fichas de Apps (`apps-showcase`)

> **ID de Especificación:** `SPEC-PORTAL-APPS-SHOWCASE`  
> **Versión:** `1.1.0`  
> **Estado:** `APROBADO & EN PRODUCCIÓN` (Actualizado en Hito 9.4 — 2026-11-24)  
> **Ámbito:** Portal Hugo (`content/`, `layouts/`, `data/`, `assets/css/extended/apps-showcase.css`)  
> **Normativa:** [specs/_constitution.md](../../_constitution.md) (Artículos 7, 8 y 10), [specs/_brand.md](../../_brand.md) y [specs/DECISIONS.md](../../DECISIONS.md) (ADR-007, ADR-018, ADR-034)

---

## 1. Objetivo

Convertir la sección **Apps** del portal en un escaparate de producto profesional, mantenible y alineado con la **Arquitectura de Marca en 3 Verticales (`specs/_brand.md`)**:

1. **Una ficha dedicada por App** (`/es/apps/<slug>/` y `/en/apps/<slug>/`) con objetivos, especificaciones de diseño, tecnologías, enlaces a posts e **historial evolutivo de versiones**.
2. **Un listado `/apps/` con tarjetas visuales**, agrupado por las 3 verticales de marca canónicas en orden de precedencia C-Level:
   - **1.° Datalaria Executive B2B (`#vertical-executive-b2b`)**
   - **2.° Datalaria AI Systems (`#vertical-ai-systems`)**
   - **3.° Datalaria Open Lab (`#vertical-open-lab`)**
3. **Los posts de referencia enlazan a la ficha** mediante `app-ref` para que el lector siga la evolución de la App.
4. **Fuente única data-driven:** Todo emana de `data/apps/<slug>.yaml`. Cero versiones obsoletas hardcoded en plantillas HTML (Constitución Art. 8.2).
5. **Cero rotura SEO (`INV-TAX-1`):** Anclas invisibles de compatibilidad (`#tier-b2b`, `#tier-flagship`, `#tier-lab`) conservadas.

### No-objetivos
- No se modifica el código de ninguna App (las Apps siguen sirviéndose desde `static/apps/<slug>/` o su proxy).
- No se cambian las URLs de las Apps (`/apps/lifeops/`, `/games/snake/`, etc.).
- No se exponen aplicaciones con `status: incubating` (`helix`, `reading`) antes de su fecha de embargo.

---

## 2. Arquitectura de Información

```mermaid
flowchart LR
    LIST["/es/apps/ · /en/apps/\n(listado con tarjetas visuales)"] --> FICHA["/es/apps/lifeops/\n(ficha de la App)"]
    POSTS["Posts de la serie\n(app-lifeops_part1..5)"] --> FICHA
    FICHA --> APP["/apps/lifeops/\n(la App en vivo)"]
    FICHA --> DEMO["/apps/lifeops/#/?mock=true\n(demo)"]
    FICHA --> POSTS
    DATA[("data/apps/lifeops.yaml\nfuente única de metadatos")] --> LIST
    DATA --> FICHA
```

### 2.1 Separación de URLs (sin colisión)

| URL | Qué es | Origen |
| :--- | :--- | :--- |
| `/es/apps/` · `/en/apps/` | Listado de Apps | `content/{es,en}/apps/_index.md` + `layouts/apps/list.html` |
| `/es/apps/<slug>/` · `/en/apps/<slug>/` | Ficha de la App | `content/{es,en}/apps/<slug>/index.md` + `layouts/apps/single.html` |
| `/apps/<slug>/` (sin idioma) | La App ejecutable | `static/apps/<slug>/` o proxy en `static/_redirects` |

> Como `defaultContentLanguageInSubdir: true`, las páginas Hugo siempre llevan prefijo de idioma y **nunca colisionan** con `static/apps/<slug>/`.

---

## 3. Modelo de Datos — Fuente Única por App

**Fichero:** `data/apps/<slug>.yaml` (bilingüe, sin duplicar estructura por idioma).
La ficha y la tarjeta se renderizan **solo** desde este fichero; el `index.md` de cada idioma contiene únicamente front matter mínimo y, opcionalmente, texto libre adicional.

```yaml
# data/apps/lifeops.yaml — contrato (todos los campos marcados * son obligatorios)
slug: lifeops                       # * = nombre de carpeta en static/apps y content/*/apps
order: 10                           # * orden en el listado (menor = primero)
brand_vertical: open_lab            # * executive_b2b | ai_systems | open_lab (specs/_brand.md)
tier: flagship                      # * flagship | b2b | lab (mantenido por compatibilidad)
status: live                        # * live | beta | maintenance | frozen | incubating
icon: "🚀"                          #   fallback si no hay captura
cover: cover.png                    # * captura (en el page bundle content/<lang>/apps/<slug>/)
app_url: /apps/lifeops/             # * URL de la App en vivo
demo_url: /apps/lifeops/#/?mock=true  #   opcional (Dual-Mode)
source_spec: specs/apps/lifeops/spec.md  # * trazabilidad SDD (no se publica como enlace)
current_version: v3.2.0             # * debe coincidir con la última entrada "released" de releases (Fuente Única)
title:      { es: "LifeOps", en: "LifeOps" }                                   # *
tagline:    { es: "...", en: "..." }                                           # * 1 frase (tarjeta)
summary:    { es: "...", en: "..." }                                           # * 2-3 frases (ficha + SEO description)
objectives:                                                                    # * 3-6 items
  - { es: "...", en: "..." }
features:                                                                      #   lista de capacidades
  - { icon: "🏃", es: "...", en: "..." }
design:                                                                        # * especificaciones de diseño
  architecture: { es: "...", en: "..." }
  principles:   [ { es: "...", en: "..." } ]
  diagram: |                                                                   #   mermaid opcional
    flowchart LR ...
tech:                                                                          # * agrupado por capa
  - { layer: frontend, items: ["React 19", "Vite 8", "React Router 7"] }
  - { layer: backend,  items: ["FastAPI", "Pydantic v2"] }
  - { layer: data,     items: ["Supabase PostgreSQL (schema lifeops)"] }
  - { layer: infra,    items: ["Netlify", "Render"] }
posts:                                                                         # * ≥1 (Invariante App ⇔ Post)
  - { slug: app-lifeops_part1_arquitectura_backend, part: 1 }
related_products: []                                                           #   Lemon Squeezy (checkout_url + data-product-name)
releases:                                                                      # * historial evolutivo, más reciente primero
  - version: v1.0.0
    date: 2026-09-19
    state: released                 # released | planned
    type: release                   # release | feature | fix | security | infra | ux
    title:   { es: "...", en: "..." }
    changes: [ { es: "...", en: "..." } ]
```

### 3.1 Reglas de validación (build-time)
El layout **debe fallar el build** (`errorf`) si:
- Falta un campo obligatorio `*`.
- `current_version` no coincide con la primera entrada `state: released` de `releases`.
- Algún `posts[].slug` no resuelve a una página publicada en el idioma actual (`site.GetPage`).
- No existe `cover` en el page bundle.

> Esto convierte el Invariante `App ⇔ Post` (Constitución Art. 7) en una comprobación automática de `hugo --gc --minify`.

---

## 4. Ficha de App — `layouts/apps/single.html`

Secciones en este orden (todas generadas desde `data/apps/<slug>.yaml`):

| # | Sección | Contenido |
| :-: | :--- | :--- |
| 1 | **Hero** | Captura grande, título, tagline, badge de `status`, badge `current_version`, botones **Abrir App** · **Probar demo** (si `demo_url`) · **Leer la serie** (ancla a §6). |
| 2 | **Objetivos** | Lista `objectives`. |
| 3 | **Qué hace** | Grid `features`. |
| 4 | **Especificaciones de diseño** | `design.architecture`, `design.principles`, diagrama Mermaid (reutiliza el soporte Mermaid ya existente del portal). |
| 5 | **Tecnologías** | Chips agrupados por `layer`. |
| 6 | **Artículos de referencia** | Tarjetas de los `posts` (portada encuadrada con `object-fit: contain`, título, fecha) resueltas con `site.GetPage`. Si el post aún no existe o su fecha es posterior a hoy (`date > now`, incluso bajo `hugo -F`), se renderiza como tarjeta **"Próximamente" / "Coming Soon"** **sin enlace clicable**, con su miniatura resuelta por `resources.Get .cover` si procede. |
| 7 | **Historial evolutivo** | Timeline vertical de `releases` (versión, fecha, tipo con icono, título, cambios). Las `planned` se muestran como "Próximamente". |
| 8 | **CTA** | `related_products` (Lemon Squeezy, con atributos de telemetría existentes) o, si vacío, la newsletter del footer. |

**SEO & Schema JSON-LD (`ADR-036` / Hito 9.5c):** `title` = `"<title> — App | Datalaria"`, `description` = `summary`, OpenGraph con `cover` (reutiliza `partials/templates/opengraph.html`), hreflang ES/EN automático por traducción Hugo (`translationKey`), y bloque `<script type="application/ld+json">` con `@type: "SoftwareApplication"` (`name`, `softwareVersion` desde `current_version` en `data/apps/*.yaml`, `applicationCategory` derivada de `brand_vertical` — `BusinessApplication` para `executive_b2b`, `DeveloperApplication` para `ai_systems`, `UtilitiesApplication` para `open_lab` — `operatingSystem: "Web"`, `offers` con `price: "0"`, `priceCurrency: "EUR"` para Sandbox gratuito y `url` canónica de la app).

---

## 5. Listado — `layouts/apps/list.html` + Tarjeta `partials/app-card.html`

- Agrupado por **Verticales Canónicas de Marca (`specs/_brand.md`)** en este orden estratégico:
  1. **Datalaria Executive B2B** (`executive_b2b` — `#vertical-executive-b2b`)
  2. **Datalaria AI Systems** (`ai_systems` — `#vertical-ai-systems`)
  3. **Datalaria Open Lab** (`open_lab` — `#vertical-open-lab`, agrupando sistemas personales, previsión meteorológica y sub-apps EdTech/Arcade)
- **Fallback determinista:** Si `.brand_vertical` estuviera ausente en el YAML, se deriva automáticamente:
  - `obs-management` o `tier == "b2b"` (salvo `pulse`/`helix`) $\rightarrow$ `executive_b2b`
  - `pulse` o `helix` $\rightarrow$ `ai_systems`
  - Resto $\rightarrow$ `open_lab`.
- **Anclas de compatibilidad retroactiva (`INV-TAX-1`):** Se incluyen alias invisibles `#tier-b2b`, `#tier-flagship` y `#tier-lab` para preservar enlaces históricos y marcadores.
- **Fuente única y eliminación de código muerto:** Toda la información proviene exclusivamente de `site.Data.apps`. Se eliminan versiones hardcoded obsoletas en los fallbacks de plantillas (Constitución Art. 8.2).
- **Filtro innegociable de embargo comercial (Constitución Art. 7.1 / `INV-AUTO-6`):** Apps con `status: incubating` (`helix`, `reading`) **nunca se renderizan en el catálogo público** antes de su fecha oficial de lanzamiento (`launch_date`).
- Dentro de cada vertical, ordenado por `order` ascendente.

**Tarjeta (inspirada en `executive-product-card` y las tarjetas de posts):**

| Zona | Contenido |
| :--- | :--- |
| Imagen | `cover` 16:10 con `object-fit: cover`, procesada con Hugo Image Processing (`.Fill "800x500 webp"`) y `loading="lazy"`. |
| Badges | `status` + `current_version` + vertical badge (`Executive B2B` / `AI Systems`). |
| Texto | `title`, `tagline`, chips de tecnología principales. |
| Acción principal | Toda la tarjeta enlaza a la **ficha**. |
| Acción secundaria | Botón pequeño **"Abrir App ↗"** directo a `app_url`. |

**Estilos:** CSS dedicado `assets/css/extended/apps-showcase.css`, reutilizando las variables del tema PaperMod (`--entry`, `--border`, `--primary`, `--secondary`, `--tertiary`) para soportar modo claro/oscuro y garantizar `0` overflow horizontal en móvil (`390px`).

---

## 6. Enlaces desde los Posts — Shortcode `app-ref`

Para no repetir HTML en cada post y mantener los enlaces actualizados:

```markdown
{{</* app-ref slug="lifeops" */>}}
```

Renderiza una caja compacta (icono/captura mini, título, versión actual, "Ver ficha y evolución →", "Abrir App ↗"), leyendo de `data/apps/<slug>.yaml`.

**Regla de edición de posts:**
- Insertar el shortcode **una vez al inicio** (sustituyendo o junto al bloque `> [!TIP] Prueba la aplicación en vivo`) y **una vez en la sección de recursos final**.
- No se elimina ningún enlace existente a la App; solo se añade la ficha.
- Cambio idéntico en ES y EN.

---

## 7. Contenido por App

| Fichero | Contenido |
| :--- | :--- |
| `data/apps/<slug>.yaml` | Todos los metadatos (§3). |
| `content/es/apps/<slug>/index.md` | Front matter: `title`, `app: <slug>`, `translationKey: app-<slug>`, `layout: single` (implícito por sección). Cuerpo opcional. |
| `content/en/apps/<slug>/index.md` | Idem en inglés. |
| `content/{es,en}/apps/<slug>/cover.png` | Captura de la App (mín. 1600×1000, recomendada 16:10). |

> **Capturas:** las proporciona el autor o se generan desde la App en modo demo. Hasta tenerlas, el layout usa `icon` como placeholder **solo si `status: frozen`**; para el resto la captura es obligatoria.

---

## 8. Plan de Implementación

| Hito | Alcance | Gate |
| :--- | :--- | :--- |
| **1.3** | Infraestructura: `layouts/apps/list.html`, `layouts/apps/single.html`, `partials/app-card.html`, shortcode `app-ref`, CSS, validaciones §3.1. Migración del listado para que las 7 Apps actuales sigan apareciendo (las que aún no tienen ficha conservan temporalmente la tarjeta legacy vía bandera). | `hugo --gc --minify` = 0 · `/es/apps/` y `/en/apps/` muestran las 7 Apps · sin enlaces rotos. |
| **1.4** | LifeOps: `data/apps/lifeops.yaml`, fichas ES/EN, captura, shortcode en los 5 posts × 2 idiomas. | Ficha visible en ambos idiomas · timeline con v0.1.0 → v1.0.x · los 10 posts enlazan a la ficha. |
| **2.x / 3.x** | Resto de Apps: cada hito de migración incluye su `data/apps/<slug>.yaml`, fichas y enlaces en sus posts. | Igual que 1.4 para cada App. |

---

## 9. Criterios de Aceptación

- [ ] `hugo --gc --minify` termina con código `0` y falla si se rompe cualquier regla de §3.1.
- [ ] `/es/apps/` y `/en/apps/` tienen paridad exacta de Apps y grupos.
- [ ] Cada tarjeta enlaza a una ficha existente y su botón "Abrir App" a una URL que responde `200`.
- [ ] Cada ficha muestra los 8 bloques de §4 (los opcionales se ocultan si no hay datos).
- [ ] Lighthouse móvil de `/es/apps/` ≥ 90 en Performance y Accessibility (imágenes WebP + lazy).
- [ ] Ninguna URL de App existente cambia.
