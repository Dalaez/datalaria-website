# 📈 Primera Auditoría Estratégica de Impacto SEO, Tráfico y Monetización (E02)

> **Autor:** [`E02-seo-impact-strategist`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-editorial/E02-seo-impact-strategist.md) · **Célula:** Dirección & Inteligencia Estratégica  
> **Fecha de Emisión:** 2026-12-05 08:27 UTC  
> **Fuentes de Verdad:** `data/pulse/private/index.json` (208 activos), `metrics.json` (GA4 + GSC 30d/prev 30d), `channel_metrics.json` (GA4 Acquisition + KeyEvents), `social_metrics.json` (Dev.to + CoderLegion APIs gratuitas), `distribution_ledger.json`, `gsc_queries.json`, `monthly_metrics.json` (15 meses) y `backlog.yaml`.  
> **Invariantes:** Cumple estrictamente `INV-PULSE-6`, `INV-PULSE-11`, `INV-PULSE-12` (`ADR-033`, coste `0 €`) y Constitución Art. 1.3 (*Separación Cerebro vs. Músculo Cuantitativo*).

---

## 1. Resumen Ejecutivo y Estado del Catálogo

| Métrica Macro | Valor Cuantitativo Real | Interpretación Estratégica E02 |
| :--- | :---: | :--- |
| **Total Activos Consolidados** | **208 activos** | 142 Posts bilingües (`117` publicados, `14` programados, `2` drafts), `10` Apps base y `21` Kits/Suites. |
| **Tráfico Acumulado Posts (30d)** | **2,251 vistas** | Cuota inglés (EN): **51.0%** · Mediana: **10.0** · $P_{75}$: **23.0**. |
| **Visibilidad Orgánica GSC (30d)** | **30,268 imp. · 159 clics** | CTR medio: **0.53%** · Posición media ponderada: **12.6** · Cuota EN (imp.): **72.6%** · Prev 30d: `14,742` imp. / `78` clics · Marca (`datalaria`): `698` imp. / `0` clics. |
| **Crecimiento Interanual (YoY)** | **+3236.7%** | De 166 vistas (2025-10) a 5,539 vistas (2026-11). |
| **Quick Wins de CTR / SERP** | **78 oportunidades** | `75` con impresiones reales GSC (`pos 4..20` o `CTR < 2.5%`) + truncamientos SERP. |
| **Canibalización de Keywords** | **2 alertas** | Consultas GSC donde `>= 2` URLs del mismo idioma compiten por impresiones. |
| **Huérfanos de Monetización** | **0 posts top** | Posts en el cuartil superior ($P_{75} \ge 23$) sin enlace ni shortcode a Kit/App. |
| **Score Promedio del Backlog** | **79.7 / 100** | 12 propuestas estratégicas evaluadas por Editorial ROI Score. |
| **Lectura Doble Capa (`00B` / `ADR-035`)** | **562 ses. externas netas** | Bruto GA4 intacto: `3,770` · Asistentes IA (GEO): **21** · Ruido excluido: `localhost` `144` + spam `69` (`aocr.org`) · Marca real GSC (sin `site:`): `57` imp. / `0` clics (`site:`: `663` imp.). |

```mermaid
flowchart TD
    A["117 Artículos Publicados\n(2,251 vistas · 30,268 imp. GSC)"] --> B{"Triaje de Impacto E02"}
    B --> C["78 Quick Wins de CTR\n(75 oportunidades GSC reales)"]
    B --> D["0 Huérfanos de Monetización\n(Cuartil Superior >= 23 vistas sin Kit)"]
    B --> E["5 Categorías Evaluadas\n(Líder: Estrategia y Operaciones (90.0%))"]
    B --> H["2 Alertas Canibalización GSC"]
    C --> F["Acción E04: Reescritura Títulos & H1 (35-95)"]
    D --> G["Acción E05: Inyección app-ref y Kits 19€"]
```

---

## 2. Rendimiento, GSC y Cobertura de Monetización por Categoría (ES vs. EN)

| Categoría Oficial | Posts | Vistas 30d | % EN (Vistas) | Imp. GSC | Clics GSC | CTR GSC | Eng. Medio | Monetizados | Cobertura % | Editorial ROI Score |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Estrategia y Operaciones** | 20 | 679 (34.0/p) | 40.9% | 2,672 | 16 | 0.60% | 13.7s | 18/20 | **90.0%** | **75.2** |
| **Pioneros y Referentes** | 14 | 349 (24.9/p) | 57.6% | 12,136 | 51 | 0.42% | 31.9s | 9/14 | **64.3%** | **66.6** |
| **Startups** | 15 | 235 (15.7/p) | 67.2% | 5,956 | 45 | 0.76% | 37.7s | 7/15 | **46.7%** | **55.0** |
| **IA, Ingeniería y Proyectos** | 56 | 834 (14.9/p) | 50.2% | 6,579 | 28 | 0.43% | 18.1s | 31/56 | **55.4%** | **51.3** |
| **Cultura Tech y Media** | 12 | 154 (12.8/p) | 59.7% | 2,925 | 19 | 0.65% | 26.1s | 6/12 | **50.0%** | **46.2** |

