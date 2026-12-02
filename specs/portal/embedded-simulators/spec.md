# Especificación SDD: Mini-Simuladores Interactivos Embebidos en Artículos (`SPEC-PORTAL-SIM-EMBED`)

> **ID:** `SPEC-PORTAL-SIM-EMBED` · **Versión:** `1.2.0` · **Fecha:** `2026-12-01`  
> **Estado:** APROBADA (Hito `9.5e`, `ADR-038`)  
> **Propietarios:** `03-architect` · `04-ux-ui` · `05-frontend` · `09-monetization` · `10-security-privacy` · `11-qa-verifier`  
> **Superficie:** Portal Hugo (`layouts/shortcodes/sim-*.html`, `assets/css/extended/sim-widgets.css`, `content/{es,en}/posts/**`)

---

## 1. Problema, Objetivo Estratégico y Contexto

### 1.1 Problema a Resolver
Los artículos cuantitativos de alta intención en Datalaria (*Estrategia y Operaciones*, `Editorial ROI 78.5`, `36.5` vistas/post) presentan solo `18.3 s` de engagement medio, y la sindicación en Dev.to sufre fuga de tráfico (`0.01 %` PTR sobre `10,135` vistas) porque el contenido puramente estático y el código pueden consumirse o resumirse por LLMs sin visitar ni interactuar en `datalaria.com`. Al mismo tiempo, construir directamente una Web App Dual-Mode independiente en `/apps/` exige `15–40 h` antes de validar demanda empírica real.

### 1.2 Objetivo (*Validate-First*, `ADR-038`)
Establecer un estándar reutilizable, ligero y **100 % Zero-CDN** para incrustar **mini-simuladores interactivos deterministas** directamente dentro de artículos editoriales bilingües (`ES ⇔ EN`), estrenado con el piloto **Monte Carlo CAPEX/VAN + Stage-Gate** en el artículo `D6` (`2026-12-13`), dotado de telemetría GA4 no bloqueante (`beacon`) que gobierne la compuerta de promoción hacia una futura App dedicada en `/apps/`.

### 1.3 Non-Goals y Límites Explícitos
- ❌ **NO crear una App independiente en `/apps/` ni ficha `data/apps/*.yaml` en Fase 1:** El mini-activo vive embebido en su artículo hasta superar la compuerta empírica `ADR-038` a D+30/D+60 (`>= 100` `sim_interact`, `>= 15 %` uso, o `>= 5` `sim_cta_click` / `>= 2` ventas).
- ❌ **NO añadir dependencias npm, frameworks React/Vue, CDNs externos (`Chart.js`, `Plotly`, `Tailwind`) ni runtimes pesados (`Pyodide`/`Streamlit`):** Todo cálculo y visualización se ejecuta en Vanilla JS + `<canvas>`/`<svg>` nativo.
- ❌ **NO persistir datos del usuario en servidores ni emitir PII en telemetría:** 100 % ejecución local en el navegador (`coste fijo 0 €/mes`).
- ❌ **NO modificar ni adelantar activos bajo embargo (`INV-AUTO-6`):** Cero cambios en `pack-obs` (`9 Dic`), `helix` (`19 Ene`) o `buildFuture: false` en producción.

---

## 2. Arquitectura y Triaje del Escuadrón

### 2.1 Diagrama de Componentes y Flujo

```mermaid
flowchart LR
    POST["Post Hugo ES/EN\n{{< sim-monte-carlo >}}"] --> UI["Widget Scoped Zero-CDN\nsim-widgets.css + Container Query"]
    UI --> ENGINE["Motor Determinista JS\nMulberry32 + Box-Muller (10.000 runs)"]
    ENGINE --> VIZ["Canvas Histograma HiDPI\nCola Roja (<0) · Verde (>=0) · VAN Base"]
    ENGINE --> CTA["Micro-CTA Dinámico\nBusiness Case 9€ / Suite 02 15€"]
    UI -->|"IntersectionObserver / Debounce"| GA4["GA4 Beacon Telemetry\nsim_view · sim_interact · sim_preset · sim_cta_click"]
    GA4 --> GATE["Compuerta D+30/D+60 (ADR-038)\n¿Promover a App Dedicada /apps/?"]
```

