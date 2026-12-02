# AGENTS.md — Sistema Operativo de Agentes de Ingeniería (Datalaria OS + SDD)

> **Compatibilidad Universal:** Punto de entrada obligatorio y *Repository Map* conciso (`ADR-039` / Layer 1) para cualquier agente de IA (**Google Antigravity Gemini 4 Neon / Hydrogen**, **Claude Code**, Cursor o Copilot).

---

## 1. PROTOCOLO DE ARRANQUE OBLIGATORIO (BOOT SEQUENCE)

Antes de proponer planes o modificar código, ejecutar en lectura estos 3 pasos:
1. **Memoria Caliente:** Leer [`specs/ROADMAP.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/ROADMAP.md) (puntero caliente de la Fase activa; historial cerrado en `specs/archive/ROADMAP_ARCHIVE_F0_F8.md`, nunca leer por defecto). Para ADRs, localizar la línea en [`specs/DECISIONS_INDEX.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/DECISIONS_INDEX.md) y leer solo el bloque exacto en `specs/DECISIONS.md`.
2. **Reglas Inmutables:** Leer [`specs/_constitution.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/_constitution.md) (`v1.2.0`, Artículos 1–10).
3. **Spec Activa & Triaje:** Leer `/specs/apps/<app>/spec.md` (y `design.md` si se toca UI), aplicar la rúbrica del escuadrón correspondiente y cargar **únicamente** las fichas de los roles convocados (`INV-HELIX-2`).
   - **BLOQUEO SDD:** Prohibido crear o modificar código en `/apps/`, `/layouts/` o `/scripts/` sin una `spec.md` aprobada que defina invariantes y gates.

---

## 2. MAPA TOPOLÓGICO DEL REPOSITORIO (*Repository Map*)

| Ruta | Propósito | Regla de Acceso |
| :--- | :--- | :--- |
| **`/specs/`** | Fuente Única SDD (`_constitution.md`, `ROADMAP.md`, `DECISIONS_INDEX.md`, `STRATEGY.md`, `_brand.md`, `apps/`, `archive/`). | Lectura bajo demanda; no cargar `archive/` ni `TECH_RADAR.yaml` en tareas rutinarias. |
| **`/specs/squad/`** | **Datalaria Helix (12 agentes):** `README.md`, `triage-rubric.md`, `01`–`12`. | Carga selectiva (`INV-HELIX-2`, `<= 85` líneas). Paquete comercial intacto (`INV-OS-2`). |
| **`/specs/squad-editorial/`** | **Datalaria Scriba (8 agentes):** `README.md`, `triage-editorial-rubric.md`, `E01`–`E08`. | Carga selectiva (`INV-SCRIBA-2`). Prohibido editar `.agents/`/`.claude/`/`.cursor/` a mano. |
| **`/specs/squad-os/`** | **Capa 0 — Datalaria OS (`ADR-034`/`035`/`039`):** `00-chief-orchestrator`, `00B-board-advisor` (`BOARD BRIEF`), `NEON4_HARNESS_ROADMAP.md`. | Solo en tareas multi-escuadrón `L`/`XL` o auditorías; **bypass coste `0`** en mono-dominio (`INV-OS-1`). |
| **`/specs/squad-mercator/`** | **Datalaria Mercator (4 agentes Estadio 1):** `M01`–`M04`, `triage-mercator-rubric.md`. | Carga selectiva (`INV-OS-2`). Reutiliza vetos `10`/`11`/`E07`; cero duplicación de QA. |
| **`/apps/` · `/ops/` · `/autopilot/`** | Código fuente apps, automatización interna (`ops/helix/`, `ops/pulse/`), Autopilot 2.0 y suites `pytest`. | Bajo `spec.md` + tests deterministas. Nunca exponer en `/static/`. |
| **`/static/`** | Assets públicos publicados literalmente en `datalaria.com/*`. | **PROHIBIDO** `.py`, `.sql`, `.env`, `.pyc`, `.mdc` o `.git` (Constitución Art. 2). |
| **`/content/` · `/layouts/` · `/data/`** | Portal Hugo ES/EN, fichas apps (`data/apps/*.yaml`), kits (`data/pulse/kits.yaml`), growth (`data/growth/*.yaml`). | Paridad estricta ES/EN, embargo `INV-AUTO-6` y sync Pulse (`build_index` + `publish_public`). |

---

## 3. BUCLE SDD ATÓMICO Y VERIFICACIÓN DETERMINISTA

`1. SYNC & TRIAGE` → `2. SPEC & DESIGN` → `3. CHECKPOINT (sdd-checkpoint-pre-*)` → `4. BUILD` → `5. ASSURANCE GATE (10-Security + 11-QA / E07)` → `6. RELEASE & ROADMAP`

- **Un Hito a la vez:** Nunca mezclar refactorizaciones de dos apps ni mudanzas con cambios de negocio.
- **Comandos de Gate (código de salida `0`):**
  - **Hugo:** `hugo --renderToMemory` (sin `-F` para producción real).
  - **Frontend JS/TS:** `npm.cmd run lint` (`oxlint`) + `npm.cmd run build` (Windows PowerShell: usar `;`, nunca `&&`).
  - **Python / Helix / Pulse:** `python -m pytest <ruta> -v` + `python -m ops.helix.cli verify`.
  - **Pulse Editorial:** `python -m ops.pulse.build_index` + `python -m ops.pulse.publish_public` tras tocar `content/`, `data/apps/` o `data/pulse/`.
  - **Adaptadores (`INV-HELIX-4`):** `python -m ops.helix.build_adapters` + `--check` tras tocar `specs/squad*/*.md`.
- **Rollback Quirúrgico (`INV-HELIX-7`):** Al 2.º fallo consecutivo del Verification Gate, detenerse, restaurar únicamente las rutas del hito con `git checkout <tag> -- <rutas>` y registrar en el Audit Log de `specs/ROADMAP.md`.

---

## 4. ACTUALIZACIÓN DE MEMORIA AL FINALIZAR CADA TURNO

1. Actualizar estado en [`specs/ROADMAP.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/ROADMAP.md) (`[ ]` → `[~]` o `[x]`) con fecha y comandos de gate ejecutados.
2. Si se adopta una decisión arquitectónica nueva, registrarla en `specs/DECISIONS.md` y actualizar `specs/DECISIONS_INDEX.md`.