### Diagnóstico Estratégico de Categorías:
1. **Estrategia y Operaciones (Editorial ROI 75.2):** **34.0 vistas/post**, **2,672 impresiones GSC** (CTR **0.60%**), cuota inglés **40.9%** y **90.0%** de cobertura comercial (18/20).
2. **Pioneros y Referentes (Editorial ROI 66.6):** **24.9 vistas/post**, **12,136 impresiones GSC** (CTR **0.42%**), cuota inglés **57.6%** y **64.3%** de cobertura comercial (9/14).
3. **Startups (Editorial ROI 55.0):** **15.7 vistas/post**, **5,956 impresiones GSC** (CTR **0.76%**), cuota inglés **67.2%** y **46.7%** de cobertura comercial (7/15).

---

## 3. Matriz de Quick Wins de CTR (Top Oportunidades en Buscadores)

Artículos priorizados combinando datos reales de **Google Search Console** (impresiones, posición media y CTR) con longitud de snippet y retención en GA4:

| ID / Activo | Top Query GSC | Imp. GSC | Pos. / CTR | Vistas 30d | Tipo de Oportunidad | Título Recomendado ES (35–95 chars) |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| [`kantorovich`](kantorovich) | `leonid kantorovich` | **4,564** | `7.7` / `0.3%` | 52 | `gsc_position_4_20` | **Leonid Kantorovich: El Matemático que Desafió a Stalin con la Programación Lineal** |
| [`john_von_neumann`](john_von_neumann) | `john von neumann` | **1,900** | `11.5` / `0.4%` | 41 | `gsc_position_4_20` | **John von Neumann: Arquitectura de Computadores, Teoría de Juegos y Singularidad** |
| [`pgvector_vs_vectordb`](pgvector_vs_vectordb) | `should i use pgvector on postgres or a database with native distributed vector support for production ai?` | **2,178** | `17.2` / `0.5%` | 20 | `gsc_position_4_20` | **PostgreSQL con pgvector vs Vector DBs: Por Qué Casi Nadie Necesita Pinecone** |
| [`happyrobot`](happyrobot) | `happyrobot vs. other ai voice agents` | **1,327** | `7.4` / `0.4%` | 22 | `gsc_position_4_20` | **HappyRobot: Cómo los Agentes de Voz Autónomos Conquistaron la Logística Global** |
| [`claude_shannon`](claude_shannon) | `claude shannon` | **1,579** | `12.5` / `0.5%` | 29 | `gsc_position_4_20` | **Claude Shannon: El Hombre que Convirtió el Mundo en Bits y Definió el Futuro de la IA** |
| [`halt_and_catch_fire`](halt_and_catch_fire) | `halt and catch fire meaning` | **1,072** | `7.1` / `0.3%` | 10 | `gsc_position_4_20` | **Halt and Catch Fire: Significado, Historia y por Qué Clavó la Ingeniería de Software** |
| [`silicon_valley`](silicon_valley) | `pipernet` | **1,006** | `6.7` / `1.3%` | 39 | `gsc_position_4_20` | **Silicon Valley y el Dilema de PiperNet: La Profecía de la IA y Agentes Reales** |
| [`ravenpack`](ravenpack) | `ravenpack vs bloomberg` | **798** | `7.2` / `0.8%` | 41 | `gsc_position_4_20` | **RavenPack: De la Analítica de Noticias en Marbella al Cerebro de Wall Street** |
| [`freepik`](freepik) | `does freepik work well for mid-market companies modernizing their operations and reducing operational costs in a competitive landscape?` | **724** | `7.5` / `0.3%` | 11 | `gsc_position_4_20` | **Freepik: El Gigante que Domó la IA y Transformó las Operaciones Creativas Globales** |
| [`wallapop`](wallapop) | `wallapop` | **652** | `6.5` / `2.3%` | 22 | `gsc_position_4_20` | **Wallapop: La Ingeniería Invisible detrás del Mayor Marketplace Circular de Europa** |
| [`norbert_wiener`](norbert_wiener) | `norbert wiener` | **756** | `9.5` / `1.1%` | 76 | `gsc_position_4_20` | **Norbert Wiener: Cibernética, Feedback Loops y el Control de las Máquinas** |
| [`sdd_vs_vibe_coding`](sdd_vs_vibe_coding) | `sdd vs vibe coding` | **641** | `8.4` / `1.1%` | 42 | `gsc_position_4_20` | **SDD (Spec-Driven Development) vs. Vibe Coding: Software Robusto con IA en 2026** |

---

## 4. Auditoría de Huérfanos de Monetización (Cuartil Superior de Tráfico)

Artículos en el cuartil superior ($P_{75} \ge 23$ vistas) que actualmente no enlazan a ningún Kit de Lemon Squeezy ni a ninguna App de Datalaria:

| ID del Post | Vistas 30d | Percentil | Tipo de Puente | Destino Asignado | Shortcode / Enlace Recomendado | Justificación Estratégica E02 |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| — | — | — | — | — | — | ✅ Sin huérfanos de monetización en el cuartil superior. |

---

## 5. Priorización del Backlog Prospectivo (`Editorial ROI Score`)

Ideas de contenido futuro en `data/editorial/backlog.yaml` ordenadas determinísticamente por la fórmula de ROI editorial de `E02`:

$$\text{Editorial ROI Score} = 0.40 \times \text{Demanda SEO} + 0.35 \times \text{Fit Monetización} + 0.25 \times \text{Sinergia Ecosistema}$$