### 2.2 Triaje y Asignación del Escuadrón Helix
- **Talla:** `M` · **Roles activados:** `01-orchestrator`, `03-architect`, `04-ux-ui` (`TRG-UX`), `05-frontend`, `08-media-i18n` (`TRG-I18N`), `09-monetization` (`TRG-MON`), `10-security-privacy` (`TRG-SEC`), `11-qa-verifier` (`TRG-QA`) + `E07-editorial-qa`.

---

## 3. Contratos Técnicos y Matemáticos (Piloto #1: `sim-monte-carlo`)

### 3.1 Contrato de Shortcode Hugo
Invocación declarativa en Markdown sin argumentos obligatorios (detección automática de idioma vía `.Page.Language.Lang` y checkout desde parámetros opcionales con valor por defecto verificado):
```html
{{< sim-monte-carlo >}}
```
Parámetros opcionales soportados: `id`, `checkout_url`, `guide_url`, `suite_url`.

### 3.2 Contrato Matemático Determinista (Paridad con `D6` NumPy/Excel — Art. 1.3)
Para $N = 10\,000$ iteraciones en cada recálculo sobre horizonte $T = 4$ años:
1. **Entradas ajustables (con límites adaptativos a escala pyme y corporativa):**
   - `capexMean` $\in [5\,000, 750\,000]$ (paso `5.000`, default `250.000` €), `capexSd` $\in [0, 150\,000]$ (paso `1.000`, default `42.000` €), clip exacto `[150000, 450000]` en el Caso Base `250k / 42k` y clip adaptativo `[max(0.2*mean, mean - 2.38*sd), mean + 4.76*sd]` en cualquier otra escala (garantizando precisión desde `5.000 €` hasta `750.000 €`).
   - `cf1Mean` $\in [1\,000, 300\,000]$ (paso `1.000`, default `85.000` €), `cf1Sd` $\in [0, 100\,000]$ (paso `500`, default `26.000` €), clip exacto `[10000, 180000]` en Caso Base y clip adaptativo `[max(0.05*mean, mean - 2.88*sd), mean + 3.65*sd]` en otras escalas.
   - `gMean` $\in [-0.10, 0.35]$ (default `0.12`), `gSd = 0.08`, clip exacto `[-0.25, 0.45]`.
   - `wacc` $\in [0.02, 0.22]$ (default `0.10`).
2. **PRNG Reproducible:** Generador **Mulberry32** con semilla inicial fija `seed = 42` + transformada **Box-Muller** garantizando resultados reproducibles en cada carga inicial y recálculo aleatorio limpio al pulsar *"Resimular"*.
3. **Cálculo DCF & TIR:**
   $$\text{CF}_t = \text{CF}_1 \cdot (1 + g)^{t-1}, \quad t \in \{1,2,3,4\}; \qquad \text{VAN} = -\text{CAPEX} + \sum_{t=1}^{4} \frac{\text{CF}_t}{(1 + \text{WACC})^t}$$
   TIR resuelta por bisección (`lo = -0.85`, `hi = 2.50`, `50` iteraciones, tolerancia `1e-4`), idéntica a `solve_irr()` del post `D6`.
4. **Modo *Stage-Gate* (`stageGate = true`, Preset `90k + 160k €`):**
   - Desembolso inicial acotado al Tramo 1 (`36 %` del CAPEX = `90.000 €` sobre `250.000 €`, afectado proporcionalmente por la desviación CAPEX).
   - Señal de piloto tras validación comercial: si el flujo proyectado del piloto no supera el umbral de rentabilidad para cubrir el Tramo 2 (`VAN_tramo2 < 0`), el proyecto ejecuta **Kill Gate** y detiene la inversión perdiendo únicamente el Tramo 1 (cortando la cola roja extrema sin perder la cola verde).

