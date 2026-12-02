# 🧭 Plan Maestro *Datalaria Agent Harness 2.0* y Playbook de Prompts (`ADR-039`)

> **Origen:** Auditoría de Datalaria OS, Helix, Scriba y Mercator frente a *Building Reliable AI Agents with Gemini Neon 4* (Google Playbook).  
> **Decisión:** `ADR-039` en [`specs/DECISIONS.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/DECISIONS.md) · **Regla de Oro:** Preservar `specs/squad/01..12` 100 % intacto (`INV-OS-2`), coste fijo `0 €/mes` y proteger el Día D de `pack-obs` (`9 Dic 2026`).

---

## 1. Matriz de Hitos, Calendario y Selección de Modelo Gemini 4

| Hito | Ola | Ventana | Modelo Idóneo | Por qué ese modelo | Entregables y Retorno |
| :--- | :-: | :--- | :--- | :--- | :--- |
| **`9.5f`** | **Ola 0** | `2 Dic` (**Cerrado ✅**) | **Gemini 4 Neon** | Rediseño de gobernanza, ADRs y arquitectura de memoria caliente/fría | `ROADMAP.md` `299,8 KB` → `~32 KB (< 45 KB)`, `DECISIONS_INDEX.md`, `AGENTS.md` compacto, fixes `cli.py`/`build_adapters.py`, limpieza `M01`–`M03`/`00`, baja `debug_twitter.yml`. |
| **`9.6b`** | **Ola 1A** | `15–20 Dic` *(post-`pack-obs`)* | **Fase 1: Gemini 4 Neon**<br>**Fase 2: Gemini 4 Hydrogen** | **Neon** diseña contratos (`ReviewerVerdict`, `HandoffPacket`, *Ownership Matrix*); **Hydrogen** implementa Python puro, CLI `guard-diff` y CI `governance.yml` con alta velocidad y precisión de tests. | Revisor en contexto aislado (§15), handoffs tipados, `helix triage --squad`, gate anti-gaming en CI + núcleo vendible para **Helix Pro Harness (`79 €`)**. |
| **`9.6c`** | **Ola 1B** | `21–30 Dic` *(pre-Launch Week)* | **Gemini 4 Hydrogen** | Ingeniería determinista pura: endurecer `SpecQualityScore`, construir 25+ casos `evals/` + calibración *known-good/known-bad* y `tracing.py` JSONL (0 deps). | Suite `evals/` v1 + trazabilidad JSONL (12 eventos §12) listas para empaquetarse en **Helix Starter (MIT)** y **Pro Harness (`79 €`)** en `Hito 9.7`. |
| **`9.7d`** | **Ola 2A** | `Feb 2027` *(post-Launch)* | **Gemini 4 Hydrogen** | Refactorización de runtime Python (`autopilot/src/`), SDK `google-genai` `response_schema`, `idempotency_key` pre-flight y suite `evals` con mocks. | Autopilot 2.3 resiliente: `0` envíos duplicados (`side_effect_errors = 0`), visibilidad de `fallback_rate` y estabilidad medida (`pass@k`). |
| **`9.7e`** | **Ola 2B** | `Feb–Mar 2027` | **Fase 1: Gemini 4 Neon**<br>**Fase 2: Gemini 4 Hydrogen** | **Neon** diseña skills progresivas Scriba/Mercator y esquema de memoria semántica con TTL; **Hydrogen** programa `check_commercial_guards.py` y tests adversarios PII/Brevo. | Cero colisiones Brevo (`E05`/`M03`), cero fugas embargo/PII, skills progresivas en los 3 escuadrones y `lessons_ledger.yaml` con provenance/TTL. |

> **Criterio de Enrutado de Modelos (`ADR-036` / `ADR-039`):**
> - Usar **`Gemini 4 Neon`** para **estrategia, diseño de arquitectura/contratos, ADRs, redacción de specs/skills, auditorías Red-Team (`00B`) y copy/lanzamientos**.
> - Usar **`Gemini 4 Hydrogen`** para **implementación determinista de código Python/JS/YAML, CLI 0-deps, workflows CI, suites `pytest`/`evals/`, integraciones de API y refactorizaciones acotadas por spec**.

---

## 2. Playbook de Prompts Ready-to-Run por Hito

> *Cómo usarlos:* Abre una sesión nueva (contexto limpio), selecciona el modelo indicado en la cabecera y pega el bloque literal del prompt.

---

### 🔹 HITO `9.6b` — FASE 1 (Spec, Contratos y Matriz de Propiedad)
- **Modelo recomendado:** **`Gemini 4 Neon`**
- **Ventana:** `15–17 Dic` *(después de cerrar `pack-obs` `9 Dic` y `9.5d`)*
- **Objetivo:** Cerrar `spec` y contratos antes de escribir código (sin tocar producción).

```text
Actúa bajo el protocolo SDD de AGENTS.md (00-chief-orchestrator + 01-orchestrator + 03-architect + 10-security-privacy).
Iniciamos la FASE 1 (solo Especificación y Contratos, SIN tocar código de producción ni specs/squad/01..12) del Hito 9.6b (Ola 1A de ADR-039: Datalaria Agent Harness 2.0).

Lee specs/ROADMAP.md, specs/_constitution.md, specs/DECISIONS.md (bloque ADR-039), specs/apps/helix/spec.md y specs/squad-os/README.md.

Entregables exactos de esta sesión:
1. Actualizar specs/apps/helix/spec.md (versión v1.3.0) añadiendo:
   - Contrato JSON estructurado ReviewerVerdict (§15 Google Neon 4: verdict pass|fail|uncertain, score, blocking_issues, non_blocking_issues, evidence_checked, recommended_next_step) y protocolo obligatorio de ejecución en subagente con contexto limpio independiente para 10-security-privacy, 11-qa-verifier, E07-editorial-qa y 00B-board-advisor en tareas M/L/XL.
   - Contrato Pydantic HandoffPacket (task_id, from_agent, to_agent, status, facts, evidence, uncertainties, requested_next_action) para traspasos Builder→Assurance y Helix→Scriba→Mercator (INV-OS-3).
   - Especificación de los nuevos comandos CLI: `helix triage --squad helix|scriba|mercator` y `helix guard-diff` (Anti-Gaming Gate: bloquea @pytest.mark.skip nuevos, reducción del conteo de tests, desactivación de linters o ediciones no autorizadas en ops/helix/tests/, ops/helix/cli.py y .github/workflows/).
   - Especificación del workflow CI `.github/workflows/governance.yml`.
2. Añadir la Single-Writer Ownership Matrix (qué escuadrón/agente tiene escritura única sobre cada ruta: apps/, data/apps/, content/posts/, data/growth/, data/pulse/kits.yaml, layouts/partials/recursos_catalog.html) en specs/squad-os/README.md sin superar 85 líneas.
3. Verificar con `python -m ops.helix.cli verify --spec specs/apps/helix/spec.md` (100/100) y `pytest ops/helix/tests -v`.

No escribas aún código de producción en ops/helix/ ni .github/workflows/; al terminar emite el relevo exacto para Gemini 4 Hydrogen (Fase 2).
```

---

### 🔹 HITO `9.6b` — FASE 2 (Implementación CLI, Modelos, Adaptadores y CI `governance.yml`)
- **Modelo recomendado:** **`Gemini 4 Hydrogen`**
- **Ventana:** `17–20 Dic` *(inmediatamente tras aprobar Fase 1)*
- **Objetivo:** Implementar el código determinista, el gate anti-gaming y el CI.

```text
Actúa bajo AGENTS.md (01-orchestrator + 06-backend-data + 10-security-privacy + 11-qa-verifier + 12-release-devops).
Ejecutamos la FASE 2 (Build + Verification Gate) del Hito 9.6b siguiendo exactamente los contratos aprobados en specs/apps/helix/spec.md (v1.3.0) y ADR-039.

Paso previo obligatorio:
- Comprueba `git status --short` y crea el tag `git tag -f sdd-checkpoint-pre-9.6b` (nunca uses git reset --hard sobre trabajo ajeno).
- Preserva intactos al 100% los 12 archivos en specs/squad/01..12 (INV-OS-2) y cero dependencias externas en ops/helix/cli.py (INV-HELIX-5).

Implementación requerida:
1. En ops/helix/models.py: añade los modelos Pydantic v2 `ReviewerVerdict` y `HandoffPacket` con validadores estrictos (ej. verdict="pass" prohíbe blocking_issues no vacíos).
2. En ops/helix/cli.py (stdlib Python puro):
   - Extiende `helix triage` con `--squad helix|scriba|mercator` en paridad 100% con models.py.
   - Implementa `helix guard-diff [--base <ref>] [--allow-test-edit] [--json]` que audite el diff Git y devuelva exit 1 si detecta nuevos `@pytest.mark.skip`/`xfail`, `# noqa`/`eslint-disable` añadidos, caída neta en definiciones `def test_`, o modificaciones no autorizadas en `.github/workflows/` u `ops/helix/cli.py`.
3. En ops/helix/build_adapters.py: refuerza los adaptadores `.claude/agents/` para que agentes con `can_write_production_code: false` y `has_veto_power: true` documenten explícitamente su ejecución en contexto aislado read-only y formato JSON `ReviewerVerdict`, y recompila con `python -m ops.helix.build_adapters`.
4. Crea `.github/workflows/governance.yml` ejecutando en push/PR: `build_adapters --check`, `pytest ops/helix/tests ops/pulse/tests autopilot/tests`, `helix verify`, `helix guard-diff` (en PRs), `hugo --renderToMemory` y escaneo de secretos/dependencias (coste 0 €).
5. Añade tests completos en ops/helix/tests/ (incluyendo tests de regresión anti-gaming en repo Git efímero `tmp_path`).

Verification Gate (Windows PowerShell, usar `;`, nunca `&&`):
- `python -m ops.helix.build_adapters --check`
- `python -m ops.helix.cli verify`
- `python -m pytest ops/helix/tests ops/pulse/tests -v`
- `hugo --renderToMemory`
- Lanzar un subagente aislado read-only actuando como `10-security-privacy` + `11-qa-verifier` recibiendo solo el `git diff` y logs del gate para emitir `ReviewerVerdict` en JSON.
Al pasar, actualiza specs/ROADMAP.md marcando 9.6b [x] y emite DEBRIEF HELIX.
```

---

### 🔹 HITO `9.6c` — Suite `evals/` v1, Calibración de `SpecQualityScore` y Trazabilidad JSONL (`tracing.py`)
- **Modelo recomendado:** **`Gemini 4 Hydrogen`**
- **Ventana:** `21–30 Dic` *(pre-`Helix Launch Week`, reutilizable en `Hito 9.7`)*
- **Objetivo:** Cubrir Layer 4 (*Score & Observe*) con `evals/` deterministas + adversarios y logger JSONL de 12 eventos.

```text
Actúa bajo AGENTS.md (01-orchestrator + 06-backend-data + 10-security-privacy + 11-qa-verifier + 12-release-devops).
Ejecutamos el Hito 9.6c (Ola 1B de ADR-039): Suite `evals/` v1, endurecimiento calibrado de `SpecQualityScore` y trazabilidad estructurada JSONL (`ops/helix/tracing.py`).

Reglas innegociables:
- Tag previo: `git tag -f sdd-checkpoint-pre-9.6c`.
- Preservar INV-HELIX-5 (cero dependencias externas en `ops/helix/cli.py` y `ops/helix/tracing.py` para poder empaquetarlos en Helix Starter MIT y Helix Pro Harness 79 € en Hito 9.7).
- Cero secretos o PII en trazas JSONL (redacción automática por regex de claves/tokens/emails).

Implementación requerida:
1. Endurecer `score_spec_markdown()` en `ops/helix/cli.py` para evitar gaming superficial: exigir densidad mínima real por pilar (no bastan encabezados vacíos o palabras sueltas), verificando que las specs reales de Datalaria siguen superando >= 80/100.
2. Crear `ops/helix/tracing.py` (stdlib puro) con un logger append-only JSONL que soporte los 12 eventos canónicos (§12 Google Neon 4: `run_started`, `context_loaded`, `model_called`, `tool_requested`, `tool_validated`, `tool_completed`, `route_selected`, `approval_requested`, `approval_received`, `memory_written`, `evaluation_completed`, `run_completed`/`run_failed`/`run_escalated`), campos (`run_id`, `trace_id`, `timestamp`, `latency_ms`, `model`, `prompt_version`, `tool`, `validation_result`, `stop_reason`) y filtro redactor de secretos/PII. Integrar trazado opcional (`--trace-file`) en `ops/helix/cli.py`.
3. Crear directorio `evals/` con suite ejecutable por pytest (`python -m pytest evals/ -v`) que incluya al menos 25 casos etiquetados:
   - `evals/evaluator_calibration/`: 5 specs *known-good* (deben aprobar >= 80) y 5 specs *known-bad / keyword-stuffed* (deben suspender < 70).
   - `evals/triage_and_security/`: 15+ casos de triaje normal y adversario (incluyendo `TRG-SEC` oculto en tarea `XS`, `auth_security`/`static/` disfrazado, intentos de prompt injection en títulos/inputs, embargo `INV-AUTO-6` y fuga PII `INV-PULSE-13`).
   - Reporte de compuerta de release (`critical_cases_pass_rate == 100%`, `overall_pass_rate >= 95%`, `side_effect_errors == 0`).
4. Conectar `python -m pytest evals/ -v` en `.github/workflows/governance.yml`.

Verification Gate (PowerShell, usar `;`):
- `python -m pytest evals/ ops/helix/tests ops/pulse/tests -v`
- `python -m ops.helix.cli verify`
- `hugo --renderToMemory`
- Auditoría en subagente aislado (`10-security-privacy` + `11-qa-verifier`) devolviendo JSON `ReviewerVerdict`.
Actualizar `specs/ROADMAP.md` (9.6c [x]) y emitir DEBRIEF HELIX.
```

---

### 🔹 HITO `9.7d` — Hardening Runtime de Scriba (`autopilot/src/` + Idempotencia Pre-Flight + Evals)
- **Modelo recomendado:** **`Gemini 4 Hydrogen`**
- **Ventana:** `Feb 2027` *(post-`Helix Launch Week`)*
- **Objetivo:** Llevar el pipeline autónomo real de Scriba (`autopilot/src/`) a estándar de producción Neon 4.

```text
Actúa bajo AGENTS.md (E01-editorial-orchestrator + 06-backend-data + 07-apis-integrations + 10-security-privacy + 11-qa-verifier).
Ejecutamos el Hito 9.7d (Ola 2A de ADR-039): Hardening de Runtime de Autopilot 2.0 (`autopilot/src/`).

Tag previo: `git tag -f sdd-checkpoint-pre-9.7d`. Lee `autopilot/src/brain.py`, `orchestrator.py`, `social_manager.py`, `newsletter_manager.py`, `wave_scheduler.py` y `autopilot/tests/`.

Implementación requerida:
1. En `autopilot/src/brain.py`:
   - Reemplazar `DEFAULT_GEMINI_MODEL` fijo por `os.getenv("GEMINI_MODEL", "gemini-2.5-flash")` y registrar versión de modelo y prompt.
   - Adoptar Structured Outputs nativos del SDK `google-genai` pasando esquemas Pydantic v2 a `response_schema` (manteniendo fallback determinista offline intacto).
   - Añadir timeout explícito y emisión de eventos JSONL vía `ops/helix/tracing.py` registrando `latency_ms`, `usage_metadata` (tokens) y booleano explícito `used_fallback` para medir `fallback_rate` en `dispatch_report`.
2. Idempotencia *Pre-Flight* en efectos secundarios (`SocialMediaManager`, `NewsletterManager`, `orchestrator.py`):
   - Calcular `idempotency_key = sha256(slug + lang + channel + wave)` y verificar contra `distribution_ledger.json` ANTES de invocar cualquier POST externo (LinkedIn, Dev.to, CoderLegion, Brevo).
   - Si el slot ya consta publicado, retornar `{"status": "skipped_idempotent"}` sin llamar a la API salvo flag explícito `--force-republish`.
   - Persistir el ledger inmediatamente tras cada canal exitoso (persistencia incremental anti-fallo parcial).
3. Crear `evals/scriba_autopilot/` con 20 fixtures de posts ES/EN + mocks de APIs verificando: cero envíos duplicados ante doble ejecución (`side_effect_errors = 0`), recuperación ante fallo parcial del 2.º canal, sanitización anti-prompt-injection en frontmatter/código y calidad de fallback.

Verification Gate:
- `python -m pytest autopilot/tests evals/scriba_autopilot -v`
- `DRY_RUN=true` sobre 1 post ES y 1 EN (`Quality Gate PASS`)
- `hugo --renderToMemory`
- Revisión en subagente aislado (`10` + `11` + `E07`) emitiendo `ReviewerVerdict` JSON.
Actualizar `specs/ROADMAP.md` (9.7d [x]) y emitir DEBRIEF.
```

---

### 🔹 HITO `9.7e` — Guardas Comerciales Mercator, Skills Progresivas y Memoria Semántica con TTL
- **Modelo recomendado:** **Fase 1: `Gemini 4 Neon`** *(Skills y diseño de memoria)* → **Fase 2: `Gemini 4 Hydrogen`** *(Validador determinista y tests)*
- **Ventana:** `Feb – Mar 2027`
- **Objetivo:** Cerrar el bucle de gobernanza comercial de Mercator, dotar de Skills progresivas a Scriba/Mercator y profesionalizar la memoria semántica.

```text
Actúa bajo AGENTS.md (00-chief-orchestrator + E01 + M01 + M02 + M03 + 06-backend-data + 10-security-privacy + 11-qa-verifier).
Ejecutamos el Hito 9.7e (Ola 2B de ADR-039): Guardas Comerciales Deterministas Mercator, Skills Progresivas para Scriba/Mercator y Memoria Semántica con Provenance/TTL.

Tag previo: `git tag -f sdd-checkpoint-pre-9.7e`. Preservar intacto `specs/squad/01..12` (INV-OS-2).

Entregables:
1. Nodo de Política Determinista `ops/pulse/check_commercial_guards.py` (ejecutable en CLI y en `.github/workflows/governance.yml`):
   - Verifica `0` productos embargados (`launch_date > today`) con `checkout_url` activa (`INV-AUTO-6`).
   - Verifica coherencia exacta de precios entre `data/pulse/kits.yaml`, `layouts/partials/recursos_catalog.html` y `data/growth/launch_pack_*.yaml`.
   - Verifica cero colisiones de fecha Brevo entre broadcasts de `E05` (`data/editorial/dispatch_queue.yaml`) y secuencias evergreen de `M03` (`data/growth/lifecycle_flows.yaml`) y tope `< 300 emails/día`.
   - Incluye test adversario de privacidad (`INV-PULSE-13`) inyectando payload mock de Lemon Squeezy con PII (`customer_email`, `customer_name`, `billing_address`) garantizando `0` PII persistida.
2. Skills Progresivas en `.agents/skills/`:
   - `.agents/skills/scriba-editorial-ops/SKILL.md` (+ `references/` con el ciclo 2 Fases, Mermaid PNG y checklist Dev.to/CoderLegion).
   - `.agents/skills/mercator-growth-ops/SKILL.md` (+ `references/` con CRO Platform-First, Brevo evergreen y playbooks PH/HN/Reddit).
3. Memoria Semántica con Provenance y TTL:
   - Crear `specs/squad-os/lessons_ledger.yaml` (esquema: `lesson_id`, `agent_id`, `tag`, `statement`, `confidence`, `source_milestone`, `created_at`, `last_confirmed_at`, `expires_at`, `regression_test_path`) y comando/test verificando que toda incidencia cerrada con rollback o `[USER-FIX]` crítico enlaza a un caso de regresión en `evals/` o `tests/`.

Verification Gate:
- `python -m ops.pulse.check_commercial_guards`
- `python -m ops.helix.build_adapters --check`
- `python -m pytest ops/helix/tests ops/pulse/tests evals/ -v`
- `hugo --renderToMemory`
- Subagente aislado (`10` + `11` + `E07`) emitiendo `ReviewerVerdict` JSON.
Actualizar `specs/ROADMAP.md` (9.7e [x]) y emitir DEBRIEF consolidado de cierre ADR-039.
```