| Pos. | ID de Idea | Título Propuesto | Categoría | Target de Negocio | SEO | Mon. | Sin. | Editorial ROI |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **#1** | `idea-llm-agent-harness-car-analogy` | Por Qué un LLM Sin Harness Es un Motor V12 Sin Volante ni Frenos: Production Agent Harnesses | IA, Ingeniería y Proyectos | `helix` | 93 | 98 | 99 | **89.1** |
| **#2** | `idea-claude-subagents-sdd-contracts` | Anatomía de un Escuadrón de Subagentes con Derecho a Veto: De Prompts Frágiles a Contratos Pydantic | IA, Ingeniería y Proyectos | `helix` | 92 | 96 | 98 | **88.0** |
| **#3** | `idea-startup-altana-ai-supply-chain` | Altana AI: El Grafo de Conocimiento Global que Detecta Riesgos en Cadenas de Suministro | Startups | `pack-obs` | 88 | 98 | 96 | **82.3** |
| **#4** | `idea-monte-carlo-capex-risk` | Simulación de Monte Carlo en Excel y Python para Business Cases: Más Allá del VAN Determinista | Estrategia y Operaciones | `pack-business-case` | 82 | 95 | 88 | **81.1** |
| **#5** | `idea-startup-anysphere-cursor-sdd` | Anysphere (Cursor): Ingeniería de Software Agéntica, Ventanas de Contexto y Código Spec-First | Startups | `helix` | 96 | 90 | 88 | **81.1** |
| **#6** | `idea-pareto-multiobjective-portfolio` | Frontera Eficiente de Pareto en Priorización de Producto: Combinando RICE, DAR y Presupuesto | Estrategia y Operaciones | `suite-02` | 78 | 92 | 90 | **79.2** |
| **#7** | `idea-pioneer-goldratt-theory-of-constraints` | Eliyahu Goldratt: Teoría de las Restricciones (La Meta), Cuellos de Botella y Throughput Operativo | Pioneros y Referentes | `suite-03` | 88 | 95 | 91 | **78.4** |
| **#8** | `idea-startup-linear-product-ops` | Linear: Product Ops de Alta Velocidad, Flujos Zero-Bloat y Priorización Cuantitativa | Startups | `suite-02` | 89 | 88 | 88 | **78.0** |
| **#9** | `idea-pioneer-fred-brooks-mythical-man-month` | Frederick P. Brooks: The Mythical Man-Month, Complejidad Esencial y por qué el SDD Gana al Vibe Coding | Pioneros y Referentes | `helix` | 86 | 92 | 94 | **77.4** |
| **#10** | `idea-little-law-kingman-ops` | Ley de Little y Fórmula de Kingman en Operaciones: Por Qué Tu Backlog Colapsa al 85% de Carga | Estrategia y Operaciones | `suite-03` | 75 | 88 | 85 | **76.0** |
| **#11** | `idea-pioneer-kahneman-system1-system2` | Daniel Kahneman: Sistema 1 vs. Sistema 2, Sesgos Cognitivos y Matrices Cuantitativas de Decisión | Pioneros y Referentes | `suite-02` | 95 | 86 | 80 | **75.9** |
| **#12** | `idea-claude-shannon-information-theory` | Claude Shannon: El Padre de la Teoría de la Información, la Entropía en LLMs y el Malabarista del Bell Labs | Pioneros y Referentes | `flashcards` | 85 | 75 | 82 | **69.5** |

---

## 6. Impacto Editorial de Lanzamientos de Apps, Versiones y Kits B2B (Gobernanza Scriba)

> **Invariantes SDD:** Supervisión determinista de estrenos (`initial_launch`, `kit_launch`) y versiones evolutivas (`version_upgrade`, `kit_edition`).  
> **Balance General:** 66 activos evaluados · **15 alerta(s) de release silenciosa** · 3 cobertura(s) programada(s) · 46 cubierto(s) al 100%.