### 3.3 Contrato de Diseño UX/UI (Baseline Modern Web Guidance, `ADR-031`)
- **Guías aplicadas:** `slider` (inputs `<input type="range">` nativos accesibles con pista de progreso, `accent-color`, foco `:focus-visible` y área táctil `>= 44px`), `size-aware-styling` (`container-type: inline-size` y `@container` para adaptar la rejilla de KPIs y controles al ancho real de la columna del artículo sin romper móvil `390px`).
- **Tokens PaperMod Light & Dark:** Hereda `--entry`, `--theme`, `--border`, `--primary`, `--secondary`, respetando contraste WCAG 2.2 AA (`>= 4.5:1`), `font-variant-numeric: tabular-nums`, SVGs inline (cero emojis/tofu rotos en iconos técnicos) y `prefers-reduced-motion: reduce`.
- **Reserva de altura (`CLS = 0`):** Contenedor del canvas con `aspect-ratio` y altura explícita reservada antes de hidratar.

### 3.4 Contrato de Telemetría GA4 (No Bloqueante, Sin PII)
Todos los eventos se envían vía `window.gtag` / `window.dataLayer` con `transport_type: 'beacon'` y `ai_referrer` (si existe en `sessionStorage.dl_ai_referrer`):

| Evento GA4 | Disparador | Parámetros Obligatorios |
| :--- | :--- | :--- |
| `sim_view` | 1 vez por sesión al entrar en viewport (`IntersectionObserver`, threshold `0.35`) | `sim_id`, `language`, `page_path` |
| `sim_interact` | Al mover sliders o pulsar *Resimular* (debounce `1500 ms`) | `sim_id`, `language`, `control`, `interaction_count` |
| `sim_preset` | Al pulsar un preset (`base`, `stage_gate`, `stress`) | `sim_id`, `language`, `preset_id` |
| `sim_cta_click` | Al hacer clic en el botón de descarga/checkout del pie del widget | `sim_id`, `language`, `target_kit`, `p_loss_bucket` / `rho_zone` |

### 3.5 Piloto #2: `sim-little-kingman` (Ley de Little y Fórmula de Kingman — Artículo `D5`)
Invocación declarativa en Markdown (`ES ⇔ EN` automático vía `.Page.Language.Lang`):
```html
{{< sim-little-kingman id="simulador-little-kingman" >}}
```
Parámetros opcionales soportados: `id`, `checkout_url`, `guide_url`, `suite_url`.

1. **Entradas ajustables (Zero-CDN, `<input type="range">` nativos):**
   - `rhoPct` (Utilización $\rho \in [30, 96]$ %, paso `1`, default `85` %).
   - `tsHours` (Tiempo medio de servicio $t_s \in [0.5, 24.0]$ h, paso `0.5`, default `4.0` h).
   - `ca2` (Variabilidad de llegadas $c_a^2 \in [0.1, 3.0]$, paso `0.1`, default `1.0`).
   - `cs2` (Variabilidad de servicio $c_s^2 \in [0.1, 3.0]$, paso `0.1`, default `1.0`).
2. **Contrato Matemático Determinista (Paridad exacta con `D5`):**
   $$V = \frac{c_a^2 + c_s^2}{2}, \qquad U = \frac{\rho}{1 - \rho}, \qquad W_q = V \cdot U \cdot t_s, \qquad W = W_q + t_s$$
   $$\lambda = \frac{\rho}{t_s}, \qquad L = \lambda \cdot W = \rho \cdot (1 + V \cdot U), \qquad L_q = \lambda \cdot W_q$$
   - **Caso Base (`base` · Colapso al 85 %):** $\rho = 85\%$, $t_s = 4{,}0\text{ h}$, $c_a^2 = c_s^2 = 1{,}0$ $\Rightarrow$ $U = 5{,}67\times$, $W_q = 22{,}67\text{ h}$, $W = 26{,}67\text{ h}$, $L = 5{,}67$ tareas.
   - **Preset Palancas Lean (`lean` · Techo 75 % + Lotes Pequeños):** $\rho = 75\%$, $t_s = 2{,}0\text{ h}$, $c_a^2 = c_s^2 = 0{,}6$ $\Rightarrow$ $W_q = 3{,}60\text{ h}$, $W = 5{,}60\text{ h}$ (recorte $> 78\%$ de *Lead Time*).
   - **Preset Caos (`chaos` · Urgencias $CV^2=2$ al 90 %):** $\rho = 90\%$, $t_s = 4{,}0\text{ h}$, $c_a^2 = c_s^2 = 2{,}0$ $\Rightarrow$ $W_q = 72{,}00\text{ h}$, $W = 76{,}00\text{ h}$.