---

## 5. ESCUADRÓN DATALARIA HELIX Y TRIAJE BAJO DEMANDA (`ADR-018`)

Gobierna ingeniería, `/apps/`, `/ops/` y Kits B2B desde [`/specs/squad/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad/README.md) (`01-orchestrator` a `12-release-devops`).
- **Carga bajo demanda (`INV-HELIX-2`) y Anti-Bloat (`INV-HELIX-8`):** Evaluar [`specs/squad/triage-rubric.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad/triage-rubric.md), emitir tarjeta `TRIAGE HELIX` de 6 líneas y cargar solo roles convocados (fichas `<= 85` líneas, máx. `6` reglas `[USER-FIX]`/`[ENV-FIX]`/`[RADAR-SKILL]` en §6). No cargar `TECH_RADAR.yaml` ni `OPPORTUNITY_BACKLOG.md` en tareas rutinarias.
- **Disparadores innegociables (`INV-HELIX-3`):** `TRG-SEC` → `10-security-privacy` (veto) · `TRG-UX` → `04-ux-ui` · `TRG-I18N` → `08-media-i18n` · `TRG-MON` → `09-monetization` · `TRG-QA` (toda tarea) → `11-qa-verifier` (veto). **Nadie verifica su propio trabajo (`INV-HELIX-1`).**
- **Skills progresivas (`.agents/skills/`):** Cargar bajo demanda `modern-web-guidance`, `pwa-offline-arcade-builder`, `b2b-kit-factory` o `supabase-postgrest-rls-perf` solo en sus superficies.
- **Cierre `DEBRIEF HELIX` (`ADR-019`):** Obligatorio al cerrar tareas `M`/`L`/`XL` (participación, conclusiones, riesgos, mejoras de alto ROI).

```text
TRIAGE HELIX · Hito <ID> · Talla: <XS|S|M|L|XL>
Superficies afectadas: <docs | ui | frontend | backend | data_sql | apis | media_i18n | monetization | auth_security>
Roles activados (<N> de 12): <iconos e IDs convocados>
Roles en banquillo: <agentes no requeridos>
Verification Gate: <comandos exactos exit 0>
Presupuesto y Gobernanza: Máx. 2 intentos por gate · Checkpoint <tag Git> · Aprobación humana previa: <SÍ|NO>
```

---

## 6. ESCUADRÓN EDITORIAL DATALARIA SCRIBA Y PROTOCOLO DEL SUPEREQUIPO (`ADR-020`)

Gobierna blog (`content/**`), SEO/GA4/GSC, Brevo Newsletter 2.0 y sindicación (`autopilot/`) desde [`/specs/squad-editorial/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-editorial/README.md) (`E01`–`E08`).
- **Federación & Triaje (`INV-SCRIBA-2`):** `E01-editorial-orchestrator` aplica [`triage-editorial-rubric.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-editorial/triage-editorial-rubric.md), emite `TRIAGE SCRIBA` (6 líneas) y coordina el relevo tras `QA_PASS` de `01-orchestrator`.
- **Veto & Ciclo 2 Fases (`INV-SCRIBA-1`/`5`):** `E07-editorial-qa` posee veto vinculante (`EDITORIAL_QA_PASS`) antes de que `E08-autopilot-dispatcher` publique. Las series siguen Fase A (local + `DRY_RUN=true` + parada humana) → Fase B (push + olas 24h tras OK).

---

## 7. DATALARIA OS (CAPA 0) Y ESCUADRÓN DATALARIA MERCATOR (`ADR-034` / `ADR-035`)

Gobierna estrategia (`specs/STRATEGY.md`), marca (`specs/_brand.md`), balance `70/20/10` y crecimiento comercial desde [`/specs/squad-os/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-os/README.md) (`00`, `00B`) y [`/specs/squad-mercator/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-mercator/README.md) (`M01`–`M04`).
- **Bypass Coste 0 (`INV-OS-1`):** Tareas mono-dominio (`XS`/`S`/`M` locales) entran directo a `01`, `E01` o `M01`. Iniciativas multi-escuadrón `L`/`XL` entran por `00-chief-orchestrator`; `00B-board-advisor` emite el `BOARD BRIEF` consultivo (sin veto bloqueante).
- **Veto Reutilizado & Anti-Releases Silenciosas (`INV-OS-2`/`3`):** Mercator (`M01` Revenue/Marca, `M02` CRO/Pricing/RevOps, `M03` Lifecycle Brevo, `M04` Distribución Externa) reutiliza `10`/`11`/`E07` y exige relevo editorial/comercial en toda release `MAJOR`/`MINOR`. Telemetría financiera estrictamente sin PII (`INV-PULSE-13`).