| Activo / ID | Tipo & Versión | Fecha Estreno | Estado Portal | Posts | Último Post | Vistas 30d | Cobertura Scriba | Acción Recomendada |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `flashcards-v2.1.0` | `version_upgrade` (v2.1.0) | 2026-11-06 | `published` | 2 | 2026-06-21 | 34 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.1.0 (2026-11-06) posterior al último post (2026-06-21); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `flashcards-v2.0.0` | `version_upgrade` (v2.0.0) | 2026-11-06 | `published` | 2 | 2026-06-21 | 34 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.0.0 (2026-11-06) posterior al último post (2026-06-21); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `weather-v3.3.0` | `version_upgrade` (v3.3.0) | 2026-11-13 | `published` | 5 | 2025-12-06 | 27 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v3.3.0 (2026-11-13) posterior al último post (2025-12-06); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `weather-v3.2.0` | `version_upgrade` (v3.2.0) | 2026-11-13 | `published` | 5 | 2025-12-06 | 27 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v3.2.0 (2026-11-13) posterior al último post (2025-12-06); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `weather-v3.1.0` | `version_upgrade` (v3.1.0) | 2026-11-09 | `published` | 5 | 2025-12-06 | 27 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v3.1.0 (2026-11-09) posterior al último post (2025-12-06); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `weather-v3.0.0` | `version_upgrade` (v3.0.0) | 2026-11-08 | `published` | 5 | 2025-12-06 | 27 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v3.0.0 (2026-11-08) posterior al último post (2025-12-06); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `weather-v2.0.0` | `version_upgrade` (v2.0.0) | 2026-11-08 | `published` | 5 | 2025-12-06 | 27 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.0.0 (2026-11-08) posterior al último post (2025-12-06); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `snake-v2.3.0` | `version_upgrade` (v2.3.0) | 2026-11-07 | `published` | 1 | 2026-02-14 | 17 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.3.0 (2026-11-07) posterior al último post (2026-02-14); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `snake-v2.2.0` | `version_upgrade` (v2.2.0) | 2026-11-07 | `published` | 1 | 2026-02-14 | 17 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.2.0 (2026-11-07) posterior al último post (2026-02-14); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `snake-v2.1.0` | `version_upgrade` (v2.1.0) | 2026-11-07 | `published` | 1 | 2026-02-14 | 17 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.1.0 (2026-11-07) posterior al último post (2026-02-14); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `snake-v2.0.0` | `version_upgrade` (v2.0.0) | 2026-11-07 | `published` | 1 | 2026-02-14 | 17 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.0.0 (2026-11-07) posterior al último post (2026-02-14); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `maths-v2.3.0` | `version_upgrade` (v2.3.0) | 2026-11-06 | `published` | 1 | 2025-09-11 | 0 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.3.0 (2026-11-06) posterior al último post (2025-09-11); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `maths-v2.2.0` | `version_upgrade` (v2.2.0) | 2026-11-06 | `published` | 1 | 2025-09-11 | 0 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.2.0 (2026-11-06) posterior al último post (2025-09-11); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `maths-v2.1.0` | `version_upgrade` (v2.1.0) | 2026-11-05 | `published` | 1 | 2025-09-11 | 0 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.1.0 (2026-11-05) posterior al último post (2025-09-11); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `maths-v2.0.0` | `version_upgrade` (v2.0.0) | 2026-11-05 | `published` | 1 | 2025-09-11 | 0 | 🔴 Alerta Silenciosa | Alerta de release silenciosa: versión v2.0.0 (2026-11-05) posterior al último post (2025-09-11); encargar a E03 nuevo post o destacar en Brevo Newsletter 2.0. |
| `reading` | `initial_launch` (v1.1.0) | 2026-12-16 | `scheduled` | 0 | Ninguno | 0 | 🟡 Lanzamiento Pendiente | Lanzamiento programado el 2026-12-16: coordinar con E01/E03 redacción anticipada de tutorial o post guía. |
| `pack-obs` | `kit_launch` (v2.0.0) | 2026-12-09 | `scheduled` | 0 | Ninguno | 0 | 🟡 Lanzamiento Pendiente | Lanzamiento programado el 2026-12-09: coordinar con E01/E03 redacción anticipada de tutorial o post guía. |
| `pack-sdd` | `kit_launch` (v1.0.0) | 2027-01-12 | `scheduled` | 5 | 2026-11-11 | 106 | 🟢 Cobertura Programada | Campaña programada: coordinar con E06 sindicación omnicanal para el estreno el 2027-01-12. |
| `suite-sdd` | `kit_launch` (v1.0.0) | 2027-01-12 | `scheduled` | 3 | 2026-11-11 | 105 | 🟢 Cobertura Programada | Campaña programada: coordinar con E06 sindicación omnicanal para el estreno el 2027-01-12. |
| `helix` | `initial_launch` (v1.0.0) | 2027-01-12 | `scheduled` | 5 | Ninguno | 4 | 🟢 Cobertura Programada | Campaña programada: coordinar con E06 sindicación omnicanal para el estreno el 2027-01-12. |
| `obs-management` | `initial_launch` (v2.0.0) | 2026-05-17 | `published` | 25 | 2026-12-05 | 535 | ✅ Cubierto | Activo cubierto con 25 post(s) en producción (535 vistas/30d). |
| `obs-management-v2.0.0` | `version_upgrade` (v2.0.0) | 2026-11-22 | `published` | 25 | 2026-12-05 | 535 | ✅ Cubierto | Versión v2.0.0 respaldada por los artículos de la serie. |
| `obs-management-v1.0.1` | `version_upgrade` (v1.0.1) | 2026-10-24 | `published` | 25 | 2026-12-05 | 535 | ✅ Cubierto | Versión v1.0.1 respaldada por los artículos de la serie. |
| `pulse` | `initial_launch` (v1.6.0) | 2026-11-18 | `published` | 9 | 2026-12-02 | 423 | ✅ Cubierto | Activo cubierto con 9 post(s) en producción (423 vistas/30d). |
| `pulse-v1.6.0` | `version_upgrade` (v1.6.0) | 2026-11-24 | `published` | 9 | 2026-12-02 | 423 | ✅ Cubierto | Versión v1.6.0 respaldada por los artículos de la serie. |
| `pulse-v1.5.0` | `version_upgrade` (v1.5.0) | 2026-11-23 | `published` | 9 | 2026-12-02 | 423 | ✅ Cubierto | Versión v1.5.0 respaldada por los artículos de la serie. |
| `pack-pulse` | `kit_launch` (v1.0.0) | 2026-11-18 | `published` | 5 | 2026-11-29 | 377 | ✅ Cubierto | Activo cubierto con 5 post(s) en producción (377 vistas/30d). |
| `suite-02` | `kit_launch` (v1.0.0) | 2026-11-08 | `published` | 7 | 2026-11-08 | 206 | ✅ Cubierto | Activo cubierto con 7 post(s) en producción (206 vistas/30d). |
| `pack-business-case` | `kit_launch` (v1.0.0) | 2026-11-08 | `published` | 4 | 2026-11-21 | 158 | ✅ Cubierto | Activo cubierto con 4 post(s) en producción (158 vistas/30d). |
| `pack-stock` | `kit_launch` (v1.0.0) | 2026-11-26 | `published` | 1 | 2026-11-26 | 97 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (97 vistas/30d). |
| `suite-01` | `kit_launch` (v1.0.0) | 2026-11-01 | `published` | 3 | 2026-11-01 | 75 | ✅ Cubierto | Activo cubierto con 3 post(s) en producción (75 vistas/30d). |
| `pack-rice` | `kit_launch` (v1.0.0) | 2026-11-05 | `published` | 1 | 2026-11-05 | 64 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (64 vistas/30d). |
| `suite-03` | `kit_launch` (v1.0.0) | 2026-11-30 | `published` | 3 | 2026-12-05 | 52 | ✅ Cubierto | Activo cubierto con 3 post(s) en producción (52 vistas/30d). |
| `pack-raci` | `kit_launch` (v1.0.0) | 2026-11-12 | `published` | 1 | 2026-11-12 | 43 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (43 vistas/30d). |
| `pack-amfe` | `kit_launch` (v1.0.0) | 2026-11-16 | `published` | 1 | 2026-11-16 | 43 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (43 vistas/30d). |
| `pack-evm` | `kit_launch` (v1.0.0) | 2026-11-23 | `published` | 1 | 2026-11-23 | 43 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (43 vistas/30d). |
| `mega-bundle` | `kit_launch` (v1.0.0) | 2026-12-03 | `published` | 1 | 2026-12-03 | 35 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (35 vistas/30d). |
| `flashcards` | `initial_launch` (v2.1.0) | 2025-10-17 | `published` | 2 | 2026-06-21 | 34 | ✅ Cubierto | Activo cubierto con 2 post(s) en producción (34 vistas/30d). |
| `weather` | `initial_launch` (v3.3.3) | 2025-10-25 | `published` | 5 | 2025-12-06 | 27 | ✅ Cubierto | Activo cubierto con 5 post(s) en producción (27 vistas/30d). |
| `weather-v1.0.0` | `version_upgrade` (v1.0.0) | 2025-12-06 | `published` | 5 | 2025-12-06 | 27 | ✅ Cubierto | Versión v1.0.0 respaldada por los artículos de la serie. |
| `weather-v0.3.0` | `version_upgrade` (v0.3.0) | 2025-11-15 | `published` | 5 | 2025-12-06 | 27 | ✅ Cubierto | Versión v0.3.0 respaldada por los artículos de la serie. |
| `weather-v0.2.0` | `version_upgrade` (v0.2.0) | 2025-11-08 | `published` | 5 | 2025-12-06 | 27 | ✅ Cubierto | Versión v0.2.0 respaldada por los artículos de la serie. |
| `weather-v0.1.0` | `version_upgrade` (v0.1.0) | 2025-10-31 | `published` | 5 | 2025-12-06 | 27 | ✅ Cubierto | Versión v0.1.0 respaldada por los artículos de la serie. |
| `pack-dar` | `kit_launch` (v1.0.0) | 2026-11-02 | `published` | 1 | 2026-11-02 | 25 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (25 vistas/30d). |
| `lifeops` | `initial_launch` (v1.2.0) | 2026-09-19 | `published` | 7 | 2026-10-28 | 24 | ✅ Cubierto | Activo cubierto con 7 post(s) en producción (24 vistas/30d). |
| `lifeops-v1.1.1` | `version_upgrade` (v1.1.1) | 2026-10-27 | `published` | 7 | 2026-10-28 | 24 | ✅ Cubierto | Versión v1.1.1 respaldada por los artículos de la serie. |
| `lifeops-v1.1.0` | `version_upgrade` (v1.1.0) | 2026-10-27 | `published` | 7 | 2026-10-28 | 24 | ✅ Cubierto | Versión v1.1.0 cubierta con artículo propio publicado (app-lifeops_part6_analytics_dashboard_360). |
| `lifeops-v1.0.1` | `version_upgrade` (v1.0.1) | 2026-10-24 | `published` | 7 | 2026-10-28 | 24 | ✅ Cubierto | Versión v1.0.1 respaldada por los artículos de la serie. |
| `lifeops-v0.4.0` | `version_upgrade` (v0.4.0) | 2026-08-31 | `published` | 7 | 2026-10-28 | 24 | ✅ Cubierto | Versión v0.4.0 respaldada por los artículos de la serie. |
| `lifeops-v0.3.0` | `version_upgrade` (v0.3.0) | 2026-08-30 | `published` | 7 | 2026-10-28 | 24 | ✅ Cubierto | Versión v0.3.0 respaldada por los artículos de la serie. |
| `lifeops-v0.1.0` | `version_upgrade` (v0.1.0) | 2026-08-29 | `published` | 7 | 2026-10-28 | 24 | ✅ Cubierto | Versión v0.1.0 respaldada por los artículos de la serie. |
| `pack-mckinsey` | `kit_launch` (v1.0.0) | 2026-10-29 | `published` | 1 | 2026-10-29 | 24 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (24 vistas/30d). |
| `pack-pert` | `kit_launch` (v1.0.0) | 2026-11-19 | `published` | 1 | 2026-11-19 | 22 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (22 vistas/30d). |
| `pack-dafo` | `kit_launch` (v1.0.0) | 2026-10-19 | `published` | 1 | 2026-10-13 | 19 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (19 vistas/30d). |
| `pack-bcg` | `kit_launch` (v1.0.0) | 2026-10-26 | `published` | 1 | 2026-10-26 | 18 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (18 vistas/30d). |
| `snake` | `initial_launch` (v2.3.1) | 2026-02-14 | `published` | 1 | 2026-02-14 | 17 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (17 vistas/30d). |
| `snake-v0.5.0` | `version_upgrade` (v0.5.0) | 2026-02-01 | `published` | 1 | 2026-02-14 | 17 | ✅ Cubierto | Versión v0.5.0 respaldada por los artículos de la serie. |
| `snake-v0.1.0` | `version_upgrade` (v0.1.0) | 2026-01-20 | `published` | 1 | 2026-02-14 | 17 | ✅ Cubierto | Versión v0.1.0 respaldada por los artículos de la serie. |
| `pack-porter` | `kit_launch` (v1.0.0) | 2026-10-21 | `published` | 1 | 2026-10-19 | 13 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (13 vistas/30d). |
| `pack-pestel` | `kit_launch` (v1.0.0) | 2026-10-22 | `published` | 1 | 2026-10-22 | 7 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (7 vistas/30d). |
| `conversor` | `initial_launch` (v2.1.0) | 2025-10-04 | `published` | 1 | 2025-10-04 | 6 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (6 vistas/30d). |
| `conversor-v0.5.0` | `version_upgrade` (v0.5.0) | 2025-09-28 | `published` | 1 | 2025-10-04 | 6 | ✅ Cubierto | Versión v0.5.0 respaldada por los artículos de la serie. |
| `conversor-v0.1.0` | `version_upgrade` (v0.1.0) | 2025-09-20 | `published` | 1 | 2025-10-04 | 6 | ✅ Cubierto | Versión v0.1.0 respaldada por los artículos de la serie. |
| `maths` | `initial_launch` (v2.3.0) | 2025-09-11 | `published` | 1 | 2025-09-11 | 0 | ✅ Cubierto | Activo cubierto con 1 post(s) en producción (0 vistas/30d). |
| `maths-v0.5.0` | `version_upgrade` (v0.5.0) | 2025-09-05 | `published` | 1 | 2025-09-11 | 0 | ✅ Cubierto | Versión v0.5.0 respaldada por los artículos de la serie. |
| `maths-v0.1.0` | `version_upgrade` (v0.1.0) | 2025-08-28 | `published` | 1 | 2025-09-11 | 0 | ✅ Cubierto | Versión v0.1.0 respaldada por los artículos de la serie. |