3. **Visualización `<canvas>` HiDPI & Puente Comercial:** Curva exponencial de Kingman ($30\% \rightarrow 96\%$) con bandas de riesgo (`<=75%` verde, `75–84%` ámbar, `>=85%` colapso rojo), curva base de referencia punteada y punto activo en vivo; puente directo a **`Suite 03` (`22 €`)** y **`Pack PERT` (`6 €`)**.
4. **Hoja de Ruta de Graduación (`Q2 2027 · Abril–Mayo`):** Si la cohorte de mini-simuladores (`D5` Little/Kingman + `D6` Monte Carlo + Q1) supera la compuerta `ADR-038`, se promoverán en **Abril–Mayo 2027** a una **App PWA B2B de Simulación Cuantitativa** unificada en `/apps/` (Hito `9.8c`).

### 3.6 Piloto #3: `sim-agent-harness` (Prueba de Pista: Motor V12 vs. Production Agent Harness — Artículo `D7`)
Aprobado por `00-chief-orchestrator` y `00B-board-advisor` como activo interactivo de alta conversión (`70 %` Foco `ai_systems` → Waitlist `Datalaria Helix` `19 Ene`). Invocación declarativa (`ES ⇔ EN` automático):
```html
{{< sim-agent-harness id="simulador-agent-harness" >}}
```
1. **Controles interactivos (Zero-CDN, reutilizando `sim-widgets.css`):**
   - **5 interruptores de subsistema del coche/harness:** `chassis` (Chasis `spec.md` + Constitución), `steering` (Volante Orquestador + Triaje `XS–XL`), `brakes` (Frenos ABS Veto QA/Sec), `airbag` (Airbag Checkpoints Git + Rollback `2` fallos) y `dashboard` (Cuadro de Mandos Telemetría/FinOps Pulse).
   - **2 sliders nativos:** `complexity` (Complejidad de la misión `1–10`, default `8`) y `steps` (Pasos/subtareas multi-archivo `2–12`, default `8`).
   - **3 presets de misión:** `bare_v12` (*Motor V12 Suelto `0/5`*), `full_harness` (*Production Harness `5/5`*) y `partial_prompt` (*Solo Prompt + Linter `2/5`*).
2. **Modelo Determinista de Pista (`runAgentHarness`):**
   - Calcula de forma reproducible la **Tasa de Supervivencia Segura (`safeSuccessPct`)**, **Riesgo de Incidente en Producción (`incidentRiskPct`)**, **Consumo Relativo de Contexto/Tokens (`contextUsagePct`)**, **Trayectoria en 5 curvas (`trackDrift[0..4]`)** y **Estado de Recuperación** sin dependencias externas ni llamadas LLM.
   - **Contraste verificable (`complexity=8, steps=8`):** Con `0/5` subsistemas (*Motor V12 suelto*), `incidentRiskPct >= 65 %` y `safeSuccessPct <= 25 %`; con `5/5` subsistemas (*Production Harness completo*), `safeSuccessPct >= 90 %`, `incidentRiskPct <= 8 %` y ahorro de contexto `>= 45 %` por triaje `XS–XL`.
3. **Visualización `<canvas>` HiDPI & Conversión:** Gráfico de telemetría de pista en 5 curvas comparando la trayectoria fantasma del Motor V12 suelto (desvío hacia el muro rojo de producción) frente a la trazada activa del usuario; CTA directo hacia `#helix-waitlist` con telemetría GA4 `beacon` (`sim_id: 'agent_harness_crash_test'`, `target_kit: 'helix-waitlist'`).

---

## 4. Invariantes Verificables (`INV-SIM-1` a `INV-SIM-8`)