---

## 7. Auditoría de Canibalización de Keywords (GSC)

Consultas reales de Search Console donde `>= 2` URLs del mismo idioma compiten por impresiones:

| Query | Idioma | Imp. Totales | Clics | URLs en Competencia (Top 3) | Acción Recomendada E02 |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `datalaria.com` | `en` | **42** | 0 | `/en/about` (7 imp, pos 5.6) · `/en/posts` (7 imp, pos 3.1) · `/en/posts/freepik` (6 imp, pos 5.0) | Consolidar intención en /en/about con enlaces internos desde las URLs secundarias o diferenciar ángulo/H1. |
| `rebeca minguela` | `en` | **27** | 1 | `/en/posts/clarity_ai` (26 imp, pos 9.9) · `/en` (1 imp, pos 9.0) | Consolidar intención en /en/posts/clarity_ai con enlaces internos desde las URLs secundarias o diferenciar ángulo/H1. |

---

## 8. Rendimiento por Canal de Adquisición (ES vs. EN) — Coste 0 € (`ADR-033`)

> **Política `INV-PULSE-12`:** Atribución unificada vía GA4 Acquisition + UTMs (`linkedin`, `x`, `devto`, `coderlegion`, `newsletter`, `google_organic`, `direct`). **X/Twitter nativo permanece en stand-by (coste `0 €`)**; **LinkedIn cubre exclusivamente la Página de Empresa**.

| Canal Canónico | Sesiones 30d | ES / EN | % EN | Δ 30d | Eng. Rate % | Eng. Medio | Eventos Clave | Conv. % |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`direct`** | **2,995** | 1362 / 1605 | 54.1% | +156.6% | 18.0% | 7.6s | 4 | 0.13% |
| **`other`** | **325** | 211 / 112 | 34.7% | +100.6% | 54.2% | 23.8s | 3 | 0.92% |
| **`google_organic`** | **293** | 137 / 156 | 53.2% | +102.1% | 49.1% | 47.3s | 0 | 0.00% |
| **`x`** | **62** | 39 / 23 | 37.1% | +500.0% | 80.6% | 8.8s | 0 | 0.00% |
| **`linkedin`** | **47** | 21 / 26 | 55.3% | -33.8% | 78.7% | 10.2s | 0 | 0.00% |
| **`coderlegion`** | **36** | 11 / 25 | 69.4% | +500.0% | 91.7% | 6.8s | 0 | 0.00% |
| **`newsletter`** | **11** | 10 / 1 | 9.1% | +266.7% | 54.5% | 1.8s | 0 | 0.00% |
| **`devto`** | **1** | 1 / 0 | 0.0% | +100.0% | 100.0% | 16.0s | 0 | 0.00% |

### 🏆 Ganadores Ocultos por Canal (Candidatos a Ola de Reciclaje +21d en `E06`)

| Activo / ID | Canal | Sesiones 30d | Eng. Medio | Eventos Clave | Acción Recomendada E06 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| — | — | 0 | 0.0s | 0 | ✅ Sin ganadores ocultos pendientes con umbral (`>= 45s` o conv., `< 30` sesiones). |

### 🕵️ Alertas de *Dark Social* / Fuga de Atribución UTM