- **INV-SIM-1 (Zero-CDN & Presupuesto de Peso):** El shortcode `layouts/shortcodes/sim-monte-carlo.html` no debe referenciar ningún `<script src="http...">` ni `<link href="http...">` externo; su payload comprimido (gzip) debe ser `<= 15 KB` (HTML + JS + CSS combinados `<= 15.360` bytes gzip).
- **INV-SIM-2 (Paridad Matemática Determinista):** Con los valores por defecto del Caso Base (`250k / 42k / 85k / 26k / 12% / 8% / 10%`, `seed=42`, `N=10.000`), el motor JS debe devolver:
  - `baseNpv` exactamente igual a `+67.623 €` (`± 2 €`), `baseIrr` igual a `21.2 %` (`± 0.1 %`).
  - `P10` dentro de `[-78.000 €, -62.000 €]`, `P50` dentro de `[+62.000 €, +76.000 €]`, `P90` dentro de `[+205.000 €, +230.000 €]` y `P(VAN < 0)` dentro de `[23.5 %, 28.5 %]` (consistente con el `26,1 %` del artículo NumPy).
- **INV-SIM-3 (Efecto Verificable de Stage-Gate):** Al activar `stageGate = true` sobre el Caso Base, la pérdida extrema `P10` (valor absoluto negativo) debe reducirse estrictamente (`p10_stage_gate > p10_base`) manteniendo el potencial superior `P90` intacto.
- **INV-SIM-4 (Seguridad DOM & Cero PII):** Prohibido el uso de `innerHTML`, `outerHTML`, `eval`, `Function(...)` o inyección de strings sin escapar; todas las actualizaciones de texto en DOM usarán `textContent`. Cero PII en eventos GA4.
- **INV-SIM-5 (Paridad Bilingüe `ES ⇔ EN`):** Un único shortcode sirve ambos idiomas según `.Page.Language.Lang`, sin duplicar plantillas HTML ni mezclar cadenas en español en páginas `/en/` o viceversa.
- **INV-SIM-6 (Aislamiento de Embargo y `static/` Firewall):** Ningún archivo `.py`, `.sql` o `.env` en `/static/`; `D6` mantiene `date: 2026-12-13` y no se filtra en `hugo --renderToMemory` (producción con `buildFuture: false`) ni en `static/llms.txt` antes de su fecha.
- **INV-SIM-7 (Rendimiento INP & Estabilidad Visual):** El cálculo de `10.000` iteraciones + dibujado del histograma en `<canvas>` debe completarse en `< 50 ms` (objetivo `< 16 ms` en desktop), con `0` errores de consola y `scrollWidth <= clientWidth` en `390×844` y `1440×900`.
- **INV-SIM-8 (Compuerta de Graduación `ADR-038`):** Ningún mini-simulador se promueve a App dedicada en `/apps/` sin superar las métricas D+30/D+60 definidas en `specs/STRATEGY.md v1.3.0`.
- **INV-SIM-9 (Paridad Matemática Kingman + Little en `sim-little-kingman`):** En el Caso Base ($\rho=85\%, t_s=4{,}0\text{ h}, c_a^2=1{,}0, c_s^2=1{,}0$), el motor JS debe devolver $U = 5{,}67\times$ ($\pm 0{,}02$), $W_q = 22{,}67\text{ h}$ ($\pm 0{,}05\text{ h}$), $W = 26{,}67\text{ h}$ ($\pm 0{,}05\text{ h}$) y WIP $L = 5{,}67$ tareas ($\pm 0{,}05$).
- **INV-SIM-10 (Efecto Verificable de Palancas Lean):** Al aplicar el preset `lean` ($\rho=75\%, t_s=2{,}0\text{ h}, c_a^2=c_s^2=0{,}6$), el tiempo de entrega total $W$ debe reducirse en al menos un `75 %` respecto al Caso Base del `85 %`.
- **INV-SIM-11 (Presupuesto de Peso y Seguridad `sim-little-kingman`):** El payload gzip combinado (`sim-little-kingman.html` + `sim-widgets.css`) debe ser `<= 15.360` bytes, con `0` CDNs, `0` `innerHTML`/`eval` y telemetría GA4 `beacon` completa (`sim_view`, `sim_interact`, `sim_preset`, `sim_cta_click`).
- **INV-SIM-12 (Contraste Verificable Motor V12 vs. Production Harness en `sim-agent-harness`):** En el escenario base (`complexity=8, steps=8`), la configuración `bare_v12` (`0/5` subsistemas) debe arrojar `incidentRiskPct >= 65 %` y `safeSuccessPct <= 25 %`, mientras que `full_harness` (`5/5`) debe alcanzar `safeSuccessPct >= 90 %`, `incidentRiskPct <= 8 %` y `contextUsagePct <= 55 %`.
- **INV-SIM-13 (Monotonicidad por Subsistema):** Activar `steering` (Triaje `XS–XL`) debe reducir estrictamente `contextUsagePct`; activar `brakes` (Veto QA/Sec) debe reducir estrictamente `incidentRiskPct`; activar `airbag` debe activar el estado `rollbackSafe = true`.
- **INV-SIM-14 (Presupuesto de Peso, Seguridad y Embargo `sim-agent-harness`):** Payload gzip combinado (`sim-agent-harness.html` + `sim-widgets.css`) `<= 15.360` bytes, `0` CDNs, `0` `innerHTML`/`eval`, eventos GA4 `beacon` completos y sin exponer rutas/métricas privadas ni romper embargo Helix `19 Ene` (`INV-AUTO-6`).