| Tipo Alerta | Severidad | Despacho / Canal | Direct Actual vs. Base | Pico % | Acción Recomendada |
| :--- | :---: | :--- | :---: | :---: | :--- |
| `dark_social_spike` | 🔴 Alta | `magnific-ai-2026-11-21-wave1-es-native` | 206 vs. 126.0 | **+63.5%** | Pico +64% de tráfico (direct) tras despacho 'magnific-ai-2026-11-21-wave1-es-native' con solo 3 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `magnific-ai-2026-11-21-wave2-en-native` | 206 vs. 126.0 | **+63.5%** | Pico +64% de tráfico (direct) tras despacho 'magnific-ai-2026-11-21-wave2-en-native' con solo 3 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `magnific-ai-2026-11-21-wave3a-es-devto` | 206 vs. 126.0 | **+63.5%** | Pico +64% de tráfico (direct) tras despacho 'magnific-ai-2026-11-21-wave3a-es-devto' con solo 0 sesiones UTM en [devto]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `magnific-ai-2026-11-21-wave3b-en-syndication` | 206 vs. 126.0 | **+63.5%** | Pico +64% de tráfico (direct) tras despacho 'magnific-ai-2026-11-21-wave3b-en-syndication' con solo 0 sesiones UTM en [devto,coderlegion]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part2-2026-11-22-wave1-es-native` | 206 vs. 126.0 | **+63.5%** | Pico +64% de tráfico (direct) tras despacho 'pulse-part2-2026-11-22-wave1-es-native' con solo 2 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part2-2026-11-22-wave2-en-native` | 206 vs. 126.0 | **+63.5%** | Pico +64% de tráfico (direct) tras despacho 'pulse-part2-2026-11-22-wave2-en-native' con solo 2 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part2-2026-11-22-wave3a-es-devto` | 206 vs. 126.0 | **+63.5%** | Pico +64% de tráfico (direct) tras despacho 'pulse-part2-2026-11-22-wave3a-es-devto' con solo 0 sesiones UTM en [devto]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part2-2026-11-22-wave3b-en-syndication` | 226 vs. 126.0 | **+79.4%** | Pico +79% de tráfico (direct) tras despacho 'pulse-part2-2026-11-22-wave3b-en-syndication' con solo 0 sesiones UTM en [devto,coderlegion]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `evm-2026-11-23-2026-11-23-wave2-en-native` | 226 vs. 126.0 | **+79.4%** | Pico +79% de tráfico (direct) tras despacho 'evm-2026-11-23-2026-11-23-wave2-en-native' con solo 0 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part3-2026-11-25-wave3a-es-devto` | 438 vs. 126.0 | **+247.6%** | Pico +248% de tráfico (direct) tras despacho 'pulse-part3-2026-11-25-wave3a-es-devto' con solo 0 sesiones UTM en [devto]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part3-2026-11-25-wave3b-en-syndication` | 438 vs. 126.0 | **+247.6%** | Pico +248% de tráfico (direct) tras despacho 'pulse-part3-2026-11-25-wave3b-en-syndication' con solo 0 sesiones UTM en [devto,coderlegion]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `stock-rop-2026-11-26-wave2-en-native` | 438 vs. 126.0 | **+247.6%** | Pico +248% de tráfico (direct) tras despacho 'stock-rop-2026-11-26-wave2-en-native' con solo 5 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `stock-rop-2026-11-26-wave3a-es-devto` | 447 vs. 126.0 | **+254.8%** | Pico +255% de tráfico (direct) tras despacho 'stock-rop-2026-11-26-wave3a-es-devto' con solo 0 sesiones UTM en [devto]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `stock-rop-2026-11-26-wave3b-en-syndication` | 447 vs. 126.0 | **+254.8%** | Pico +255% de tráfico (direct) tras despacho 'stock-rop-2026-11-26-wave3b-en-syndication' con solo 0 sesiones UTM en [devto,coderlegion]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part5-2026-12-02-wave2-en-native` | 249 vs. 126.0 | **+97.6%** | Pico +98% de tráfico (direct) tras despacho 'pulse-part5-2026-12-02-wave2-en-native' con solo 8 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part5-2026-12-02-wave3a-es-devto` | 249 vs. 126.0 | **+97.6%** | Pico +98% de tráfico (direct) tras despacho 'pulse-part5-2026-12-02-wave3a-es-devto' con solo 0 sesiones UTM en [devto]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `pulse-part5-2026-12-02-wave3b-en-syndication` | 343 vs. 126.0 | **+172.2%** | Pico +172% de tráfico (direct) tras despacho 'pulse-part5-2026-12-02-wave3b-en-syndication' con solo 0 sesiones UTM en [devto,coderlegion]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `executive-packs-2026-12-03-wave2-en-native` | 343 vs. 126.0 | **+172.2%** | Pico +172% de tráfico (direct) tras despacho 'executive-packs-2026-12-03-wave2-en-native' con solo 4 sesiones UTM en [linkedin,x]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `executive-packs-2026-12-03-wave3a-es-devto` | 343 vs. 126.0 | **+172.2%** | Pico +172% de tráfico (direct) tras despacho 'executive-packs-2026-12-03-wave3a-es-devto' con solo 0 sesiones UTM en [devto]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `dark_social_spike` | 🔴 Alta | `executive-packs-2026-12-03-wave3b-en-syndication` | 224 vs. 126.0 | **+77.8%** | Pico +78% de tráfico (direct) tras despacho 'executive-packs-2026-12-03-wave3b-en-syndication' con solo 0 sesiones UTM en [devto,coderlegion]. Verificar UTMs ADR-033 en enlaces compartidos. |
| `high_direct_share` | 🟡 Media | `linkedin,x,devto,coderlegion` | 2995 vs. 1167.0 | **+156.6%** | Tráfico directo creció +157% (79.4% del total) mientras atribución social UTM es 3.9%. Auditar enlaces manuales en bio/comentarios. |