---

## 5. Verification Gates (Comandos Deterministas Obligatorios)

1. **Calidad SDD de Spec:**
   ```powershell
   python -m ops.helix.cli verify --spec specs/portal/embedded-simulators/spec.md
   ```
   *(Criterio: `SpecQualityScore = 100/100`, exit `0`).*
2. **Suite de Paridad Matemática, Seguridad y Peso:**
   ```powershell
   python -m pytest ops/portal/tests/test_sim_monte_carlo.py ops/helix/tests ops/pulse/tests -v
   ```
   *(Criterio: `100 % PASSED`, exit `0`).*
3. **Compilación Producción Real y Preview Futuro:**
   ```powershell
   hugo --renderToMemory
   hugo --buildFuture --renderToMemory
   ```
   *(Criterio: ambos con código de salida `0`; `D6` excluido en producción sin `-F` y compilado limpiamente con `-F`).*
4. **E2E Headless Edge (`1440×900` Light/Dark + `390×844` Mobile, ES y EN):**
   - Verificación en servidor local `hugo server -F`: `0` errores consola, `0` HTTP `>= 400`, `0` overflow horizontal, validación real del cambio de estado al pulsar `Stage-Gate` y mover sliders.

---

## 6. Historial Evolutivo

| Versión | Fecha | Hito | Resumen de Cambios |
| :---: | :---: | :---: | :--- |
| `v1.0.0` | `2026-11-30` | `Hito 9.5e` | Creación del estándar reutilizable de Mini-Simuladores Embebidos Zero-CDN (`ADR-038`) y Piloto #1 `sim-monte-carlo` (ES/EN, Mulberry32 + Box-Muller, Stage-Gate, GA4 `beacon`). |
| `v1.0.1` | `2026-11-30` | `Hito 9.5e-UX` | Ampliación de rangos del simulador (`CAPEX 5.000–750.000 €`, `CF1 1.000–300.000 €`, `WACC 2–22 %`), clips y márgenes de histograma adaptativos por escala + bloque divulgativo inicial de Monte Carlo en `D6` ES/EN. |
| `v1.1.0` | `2026-11-30` | `Hito 9.5e-D5` | Piloto #2 `sim-little-kingman` (Ley de Little + Fórmula de Kingman VUT con curva exponencial HiDPI, presets `base`/`lean`/`chaos`, invariantes `INV-SIM-9..11`) e integración en `D5` ES/EN (`2026-12-07`) + ventana estratégica Q2 2027 (Abril–Mayo) para App B2B de Simulación Cuantitativa (`Hito 9.8c`). |
| `v1.2.0` | `2026-12-01` | `Hito D7` | Piloto #3 `sim-agent-harness` (Emulador de Pista Motor V12 vs. Production Agent Harness con 5 subsistemas activables, telemetría de deriva en 5 curvas HiDPI, invariantes `INV-SIM-12..14` y puente directo `#helix-waitlist`), aprobado por `00` + `00B` para el post estrella `D7` (`2026-12-14`). |