### 🌐 Embudo Nativo Comunidades Tech & PTR (Dev.to + CoderLegion + LinkedIn Empresa — Coste 0 €)

| Plataforma | Estado Conector | Publicaciones (Emparejadas) | Vistas / Impresiones | Clics / CTR Nativo | Reacciones / Coment. | Sesiones GA4 (30d) | PTR % (Traspaso) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`devto`** | `ok` | 226 (112) | **11,605** | — | 123 / 34 | 1 | **0.01%** |
| **`coderlegion`** | `ok` | 7 (7) | **390** | — | 0 / 1 | 36 | **9.23%** |
| **`linkedin_company`** | `unavailable` | 0 (0) | **0** | — | 0 / 0 | 47 | **0.00%** |
| **`x`** | `standby_zero_cost` | — | *Stand-by 0 €* | — | — | 62 | *Solo GA4+UTM* |

*Nota LinkedIn Empresa:* Alcance exclusivo de **Página de Empresa** (`LINKEDIN_COMPANY_ID`) · **0 seguidores** · Cero perfiles personales ni scraping (`INV-PULSE-12`).
*Nota X / Twitter:* Atribución nativa en stand-by por política de coste 0 € (API de pago suspendida); tráfico medido exclusivamente vía GA4 Acquisition + UTMs (`Hito 7.11`).

### 🚨 Alertas de Fuga de Traspaso (`>= 300` vistas nativas con `PTR < 2.0%`)

| Activo / ID | Plataforma | Vistas Nativas | Reacciones / Coment. | Sesiones GA4 | PTR % | Acción Recomendada E06 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [`edsger_dijkstra`](edsger_dijkstra) | `devto` | **2,300** | 0 / 0 | 0 | **0.00%** | Fuga de traspaso en devto (2,300 vistas nativas, solo 0 sesiones GA4 · PTR 0.00%): insertar en el primer 25% del post sindicado un CTA interactivo al Sandbox/Calculadora en vivo (`utm_content=inline_sandbox_cta`). |
| [`ia_agents_part7`](ia_agents_part7) | `devto` | **699** | 10 / 1 | 0 | **0.00%** | Fuga de traspaso en devto (699 vistas nativas, solo 0 sesiones GA4 · PTR 0.00%): insertar en el primer 25% del post sindicado un CTA interactivo al Sandbox/Calculadora en vivo (`utm_content=inline_sandbox_cta`). |
| [`ia_agents_part6`](ia_agents_part6) | `devto` | **345** | 1 / 1 | 0 | **0.00%** | Fuga de traspaso en devto (345 vistas nativas, solo 0 sesiones GA4 · PTR 0.00%): insertar en el primer 25% del post sindicado un CTA interactivo al Sandbox/Calculadora en vivo (`utm_content=inline_sandbox_cta`). |
| [`ia_agents_part9`](ia_agents_part9) | `devto` | **323** | 6 / 0 | 0 | **0.00%** | Fuga de traspaso en devto (323 vistas nativas, solo 0 sesiones GA4 · PTR 0.00%): insertar en el primer 25% del post sindicado un CTA interactivo al Sandbox/Calculadora en vivo (`utm_content=inline_sandbox_cta`). |
| [`ia_agents_part8`](ia_agents_part8) | `devto` | **313** | 11 / 0 | 0 | **0.00%** | Fuga de traspaso en devto (313 vistas nativas, solo 0 sesiones GA4 · PTR 0.00%): insertar en el primer 25% del post sindicado un CTA interactivo al Sandbox/Calculadora en vivo (`utm_content=inline_sandbox_cta`). |

### 🛡️ Escudo Anti-Canibalización Canónica (`>= 500` vistas nativas y `0` imp. GSC tras `> 21d`)

| Activo / ID | Plataforma | Vistas Nativas | Imp. GSC (30d) | Días Publicado | URL Canónica | Acción Recomendada E02 / E06 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| — | — | 0 | 0 | 0d | — | ✅ Sin alertas de canibalización canónica externa (`>= 500` vistas con `0` imp. GSC). |

---

## 9. Plan de Acción Inmediato y Relevo Editorial

1. **Relevo a `E04-bilingual-seo-editor`:** Optimizar los **12 Quick Wins prioritarios** (liderados por `kantorovich` con `4,564` imp. GSC), ajustando títulos/meta-descriptions a las queries reales detectadas.
2. **Relevo a `E05-content-monetizer`:** Resolver los **0 huérfanos de monetización** actuales e impulsar la cobertura en categorías con alta tracción orgánica y bajo ratio comercial.
3. **Relevo a `E06-social-syndicator`:** Reciclar los **0 ganadores ocultos por canal**, corregir las **5 fugas de traspaso PTR**, revisar las **0 alertas del escudo canónico** y auditar las **21 alertas de Dark Social** garantizando UTMs `ADR-033`.
4. **Relevo a `E01-editorial-orchestrator` / `E03-technical-writer`:** Atender las **15 alertas de releases silenciosas** y resolver las **2 alertas de canibalización** en el calendario de las Oleadas Semanales.
5. **Priorización en Backlog (`data/editorial/backlog.yaml`):** Lanzar `idea-llm-agent-harness-car-analogy` (ROI 89.1) y `idea-claude-subagents-sdd-contracts` (ROI 88.0).
