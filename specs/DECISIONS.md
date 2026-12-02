# Registro de Decisiones de Arquitectura (ADR Log — Datalaria SDD)

> **Propósito:** Mantener la memoria histórica de **por qué** se tomaron las decisiones clave de arquitectura en Datalaria. Esto evita que en futuras sesiones un humano o un agente de IA proponga revertir patrones ya evaluados y descartados.

---

## ADR-001: Adopción de Spec-Driven Development (SDD) Agnóstico del Modelo
- **Fecha:** 2026-10-24
- **Estado:** Aceptado
- **Contexto:** La plataforma Datalaria se desarrolla utilizando múltiples asistentes agénticos de vanguardia (principalmente Google Antigravity con Gemini 4 Argon y agentes basados en Claude). El crecimiento orgánico previo generó código heterogéneo sin una fuente única de verdad.
- **Decisión:** Adoptar una arquitectura estricta **Spec-First** centralizada en `/specs/`, con [`AGENTS.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/AGENTS.md) como punto de entrada universal y [`CLAUDE.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/CLAUDE.md) como puntero ligero. Ningún código de producción se modifica sin actualizar antes su `spec.md`.
- **Consecuencias:** Coherencia total entre sesiones y entre distintos modelos de IA; reducción drástica de regresiones y alucinaciones arquitectónicas.

---

## ADR-002: Expulsión del Código Fuente Backend fuera de `/static/`
- **Fecha:** 2026-10-24
- **Estado:** En ejecución (Completado para LifeOps e Hito 2.1 Obs-Management; pendiente cuarentena Fase 3)
- **Contexto:** Durante la auditoría inicial ([`00-ecosystem-audit.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/audit/00-ecosystem-audit.md)) se detectó que proyectos backend en Python (`project-ops`, `sop-pipeline`, `obs-management`), junto con esquemas `.sql` y archivos `.env`, residían dentro de `static/apps/`. Hugo copia todo el contenido de `static/` al directorio público `public/`.
- **Decisión:** Mover todo código fuente de aplicaciones a un directorio raíz `/apps/<app-slug>/`. El directorio `/static/apps/` queda restringido exclusivamente a artefactos frontend compilados (`dist/`) y activos estáticos puros.
- **Consecuencias:** Eliminación del riesgo de filtración de código propietario y credenciales en despliegues de Netlify; separación limpia entre código fuente y artefactos de distribución.

---

## ADR-003: Patrón de Monetización y Ejecución "Dual-Mode" (Executive Sandbox + Live Engine)
- **Fecha:** 2026-10-24
- **Estado:** Aceptado
- **Contexto:** Algunas aplicaciones B2B (como `obs-management`) apuntaban a `http://localhost:8001` en su HTML estático, mostrando un error `OFFLINE` a los visitantes reales de `datalaria.com`. Además, mantener múltiples servidores backend encendidos 24/7 para tráfico exploratorio es costoso, pero las apps necesitan demostrar valor inmediato para vender los *Executive Decision Packs* de Lemon Squeezy.
- **Decisión:** Todas las aplicaciones B2B implementarán dos modos:
  1. **Modo Sandbox (Por defecto en web pública):** Funciona 100% en el navegador sin requerir backend activo ni login, utilizando datos ejecutivos pre-calculados o motores deterministas ligeros en cliente, e integrando un banner contextual de compra del *Executive Pack* en Lemon Squeezy.
  2. **Modo Live Engine / Pro:** Conecta con el backend FastAPI + Supabase + IA Agéntica cuando el usuario se autentica o conecta su entorno.
- **Consecuencias:** Cero pantallas rotas en producción, latencia cero para visitantes del blog, coste de infraestructura controlado y embudo de conversión directo hacia Lemon Squeezy.

---

## ADR-004: Consolidación de Persistencia en un Único Proyecto Supabase Multi-Esquema
- **Fecha:** 2026-10-24
- **Estado:** Aceptado
- **Contexto:** Existían referencias a múltiples proyectos de Supabase distintos (`wkbmxekmofrjtcsyytrv` en LifeOps, `wxwnbzmbzztegcdzrxbg` en Neon Snake, e instancias por `.env` en las demás apps).
- **Decisión:** Consolidar todas las aplicaciones en un único cluster Supabase (`datalaria-core`), aislando los dominios mediante esquemas de PostgreSQL (`lifeops`, `pmo_analytics`, `sop_engine`, `obs_radar`, `arcade`) con políticas RLS estrictas.
- **Consecuencias:** SSO unificado para el usuario en todas las apps de Datalaria, administración centralizada de backups/secretos y prevención de pausas por inactividad en planes gratuitos dispersos.

---

## ADR-005: Congelación ("Feature Freeze") de Micro-Apps Legacy
- **Fecha:** 2026-10-24
- **Estado:** Aceptado
- **Contexto:** Las utilidades iniciales (`conversor`, `maths`, `flashcards`, `snake`) están construidas con HTML duplicado por idioma (`/es/`, `/en/`) y Tailwind por CDN. Su valor de negocio B2B es nulo o marginal frente al esfuerzo de migrarlas a SDD.
- **Decisión:** Clasificarlas como **No Migrables (Frozen Legacy)**. Se mantienen sus rutas estáticas para no romper enlaces entrantes ni SEO histórico, pero se reubican visualmente en una sección secundaria (*"Open Lab & Arcade"*) dentro de `/apps/`, reservando la cabecera del catálogo para las Suites Ejecutivas y Operativas.
- **Consecuencias:** Foco del 100% de la capacidad de ingeniería en activos monetizables B2B y mejora sustancial de la percepción de marca C-Level.

---

## ADR-006: Sincronización Estricta entre Publicación Editorial y Catálogo de Apps (`Post ⇔ App`)
- **Fecha:** 2026-10-24
- **Estado:** Aceptado
- **Contexto:** Al cruzar las carpetas de `/static/apps/` con los artículos de `/content/*/posts/`, se comprobó que existen exactamente **7 aplicaciones publicadas en la web** (`lifeops`, `obs-management`, `snake`, `weather`, `flashcards`, `conversor`, `maths`), todas respaldadas por artículos con `draft: false`. En cambio, `project-ops` tiene sus artículos en borrador (`draft: true`) y `sop-pipeline` solo enlazaba a un Google Colab externo, pero sus archivos `.py` y `.env` estaban alojados dentro de `static/apps/`.
- **Decisión:**
  1. **Prioridad Exclusiva en las 7 Apps Activas:** Ejecutar todo el ciclo de consolidación SDD primero sobre las 7 aplicaciones que hoy están publicitadas en la web (empezando por `lifeops`, `obs-management` y `weather`, y congelando `snake`, `flashcards`, `conversor` y `maths`).
  2. **Cuarentena de Incubación para Apps Inéditas:** `project-ops` y `sop-pipeline` no se migran ni se publican ahora; únicamente se retiran sus archivos Python/SQL/env de `static/apps/` por higiene de seguridad y pasan a la **Fase 4 (Incubadora de Nuevos Lanzamientos)** para ser revisadas, validadas y estrenadas bajo SDD cuando se publiquen sus posts.
- **Consecuencias:** Cero trabajo prematuro sobre apps aún no validadas funcionalmente por el autor, eliminación inmediata de código inédito expuesto en `/static/` y alineación total entre el blog editorial y el catálogo de aplicaciones.

---

## ADR-007: Fichas de App Data-Driven con Historial Evolutivo (`apps-showcase`)
- **Fecha:** 2026-10-24
- **Estado:** Implementado (Completado en Hitos 1.3, 1.4, 2.1 y 2.2)
- **Contexto:** El listado `/apps/` actual es HTML embebido en `content/*/apps/_index.md` con tarjetas de solo icono y texto, duplicado por idioma. No existe un lugar donde el usuario vea objetivos, diseño, tecnologías ni la evolución de cada App, y los posts enlazan directamente a la App sin contexto.
- **Decisión:**
  1. Una **ficha por App** en `/{lang}/apps/<slug>/` (page bundle Hugo) con layout común `layouts/apps/single.html`.
  2. **Metadatos en `data/apps/<slug>.yaml`** (bilingüe en un único fichero) como fuente única para ficha, tarjeta y shortcode de posts.
  3. **Tarjetas visuales con captura** en el listado, agrupadas por `tier` (flagship / b2b / lab).
  4. **Shortcode `app-ref`** en los posts de referencia para enlazar a la ficha.
  5. **Validación en build** (campos obligatorios, posts existentes, versión coherente).
- **Alternativas descartadas:**
  - *Front matter por idioma en cada `index.md`:* duplicaría el changelog y las tecnologías en ES y EN → desincronización garantizada.
  - *Generar las fichas desde `spec.md`:* acopla documentación de ingeniería (con deuda y riesgos internos) a contenido público.
  - *Página única con todas las Apps en acordeón:* peor SEO y sin URL compartible por App.
- **Consecuencias:** Añadir una App nueva = 1 YAML + 2 `index.md` + 1 captura. El changelog público se mantiene en paralelo a la spec (regla de Constitución Art. 8.3).

---

## ADR-008: Despliegue Híbrido Serverless con Proxy Netlify para Apps de ETL Continuo (`weather`)
- **Fecha:** 2026-10-24
- **Estado:** Aceptado
- **Contexto:** El Dashboard Climático (`weather`) ingesta telemetría 3 veces al día de más de 160 ciudades y reentrena modelos de Machine Learning. Alojar el dataset vivo dentro del repositorio de Datalaria saturaría Git con decenas de miles de commits automáticos de actualización de CSVs.
- **Decisión:**
  1. Mantener la ejecución continua desatendida en el repositorio upstream `https://github.com/Dalaez/app_weather.git` mediante GitHub Actions y despliegue a Netlify (`datalaria-app-weather.netlify.app`).
  2. Servir la aplicación a los usuarios finales transparentemente bajo el dominio de Datalaria mediante la regla de proxy forzado `200!` en `static/_redirects` (`/apps/weather/* https://datalaria-app-weather.netlify.app/:splat 200!`).
  3. Consolidar el código fuente canónico, scripts de recolección y especificación SDD en [`apps/weather/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/apps/weather) y [`specs/apps/weather/spec.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/apps/weather/spec.md).
- **Consecuencias:** Cero ruido de commits en el blog principal, 100% serverless con coste $0/mes y preservación transparente de la URL pública canónica `https://datalaria.com/apps/weather/`.

---

## ADR-009: Cuarentena de Código Inédito en `apps/_incubadora/` y Congelación de Apps Legacy (#4 a #7)
- **Fecha:** 2026-10-24
- **Estado:** Aceptado e Implementado
- **Contexto:**
  1. Durante la auditoría del árbol de archivos, se identificó que `project-ops` y `sop-pipeline` contenían código backend Python, migraciones SQL, muestras de datos y archivos de variables de entorno `.env` alojados indebidamente en `static/apps/`. Al estar sus artículos de blog en borrador (`draft: true`) o referenciados a notebooks externos, exponerlos en `static/` violaba el Artículo 2 de la Constitución de Ingeniería (Firewall de Directorios).
  2. Las 4 aplicaciones legacy secundarias (`snake` en `/games/snake/`, `flashcards` en `/apps/flashcards/`, `conversor` en `/apps/conversor/`, `maths` en `/apps/maths/`) se encuentran 100% publicadas y referenciadas en artículos activos (`draft: false`), pero son aplicaciones puramente frontend sin dependencias backend. Además, `snake` contenía un subdirectorio `.git` huérfano.
- **Decisión:**
  1. **Cuarentena No Destructiva:** Mover íntegramente `static/apps/project-ops/` y `static/apps/sop-pipeline/` hacia [`apps/_incubadora/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/apps/_incubadora/) preservando toda su lógica original, dotándolas de `.gitignore` independientes para blindar sus `.env` y muestras de datos, a la espera de la Fase 4.
  2. **Purga de Metadatos y Firewall Estricto:** Eliminar el subdirectorio `.git` de `static/games/snake/` y purgar todos los restos de `__pycache__` en `static/`.
  3. **Congelación de Apps Legacy:** Mantener las 4 apps estáticas en sus rutas canónicas intactas en `static/` (`/games/snake/`, `/apps/flashcards/`, `/apps/conversor/`, `/apps/maths/`).
- **Consecuencias:**
  - Cumplimiento absoluto del Firewall de Directorios: cero archivos `.py`, `.sql`, `.env`, `.pyc` ni `.git` en todo el árbol de `static/` ni en `public/`.
  - Preparación limpia de la base para el Hito 3.2 (Reorganización Visual del Escaparate de Apps).

---

## ADR-010: Fichas Data-Driven, Portadas 16:10 y Estandarización de las 4 Apps Legacy (#4 a #7)
- **Fecha:** 2026-10-25
- **Estado:** Aceptado e Implementado
- **Contexto:** Las 4 aplicaciones secundarias de laboratorio (`snake`, `flashcards`, `conversor`, `maths`) carecían de páginas de ficha técnica dedicadas (`/{lang}/apps/<slug>/`), apoyándose únicamente en un fallback en `layouts/apps/list.html` sin soporte para portadas visuales, objetivos, diagramas de arquitectura ni historial de versiones SemVer. Además, sus artículos en el blog no contaban con el shortcode interactivo `app-ref`.
- **Decisión:**
  1. **Estandarización Data-Driven Completa:** Crear `data/apps/<slug>.yaml`, `specs/apps/<slug>/spec.md` y bundles `content/{es,en}/apps/<slug>/index.md` para las 4 apps legacy, documentando objetivos, diagramas Mermaid, stack técnico y changelogs SemVer que explican su estado final congelado.
  2. **Portadas Nativas 16:10 (1280x800):** Generar portadas optimizadas en relación 16:10 para cada app (`cover.png`) que se adaptan a las tarjetas del catálogo (`.Fill "800x500"`) y a los encabezados Hero (`.Resize "1200x"`) sin recortes accidentales ni barras negras.
  3. **Bidireccionalidad Blog ⇔ App (Constitución Art. 7):** Insertar el shortcode `{{< app-ref slug="..." >}}` y enlaces a la ficha técnica en los 8 artículos de referencia (ES y EN).
- **Consecuencias:**
  - Catálogo 100% data-driven: las 7 aplicaciones activas cuentan con el mismo estándar de calidad documental y visual.
  - Cero discrepancias o campos vacíos en compilación; 2.091 páginas generadas con código 0.

---

## ADR-011: Reorganización Visual del Escaparate de Apps, Botones Multi-Acción y Conexión B2B
- **Fecha:** 2026-10-25
- **Estado:** Aceptado e Implementado (Cierre de la Fase 3)
- **Contexto:**
  1. Con las 7 aplicaciones formalizadas bajo fichas data-driven, el listado `/apps/` requería una jerarquización visual clara y componentes interactivos completos.
  2. Anteriormente, las tarjetas solo ofrecían el enlace a la Ficha o a la App en vivo, pero los usuarios no contaban con un botón directo para acceder al artículo técnico publicado (como hacía originalmente `Neon Snake`).
  3. La aplicación B2B (`obs-management`) no destacaba visualmente su vinculación comercial con los recursos ejecutivos de Lemon Squeezy en el catálogo.
- **Decisión:**
  1. **Especificación Canónica del Portal:** Consolidar [`specs/portal/spec.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/portal/spec.md) gobernando los tiers (`flagship`, `b2b`, `lab`), el contrato de datos y las reglas de diseño.
  2. **Botón Universal "Leer Post / Read Post":** Modificar `layouts/partials/app-card.html` para resolver automáticamente el artículo publicado principal de cada app en el idioma activo (ES/EN) y renderizar un botón secundario estilizado.
  3. **Conexión Directa con Suites B2B:** Integrar en las tarjetas de tier `b2b` el botón `"Suite B2B ⚡"` enlazando a `/es/recursos/` o `/en/resources/`, junto con un badge y nota ejecutiva.
  4. **Píldoras de Navegación por Tiers:** Incorporar en la cabecera de `content/{es,en}/apps/_index.md` anclas directas (`#tier-flagship`, `#tier-b2b`, `#tier-lab`) para una exploración instantánea.
- **Consecuencias:**
  - Experiencia de usuario premium: navegación fluida en 1 clic entre Ficha técnica, App en vivo, Tutorial del blog y Suite B2B.
  - 100% verificado determinísticamente mediante tests automatizados sobre el HTML compilado en ES y EN.
  - Fase 3 cerrada formalmente con cero deuda técnica.

---

## ADR-012: Nueva App de nicho "Datalaria Pulse" (Content Ops as Code) para sustituir la gestión editorial en Notion
- **Fecha:** 2026-10-25 (Consolidado el 2026-10-28)
- **Estado:** Aceptado — Especificación aprobada en [`specs/apps/pulse/spec.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/apps/pulse/spec.md) (Hito 5.0 cerrado)
- **Contexto:**
  1. La gestión editorial (posts, apps, kits) se hace a mano en Notion: 95 filas con ES/EN mezclados frente a 108 posts por idioma en el repo, sin vínculo ES⇔EN y con 6 columnas siempre vacías.
  2. Casi todos esos datos ya existen en el front matter de Hugo, en `git log` y en `data/analytics.json` (GA4).
  3. Se evaluaron tres opciones: (1) sección pública del blog, (2) funcionalidad dentro de LifeOps y (3) una App nueva con Supabase.
- **Decisión:**
  1. **Opción 3, con enfoque de nicho "Content Ops as Code"**: el repo es la fuente de verdad y un generador automático (`ops/content_index/`) produce el índice editorial en cada push y con un cron diario.
  2. **La Opción 1 se absorbe como Sandbox (Art. 3):** muestra lo publicado, lo programado y las ideas marcadas como `visibility: public`.
  3. **Las ideas prospectivas** viven en `data/editorial/backlog.yaml` con `visibility: private`: no se publican ni se cargan en Supabase.
  4. **La Opción 2 se descarta:** se reutilizan patrones de código de LifeOps sin modificar LifeOps, para no diluir su producto.
  5. **Ronda 2 (2026-10-25):** nombre **Datalaria Pulse** (slug `pulse`) · público B2B prioritario (equipos de documentación, SEO y marketing de empresas, y medios digitales) con dos formas de importar contenido (repo Git + `sitemap.xml`) · primer producto de pago: **Kit de pago único**; Pro/Team alojado más adelante con Lemon Squeezy Subscriptions · métricas iniciales: **GA4 + Search Console**; las ventas de Lemon Squeezy quedan fuera hasta que existan y nunca serán visibles en el Sandbox público.
  6. **Ronda 3 (2026-10-25):** el Sandbox público muestra métricas reales **relativas** (percentil, tendencia, índice base 100; nunca valores absolutos). **La suscripción Pro/Team y el modo Supabase quedan aparcados** hasta medir la respuesta de la serie, la App y el Kit (Hito 5.8). La v1 no tiene backend: monetización solo con el Kit (plantilla Excel rellenable o importando el export de Notion).
  7. **Orden:** spec y ADR → revisión de columnas → generador → automatización → app web → Pro con Supabase → lanzamiento editorial.
- **Consecuencias:**
  - Se elimina la doble entrada de datos; la paridad ES/EN y las métricas GA4 pasan a ser automáticas.
  - Hará falta enmendar el Art. 4 de la Constitución para añadir el esquema `content_ops` (Hito 5.5).
  - La App solo se listará en `/apps/` cuando tenga su serie de posts publicada (Art. 7).

---

## ADR-013: Motor Analítico 360° Nativo en React + Recharts con Agregación en Memoria vs. Herramienta BI Externa (Grafana / Metabase)
- **Fecha:** 2026-10-27
- **Estado:** Aceptado (Implementado en Hito 1.5 — LifeOps `v1.1.0`)
- **Contexto:**
  1. El Dashboard 360° de LifeOps (`v1.0.1`) solo mostraba conteos globales de la tabla padre `activities` y un gráfico estático de los últimos 30 días, sin permitir filtrar por semana/mes/año, comparar contra el periodo anterior ($\Delta\%$), ni profundizar por subcategorías (ej. `running` dentro de `sport`) o métricas cuantitativas (`distance_km`, `calories`, `duration_seconds`, `pages_read`).
  2. Se evaluaron dos caminos tecnológicos: (A) construir el motor analítico de forma nativa en React 19 + Recharts (ya instalado en `package.json`) filtrando en memoria sobre el dataset con detalles (`GET /api/v1/activities/details`), o (B) embeber un panel externo tipo Grafana Cloud / Metabase / Apache Superset.
- **Decisión:**
  1. **Adoptar la Opción A (Panel Analítico Nativo en React 19 + Recharts `v3.10.1` + Motor Determinista en Cliente `analyticsEngine.js`).**
  2. **Descartar Grafana / Metabase embebido** porque:
     - Rompe el aislamiento multi-usuario RLS basado en el JWT de sesión de Supabase Auth salvo licencias Enterprise o proxies de tokens.
     - Rompe el invariante de coste 0 €/mes y el modo Sandbox (`?mock=true`, Constitución Art. 3), ya que un iframe externo no puede leer el estado simulado del navegador.
     - Penaliza la experiencia móvil táctil y la estética uniforme *Dark Glassmorphism*.
  3. **Integración directa en la vista principal del Dashboard 360°** con 4 bloques visuales: (1) Tarjetas KPI dinámicas con variación $\Delta\%$, (2) Gráfico de evolución temporal multimétrica (Barras + Línea/Área comparativa), (3) Gráfico Donut de distribución por subcategorías y (4) Mapa de calor de consistencia diaria estilo GitHub/Strava.
- **Consecuencias:**
  - Cero coste adicional de infraestructura y 0 KB de nuevas librerías de terceros en el bundle.
  - Filtrado instantáneo (0 ms de latencia entre clics de filtro) tanto en modo autenticado como en modo Demo (`?mock=true`).

---

## ADR-014: Guardia de Seguridad para Carga de Datos Sintéticos y Aislamiento Estricto de Cuentas de Producción (INV-11)
- **Fecha:** 2026-10-28
- **Estado:** Aceptado (Implementado en Hito 1.7 — LifeOps `v1.1.2`)
- **Contexto:**
  1. Durante la generación de capturas pobladas para la Parte 6 de la serie LifeOps, un script de seeding insertó actividades y tareas sintéticas tanto en la cuenta de prueba (`datalaria@gmail.com`) como inadvertidamente en la cuenta real de producción (`dalaez1@gmail.com`).
  2. Aunque el backend utiliza PostgreSQL con RLS y el schema `lifeops` separa los datos por `user_id`, los scripts de seeding y benchmarking que operan con `service_role` pueden saltarse RLS si no cuentan con una barrera de seguridad a nivel de aplicación que impida escribir en cuentas de usuario reales.
- **Decisión:**
  1. **Instituir la Invariante INV-11 (Seeder Guard & Anti-Contaminación de Datos):**
     - Crear el servicio [`seeder_guard.py`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/apps/lifeops/api/services/seeder_guard.py) con listas blancas explícitas de cuentas demo autorizadas (`ALLOWED_DEMO_EMAILS`, `ALLOWED_DEMO_UIDS`) y lista de protección para cuentas reales (`PROTECTED_REAL_EMAILS`).
     - Función `validate_synthetic_seed_target(user_id, email)` que arroja de inmediato `SeederProtectionError` ante cualquier intento de cargar datos en cuentas de producción o no autorizadas.
     - Función `detect_synthetic_leakage` para escanear registros contra firmas sintéticas conocidas.
  2. **Integrar verificación automática en la suite de pruebas (`pytest`):**
     - Implementar [`test_data_isolation.py`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/apps/lifeops/api/tests/test_data_isolation.py) con tests deterministas para:
       - Bloqueo inmediato de seeding ante cuentas reales (`dalaez1@gmail.com`).
       - Bloqueo de usuarios no registrados en la lista blanca.
       - Aprobación exclusiva de cuentas demo autorizadas (`datalaria@gmail.com`).
       - Detección precisa de firmas sintéticas sin falsos positivos en datos de usuarios reales.
       - Verificación de aislamiento estricto por `user_id` en las consultas de los routers de la API.
       - Auditoría de la base de datos para certificar cero presencia de datos sintéticos en cuentas de producción.
- **Consecuencias:**
  - Imposibilidad de que futuros scripts de prueba, benchmarking o captura de marketing contaminen cuentas de usuarios reales.
  - La suite de CI/CD `pytest` falla de forma automática si un script o test intenta mutar cuentas no autorizadas o si se detecta fuga de datos sintéticos.


---

## ADR-015: Evolución de Datalaria Pulse a Arquitectura Dual-Mode con Supabase (`pulse` schema) para Sincronización Web ↔ Localhost y Acceso Multi-Usuario Demo
- **Fecha:** 2026-10-29
- **Estado:** Aceptado (Planificado para Hito 5.8)
- **Contexto:**
  1. En los Hitos 5.5 y 5.6 se consolidó Datalaria Pulse como una SPA estática impulsada por Git y `public.json`, complementada con captura de ideas locales en `localStorage`.
  2. Aunque este modelo cumple con excelencia la premisa de no depender de Notion y permitir auditar el repositorio localmente, introduce una barrera operativa: las modificaciones de ideas o reprogramaciones de fechas realizadas en la web en producción (móvil, tablet, portátil) no se sincronizan en tiempo real con el entorno de desarrollo local (localhost) sin pasar por exportaciones manuales YAML y commits de Git.
  3. Asimismo, los visitantes de la web que desean probar la herramienta de forma continuada requieren persistencia multi-dispositivo sin alterar el repositorio maestro.
- **Decisión:**
  1. **Evolucionar Datalaria Pulse al Patrón Dual-Mode con Supabase en la Fase Pro (Hito 5.8):**
     - Crear el esquema PostgreSQL dedicado `pulse` dentro del cluster principal `datalaria-core` (Constitución Art. 4).
     - Desplegar las tablas `pulse.ideas` y `pulse.content_schedule` con Row-Level Security (`auth.uid() = user_id`) y soporte de Supabase Auth (reutilizando la infraestructura ya existente en LifeOps).
     - **Modo 1 (Sandbox Público Inmediato):** Opera por defecto sin login leyendo `public.json` y persistiendo ideas temporales en `localStorage` (Constitución Art. 3).
     - **Modo 2 (Pro Cloud Autenticado):** Conexión en tiempo real con Supabase. Cualquier idea, nota o reprogramación guardada en la web se sincroniza al instante con localhost al pulsar "Refrescar Datos", y viceversa.
  2. **Estrategia Editorial de Lanzamiento (Hito 5.7):**
     - Los 5 artículos técnicos se centran en la metodología base, el Kit descargable y las herramientas sin código (Power Query M, Python puro), garantizando una adopción accesible y masiva.
     - Cada uno de los 5 artículos concluye con un **apartado final de cierre** destacando las capacidades de la versión Pro, la demo interactiva en la web y los servicios de consultoría técnica corporativa a medida de Datalaria.
- **Consecuencias:**
  - Plena paridad arquitectónica entre LifeOps y Pulse.
  - Sincronización instantánea Web ↔ Localhost en cuanto se active la sesión.
  - Embudo de monetización escalonado: Kit Básico ($39-$49) ➔ Demo Interactiva Web ➔ Contratos de Consultoría y Despliegue Pro.


---

## ADR-016: Reestructuración de la Taxonomía Editorial en 5 Pilares con Blindaje SEO
- **Fecha:** 2026-10-31
- **Estado:** Aceptado
- **Contexto:**
  1. La home de Datalaria agrupaba los artículos en 4 categorías: `Artículos Técnicos` (52), `Proyectos Tech` (37), `Startups` (13) y `Biografías` (12).
  2. Esta estructura presentaba dos fricciones: diluía los artículos culturales (cine, series, libros como *Her* o *Halt and Catch Fire*) dentro de artículos técnicos, y fragmentaba las series de desarrollo de software (*Pulse* en técnicos vs. *LifeOps* en proyectos). Además, los 20 artículos cuantitativos clave para la venta de *Executive Decision Packs* carecían de visibilidad agrupada.
  3. Cualquier cambio en taxonomías de Hugo conlleva el riesgo de romper páginas `/categories/` o `/tags/` previamente indexadas por motores de búsqueda si se eliminan destructivamente.
- **Decisión:**
  1. Evolucionar la categorización a **5 Pilares Editoriales**:
     - `IA, Ingeniería y Proyectos` (`AI, Engineering & Projects`): Fusión de proyectos y artículos de desarrollo/IA.
     - `Estrategia y Operaciones` (`Strategy & Operations`): Modelos cuantitativos, PMO, finanzas y embudo B2B.
     - `Startups` (`Startups`): Casos de éxito y escalado empresarial.
     - `Pioneros y Referentes` (`Pioneers & Icons`): Evolución de «Biografías» hacia pensamiento epistemológico y científico.
     - `Cultura Tech y Media` (`Tech Culture & Media`): Cine, series, literatura técnica y contenidos digitales.
  2. **Blindaje Estricto de SEO (Invariante INV-TAX-1):** Se prohíbe eliminar tags (`tags: [...]`) o categorías secundarias existentes en los archivos markdown. Se actualiza únicamente el discriminador primario `category:` y se preserva intacta la totalidad de taxonomías preexistentes.
- **Consecuencias:**
  - Cero roturas de URLs ni pérdida de posicionamiento orgánico en Google.
  - Mayor conversión hacia productos de Lemon Squeezy gracias a la pestaña dedicada `Estrategia & Operaciones`.
  - Presentación equilibrada y profesional en el portal sin saturación de artículos.


## ADR-017: Nuevo Producto "Datalaria Helix" (Kit SDD con Escuadrón de 12 Agentes) para Profesionales No Desarrolladores
- **Fecha:** 2026-11-01
- **Estado:** Aceptado (Estrategia y Plan) — la especificación técnica se formalizará en el Hito 6.1 (`specs/apps/helix/spec.md`).
- **Contexto:**
  1. El catálogo `data/pulse/kits.yaml` y `/recursos/` (`recursos_catalog.html`) contenían una tarjeta `pack-sdd` / `suite-sdd` en estado `coming` (8 € / 29 €) basada únicamente en plantillas Markdown y con un botón `Avisarme` implementado como enlace `mailto:contacto@datalaria.com` sin telemetría GA4 ni formulario web (lo que provocaba abandono casi total en usuarios de correo en navegador y cero registros recibidos). Además, en noviembre de 2026 existen alternativas gratuitas (GitHub spec-kit, BMAD Method, IDEs spec-driven), por lo que las plantillas aisladas a 8 € carecen de valor comercial diferencial.
  2. Datalaria dispone de un sistema SDD probado en producción (`AGENTS.md`, Constitución, ROADMAP, ADRs, specs, gates y rollback) que gobierna el portal y sus apps, y del patrón Dual-Mode validado en Datalaria Pulse (Sandbox → Kit ZIP → Pro Supabase).
  3. El boom de las aplicaciones personales construidas con agentes de IA por profesionales sin formación técnica genera *Vibe Debt*, un dolor no atendido en español.
- **Decisión:**
  1. **Producto:** "Datalaria Helix" (*la spec es el ADN de tu app*), dirigido prioritariamente a **profesionales no desarrolladores**, agnóstico de la herramienta (Antigravity, Claude Code, Cursor, Codex) mediante núcleo Markdown + `AGENTS.md` y adaptadores generados.
  2. **Escuadrón de 12 roles en 4 células:** Dirección (Orquestador/Delivery Lead, Product Analyst, Arquitecto), Diseño y Construcción (UX/UI, Frontend, Backend y Datos, APIs e Integraciones, Media/Contenido/i18n, Monetización y Analítica), Garantía (Seguridad y Privacidad, QA Verifier con veto) y Entrega (Release y DevOps).
     - El **Orquestador** realiza un triaje determinista (tallas XS–XL + disparadores automáticos de Seguridad, UX/UI, Media y QA) para activar solo los roles necesarios (media objetivo 2–4 por tarea) y es el único interlocutor del usuario. Se descarta el nombre "Scrum Master" porque en Scrum ese rol facilita y no asigna trabajo.
     - El **Diseñador UX/UI** es dueño de `design.md` (dirección de diseño por preset, design tokens, flujos, estados, WCAG 2.2 AA) y de la revisión visual previa al gate de QA.
     - Principio rector: **nadie verifica su propio trabajo**.
  3. **Sandbox gratuito A+B:** Spec Builder determinista en navegador + exportador de prompt (sin API key, coste cero). BYOK Gemini (opción C) aplazado a v1.1.
  4. **Oferta de partida y homologación de precio de lanzamiento (19 €):** Starter (~9 €) y Kit Core homologado a **19 € como precio oficial de lanzamiento** (antes 39 €) en tarjetas y catálogo de Lemon Squeezy (en paridad con el precio de lanzamiento de 19 € acordado para el *Datalaria Pulse Kit* y las Suites Ejecutivas). **El modelo Pro (suscripción / lifetime) queda pendiente** hasta medir tracción (Hito 6.10: ≥300 emails, ≥50 ventas Core, ≥30 % de demanda de actualizaciones/dashboard).
  5. **Integración de la tarjeta previa en `/recursos/` y Waitlist Brevo:** Se transforma *in-place* la ficha `pack-sdd` / `suite-sdd` en **Datalaria Helix** (19 € lanzamiento / 39 €, eliminando el ancla de 8 €, activando el enlace al artículo técnico desde el 4 de noviembre y reemplazando los 3 enlaces `mailto:` por un formulario/modal web conectado a 2 nuevas listas de Brevo ES/EN vía `/.netlify/functions/subscribe` + evento GA4 `join_waitlist_helix`).
  6. **Calendario Acelerado y "Operación Crisol" sobre Datalaria Pulse:**
     - **4 y 11 nov (Hito 6.0):** Publicación de `sdd_vs_vibe_coding` (4 nov) y `agentes_ia_operativa_sdd` (11 nov en exclusiva, abriendo la Waitlist), incluyendo mención *teaser* a **Datalaria Pulse** como primer producto real auditado con Datalaria Helix.
     - **5–11 nov (Hitos 6.1 y 6.2):** Especificación formal de las 12 fichas `AGENT_SPEC` y despliegue interno del escuadrón en el repositorio de Datalaria (`ADR-018`).
     - **12–16 nov (Hito 6.3 — Operación Crisol):** Auditoría formal y robustecimiento de **Datalaria Pulse** (App, Kit ZIP, UX/UI, seguridad RLS y empaquetado comercial a **19 €**) ejecutada por los 12 agentes de Helix ya operativos, **respetando embargo estricto hasta el 2026-11-18** (ni la ficha pública en `/apps/` ni `#pack-pulse` en `/recursos/` se habilitan antes de la salida del Post 1 de Pulse el día 18). Pulse Pro se posiciona en el Post 5 exclusivamente como implementación B2B a medida / CMS autónomo y agéntico.
     - **Dic 2026 → ~19 Ene 2027 (Hitos 6.4–6.9):** Extracción del Kit genérico, CLI `helix`, Sandbox Web, micro-app demo externa y lanzamiento comercial de Datalaria Helix.
- **Alternativas descartadas:** vender solo plantillas (commodity); escuadrón de 10 roles sin Orquestador (sobrecarga en tareas pequeñas); BYOK obligatorio desde el día 1 (fricción para no devs); habilitar la ficha o el Kit de Datalaria Pulse antes del 18 de noviembre (violaría la invariante constitucional Art. 7.1 `App Activa ⇔ Post Publicado`).
- **Consecuencias:**
  - FASE 6 estructurada en Hitos 6.0–6.10 en `ROADMAP.md`, convirtiendo a Datalaria Pulse en el *Case Study #1* auditado por el escuadrón de 12 agentes antes de su salida el 18 de noviembre.
  - La adopción interna del escuadrón (Constitución v1.1.0, Art. 9) será aditiva, con carga de roles bajo demanda y sin cambios retroactivos en specs existentes; se registrará en ADR-018 al ejecutar el Hito 6.2.


---

## ADR-018: Despliegue Interno (Dogfooding) del Escuadrón de 12 Agentes Datalaria Helix, Constitución v1.1.0 (Art. 9) y Compilador Multi-Herramienta (`ops/helix/build_adapters.py`)
- **Fecha:** 2026-11-03
- **Estado:** Aceptado (Implementado en Hito 6.2)
- **Contexto:**
  1. Con la especificación maestra `SPEC-APP-HELIX` y las 12 fichas canónicas `AGENT_SPEC` aprobadas en `specs/squad/` (Hito 6.1), Datalaria debe convertirse en el **Caso Cero (*Dogfooding*)** de su propio producto antes de auditar Datalaria Pulse en el Hito 6.3 (*Operación Crisol*).
  2. Existen dos riesgos técnicos documentados en la literatura de sistemas multi-agente para codificación: (a) la **saturación de ventana de contexto** si se cargan las 12 fichas simultáneamente en cada sesión, y (b) la **deriva de configuración (*Adapter Drift*)** entre distintas herramientas de IA (Google Antigravity, Claude Code, Cursor, Codex).
- **Decisión:**
  1. **Elevar la Constitución SDD a la versión `1.1.0` incorporando el Artículo 9 (`Gobernanza del Escuadrón de 12 Agentes Datalaria Helix`):**
     - Instituye con rango constitucional las invariantes `INV-HELIX-1` (separación estricta Construcción vs. Verificación y derecho a veto exclusivo de `10-security-privacy` y `11-qa-verifier`), `INV-HELIX-2` (triaje determinista `XS–XL` y carga de fichas bajo demanda), `INV-HELIX-3` (disparadores automáticos innegociables `TRG-SEC`, `TRG-UX`, `TRG-I18N`, `TRG-MON`, `TRG-QA`) e `INV-HELIX-4` (fuente única en `specs/squad/`).
  2. **Ampliación Aditiva de `AGENTS.md` (§5), `CLAUDE.md` y `_templates/app-spec.template.md`:**
     - Se mantiene intacta la secuencia de arranque rápida en 3 pasos y se añade en `AGENTS.md` §5 la emisión obligatoria de la **Tarjeta de Triaje de 6 líneas** y la lectura selectiva de fichas.
     - No se modifican retroactivamente las especificaciones de aplicaciones ya cerradas; la nueva sección §2.2 de la plantilla se aplica a nuevas apps o al auditar módulos activos (empezando por Datalaria Pulse en el Hito 6.3).
  3. **Construcción del Motor de Validación y Compilador Multi-Herramienta (`ops/helix/`):**
     - `ops/helix/models.py`: Contratos Pydantic v2 (`AgentSpecFrontmatter`, `TriageDecision`) y motor determinista `calculate_triage()` que implementa el algoritmo matemático de `SPEC-APP-HELIX` §4.1.
     - `ops/helix/build_adapters.py`: Compilador determinista e idempotente (con soporte `--check` para CI/CD) que transforma `specs/squad/*.md` en adaptadores nativos para **Antigravity** (`.agents/squad/`), **Claude Code** (`.claude/agents/`) y **Cursor** (`.cursor/rules/helix-squad.mdc`), insertando cabeceras `DO NOT EDIT MANUALLY`.
- **Alternativas descartadas:**
  - *Incrustar el texto de los 12 agentes dentro de `AGENTS.md`:* Descartado por multiplicar por 8 el consumo de tokens de entrada en cada turno y degradar la atención del modelo en tareas pequeñas (`XS`/`S`).
  - *Mantener archivos separados a mano en `.claude/agents/` y `specs/squad/`:* Descartado por garantizar desincronización a corto plazo.
- **Consecuencias:**
  - El repositorio de Datalaria opera desde hoy bajo el escuadrón de 12 agentes con verificación automatizada en `ops/helix/tests/` (`10/10 tests pytest`), dejando todo listo para ejecutar la **Operación Crisol sobre Datalaria Pulse (Hito 6.3)**.


---

## ADR-019: Evolución Continua del Escuadrón Helix bajo Presupuesto Estricto de Contexto (INV-HELIX-8), Registro de Fricción Real ([USER-FIX]/[ENV-FIX]) y Debriefing Ejecutivo
- **Fecha:** 2026-11-04
- **Estado:** Aceptado (Implementado en Hito 6.4)
- **Contexto:**
  1. Datalaria Helix se concibe como el equipo de trabajo de ingeniería y negocio de Datalaria a largo plazo. Con cada hito completado surgen aprendizajes técnicos (ej. particularidades de Windows PowerShell frente a npm, comportamiento de React Compiler frente a `useEffect`, fórmulas Mermaid en Hugo) y oportunidades de negocio/monetización.
  2. Existe un grave riesgo de **saturación y pérdida de foco (*Context Bloat*)** si las fichas de los agentes crecen indefinidamente con teoría general o conocimientos redundantes que el modelo LLM ya posee de fábrica.
  3. El usuario requiere que el escuadrón aprenda principalmente de **los ajustes solicitados en nuevos prompts y los errores empíricos de ejecución**, y que el Coordinador cierre cada trabajo con un informe ejecutivo proporcional de participación, riesgos y propuestas de alto ROI sin sobrecargar el contexto rutinario.
- **Decisión:**
  1. **Arquitectura de Memoria en 3 Capas + Invariante Anti-Bloat (`INV-HELIX-8`):**
     - **Capa Caliente (`specs/squad/*.md`):** Tope duro innegociable de $\le 85$ líneas por ficha de agente y máximo 6 ítems en su Sección `## 6. Reglas de Fricción Real y Correcciones`. Si entra una regla nueva al límite, se aplica poda FIFO o síntesis.
     - **Capa Templada (`TECH_RADAR.yaml` y `OPPORTUNITY_BACKLOG.md`):** Radar tecnológico oficial (anillos `ADOPT`, `TRIAL`, `ASSESS`, `HOLD`) y registro priorizado RICE de mejoras técnicas, UX y monetización. **Queda prohibido cargarlos en tareas rutinarias `XS`, `S`, `M` o `L`**; solo se leen bajo demanda o en planificación `XL` por el Coordinador.
     - **Capa Fría (`DECISIONS.md`, `specs/audit/case-study-*.md`):** Historial permanente de decisiones y casos de estudio.
  2. **Criterio Estricto de Registro (`User-Correction & Friction First`):**
     - En la Sección `## 6` de cada agente se registran **únicamente** reglas precedidas por:
       - `[USER-FIX]`: Correcciones explícitas indicadas por el usuario en nuevos prompts tras una ejecución.
       - `[ENV-FIX]`: Soluciones a fallos reales de ejecución o particularidades de herramientas/entorno.
       - `[RADAR-SKILL]`: Competencia activa de vigilancia proactiva de mercado/tecnología con filtro ROI.
     - Queda terminantemente prohibido registrar teoría académica o conocimientos genéricos ya adquiridos por el LLM.
  3. **Tarjeta de Cierre `DEBRIEF HELIX`:**
     - En tareas `M`, `L` y `XL`, el Coordinador (`01-orchestrator`) cierra la intervención con un resumen estructurado: (1) participación por rol convocado, (2) conclusiones y aprendizajes destilados, (3) riesgos detectados y mitigación, y (4) propuestas de mejora tecnológica, UX o de monetización filtradas por su impacto y retorno real para Datalaria.
  4. **Ampliación de Habilidades de Negocio sin Aumentar el Número de Agentes (Preservación de los 12 Roles):**
     - Se mantiene la identidad canónica de 12 agentes potenciando las skills de negocio en tres roles existentes:
       - `02-product-analyst`: Estrategia de producto, dolor B2B y radar de mercado.
       - `08-media-i18n`: SEO orgánico (GSC), distribución de contenidos y optimización de CTR.
       - `09-monetization`: Embudos PLG, monetización editorial y conversión en Lemon Squeezy/Brevo.
- **Alternativas descartadas:**
  - *Añadir un 13º o 14º agente de "Growth" o "Marketing":* Descartado por romper la paridad con los artículos ya publicados y la identidad del producto Datalaria Helix (12 agentes).
  - *Permitir que las fichas crezcan sin límite de líneas:* Descartado por garantizar degradación cognitiva del modelo a medio plazo (*Lost in the Middle*).
  - *Cargar el radar tecnológico y backlog de oportunidades en cada turno:* Descartado por consumir miles de tokens innecesarios en tareas de desarrollo acotadas.
- **Consecuencias:**
  - El escuadrón evoluciona de forma medible y acumulativa sin penalizar la ventana de contexto.
  - El Kit Core genérico (`packages/helix/core_kit/`) se entrega a los compradores con esta disciplina de memoria anti-bloat y con los 3 Blueprints de arquitectura listos para producción.


---

## ADR-020: Despliegue del Segundo Escuadrón "Datalaria Scriba" (8 Agentes Editoriales & Growth), Analista SEO/GA4 (`impact_analyzer.py`), Brevo Newsletter 2.0 y Autopilot 2.0
- **Fecha:** 2026-11-07
- **Estado:** Aceptado (Planificado como FASE 7 en `specs/ROADMAP.md`, a ejecutar inmediatamente tras cerrar y congelar los Hitos 6.8 y 6.9 de Datalaria Helix)
- **Contexto:**
  1. El blog técnico bilingüe (`ES ⇔ EN`) es el principal motor de captación de usuarios y autoridad orgánica de Datalaria. Con el escuadrón de ingeniería **Datalaria Helix** (`specs/squad/`) consolidado para construir aplicaciones y Kits B2B, se requiere un equipo homólogo especializado exclusivamente en la cadena de valor editorial: calendario, redacción orientada a conversión pasiva, sindicación omnicanal y análisis cuantitativo post-publicación.
  2. La auditoría de [`autopilot/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/autopilot/src/orchestrator.py) reveló oportunidades críticas de mejora y alineación con SDD:
     - **Newsletter Brevo (`newsletter_manager.py`):** Todos los correos compartían un asunto fijo (`🚀 Nuevo en Datalaria: ...`), carecían de la imagen de portada del artículo (`cover.png`) y operaban como meros *teasers* sin valor autónomo en bandeja de entrada, provocando fatiga y bajas de suscriptores (*churn*).
     - **Canales Sociales:** X/Twitter eliminó su capa gratuita de publicación por API (`402 Payment Required`), mientras que **CoderLegion** dispone de API activa (`/api/v1/posts` con clave ya configurada en `autopilot/.env` y GitHub Secrets como `CODERLEGION_API_KEY`).
     - **Solapamiento y Deuda:** `autopilot/ctrl/` dependía de llamadas a `gh copilot suggest` por subproceso y mantenía archivos `*_OLD_DEPRECATED.py` fuera del estándar de contratos Pydantic v2.
- **Decisión:**
  1. **Arquitectura Federada del "Superequipo Datalaria" (Helix + Scriba):**
     - Crear el escuadrón **`Datalaria Scriba`** (comercializable a futuro dentro de la suite como *Datalaria Pulse Scriba*) en `specs/squad-editorial/` con **8 agentes en 4 células** bajo las mismas invariantes de higiene de contexto (`INV-HELIX-2`, `INV-HELIX-8`, fichas $\le 85$ líneas) y separación Creación vs. Verificación con Veto (`E07-editorial-qa`).
     - Coordinación mediante dos directores específicos: `01-orchestrator` (Ingeniería/Producto en Helix) y `E01-editorial-orchestrator` (Calendario/Contenido/Growth en Scriba).
  2. **Analista SEO y Consultor Estratégico (`E02-seo-impact-strategist`) + Músculo Determinista (`ops/pulse/impact_analyzer.py`):**
     - Cumpliendo el Art. 1.3 de la Constitución (*Separación Cerebro vs. Músculo*), se desarrollará `ops/pulse/impact_analyzer.py` para cruzar automáticamente `metrics.json` (GA4 + Search Console) e `index.json` tras cada actualización y generar reportes accionables de *Quick Wins de CTR*, *Huérfanos de Monetización (PLG)*, *Decay Alerts* y *Editorial ROI Score*.
  3. **Brevo Newsletter 2.0 Anti-Churn (`newsletter_manager.py` + `E05-content-monetizer`):**
     - Eliminar el prefijo fijo de asunto e implantar rotación entre 5 arquetipos de alto Open Rate + Preheader dinámico.
     - Incluir **1 única imagen Hero clicable (`cover.png` del post)** manteniendo un ratio Texto/Imagen $>80\%$ para proteger la entregabilidad en la bandeja Principal.
     - Incorporar la caja visual **"⚡ En 60 segundos: Los 3 Insights Clave"** (*Zero-Click Value*) para que el suscriptor reciba valor tangible sin salir del correo, reduciendo las bajas, junto con doble CTA (Artículo + Sandbox/Kit) y bucle de recomendación.
  4. **Autopilot 2.0 con Coste Fijo 0 €/mes e Integración `CoderLegion`:**
     - **LinkedIn, Dev.to, CoderLegion (`/api/v1/posts`) y Brevo:** 100 % automatizados vía API gratuita a partir del paquete `social_pack.yaml` validado por `E07-editorial-qa` y el transformador universal `markdown_syndicator.py`.
     - **X / Twitter:** Política de coste 0 € (`ENABLE_TWITTER_API=false`), generando automáticamente el Tweet gancho + Hilo de 4–5 tweets + enlace `X Web Intent` (`https://x.com/intent/tweet?...`) para publicación manual en 1 clic sin pagar créditos de API.
  5. **Orden de Ejecución Estricto:**
     - Completar y dejar congelados primero los **Hitos 6.8 y 6.9 de Datalaria Helix** (empaquetado comercial y serie de posts programados para enero de 2027), y a continuación ejecutar los **Hitos 7.1 a 7.5 de Datalaria Scriba**.
- **Consecuencias:**
  - Sincronización total entre el blog, los productos de 19 € en Lemon Squeezy, la lista de Brevo y la distribución en 5 canales sin costes fijos de APIs.


---

## ADR-021: Evolución de Weather Service a Observatorio Climático & Laboratorio ML (`v2.0.0`), Estrategia de Almacenamiento en 3 Etapas de Coste 0 € y Ejecución Híbrida Argon/Flash
- **Fecha:** 2026-11-08
- **Estado:** Aceptado (En ejecución en Hitos 2.3 a 2.7)
- **Contexto:**
  1. La aplicación Flagship **Weather Service** (`/apps/weather/`) acumula en producción (`Dalaez/app_weather` → `datalaria-app-weather.netlify.app`) más de **377 días continuos** de telemetría real (**~192.360 registros** en **168 ciudades globales** con 15 variables cada 8 horas), habiendo cruzado por primera vez un ciclo estacional completo (>365 días).
  2. La auditoría del Escuadrón Datalaria Helix detectó 5 oportunidades de alto impacto:
     - **Modelo ML sin memoria ni estacionalidad cíclica:** `read_weather.py` utilizaba `dia_del_anio` ($1 \dots 366$) como variable lineal directa en `LinearRegression` (provocando distorsión en el cambio de año y al modelar una curva anual sinusoidal como una recta) y sobrescribía las predicciones diarias sin medir su acierto real (MAE / $R^2$ / Win-Rate) frente a OpenWeatherMap.
     - **168 ciudades sin agregación global:** El cliente solo cargaba `city_locations.json` (4 campos) y obligaba a buscar ciudades a ciegas, sin rankings de extremos, anomalías térmicas ($\Delta_{30\text{d}}$) ni Índice de Confort Outdoor.
     - **Desconexión UX/UI, i18n y GA4:** Interfaz legacy en modo claro por defecto, pérdida de idioma al cruzar desde `/en/apps/weather/`, `app_url` y `demo_url` idénticos en `data/apps/weather.yaml`, y cero telemetría GA4 ni conversión PLG.
     - **Copias CSV obsoletas en `static/apps/weather/datos/`:** 168 archivos CSV de noviembre de 2025 residían en `static/apps/weather/datos/` sin ser utilizados en producción debido al proxy `200!` de `_redirects`.
  3. El usuario requiere mantener **coste fijo 0,00 €/mes** hasta que el producto monetice por sí mismo, preparando una ruta limpia hacia Supabase u otra plataforma cuando el volumen escale sustancialmente en ~1 año, y optimizar la agilidad y el consumo de tokens combinando **Gemini 4 Argon** (Diseño/Specs) con **Gemini 3.8 Flash** (Ejecución hito a hito).
- **Decisión:**
  1. **Estrategia de Persistencia Escalable en 3 Etapas (Coste 0,00 € Garantizado):**
     - **Etapa 1 (Actual — Hitos 2.3 a 2.7, hasta ~550k filas / 3 años):** Mantener Git + Netlify CDN con pre-agregación en `global_summary.json` ($\sim 45\text{ KB}$) generado por `read_weather.py v2.0` para carga instantánea ($< 15\text{ ms}$) y lectura de CSVs bajo demanda. Eliminar los 168 CSVs obsoletos de `static/apps/weather/datos/`.
     - **Etapa 2 (Horizonte +12–18 meses):** Compactación columnar en **Apache Parquet** (reducción de tamaño $10\times$) consultable en cliente con DuckDB-Wasm o desde CDN gratuito, evitando saturar los 500 MB del Free Tier PostgreSQL de `datalaria-core` con series temporales *append-only*.
     - **Etapa 3 (Monetización Pro):** Esquema `weather` en Supabase (`datalaria-core`) reservado exclusivamente a tablas transaccionales ligeras de usuarios registrados (`weather.user_alerts`, `weather.favorite_cities`, `weather.daily_model_scores`, $< 5\text{ MB}$ con RLS).
  2. **Evolución Funcional a `Weather Service v2.0` (`SPEC-APP-WEATHER` v2.0.0 y `DESIGN-APP-WEATHER`):**
     - **Motor ML v2.0:** Transformación armónica de Fourier ($\sin/\cos$ del día del año), retardos a 24h/48h, amplitud térmica diurna, coherencia física $\min \le \text{media} \le \max$, walk-forward backtesting ($\text{MAE}_{30\text{d}}$, $R^2$, importancia de variables) e **Índice de Confort Outdoor (`0..100`)**.
     - **Executive Weather Cockpit en 3 Vistas:** `Observatorio` (Mapa multicapa + Presets en 1 clic + Super-Cards + Matriz estacional), `Laboratorio ML (IA vs OWM)` y `Atlas Global (168 Ciudades)` con exportación CSV/JSON, Deep-Links (`?lang=`, `?preset=`, `?cities=`, `?view=`) y eventos GA4.
  3. **Protocolo de Ejecución Híbrida Argon + Flash:**
     - **Gemini 4 Argon** diseña y cierra los contratos formales (`spec.md`, `design.md`, fórmulas e invariantes) en el Hito 2.3.
     - **Gemini 3.8 Flash** ejecuta secuencialmente los Hitos 2.4 (Backend Python + `pytest`), 2.5 (Frontend Cockpit `index.html`), 2.6 (Fichas ES/EN + `weather.yaml` + sync upstream) y 2.7 (Artículo Parte 5 ES/EN) guiado por los Verification Gates deterministas.
- **Consecuencias:**
  - Máxima velocidad de entrega y ahorro de tokens de modelo pesado sin pérdida de calidad gracias a contratos SDD verificables al 100% por CLI (`pytest` + `hugo`).
  - Protección total de la cuota gratuita de Supabase (`datalaria-core`) mientras `Weather Service` multiplica por 10 el valor percibido de sus +192.000 registros.

---

## ADR-022: Data Truth Pipeline: Derivados JSON en Upstream, Frontend Remote-First y Persistencia Local Opcional (`v3.0.0`)
- **Fecha:** 2026-11-08
- **Estado:** Aceptado (En ejecución en Hitos W3.1, W3.2 y W3.3)
- **Contexto:**
  1. La auditoría empírica de la interfaz `v2.0` reveló que las gráficas de evolución temporal, amplitud diurna y perfil estacional aparecían incompletas o vacías en entornos locales y de producción porque:
     - Los CSVs locales en `apps/weather/datos/*.csv` estaban congelados en el 30 de noviembre de 2025 (124 registros por estación), mientras que el repositorio upstream en producción (`Dalaez/app_weather`) alojaba más de 1.147 registros por ciudad hasta la fecha actual (>192.000 lecturas en total).
     - La lógica de carga del cliente solo recurría al CDN remoto si el archivo local devolvía HTTP 404, bloqueando el refresco de datos reales.
     - OpenWeatherMap v2.5 devuelve frecuentemente `temp_min == temp_max` en cada lectura puntual tri-diaria, provocando que la amplitud térmica diurna calculada en crudo fuese 0.
     - La columna `ciudad` presenta variaciones nominales respecto al estándar (ej. "Sol" en lugar de "Madrid").
  2. El usuario requiere resolver la veracidad y completitud de datos sin saturar el almacenamiento de su equipo local con descargas masivas de CSVs ni introducir sobrecargas de commits diarios en el monorepo web `datalaria-website`, al tiempo que se habilita uso offline y experiencia PWA instalable de alta usabilidad sin abrumar con controles redundantes.
- **Decisión:**
  1. **Generación de Derivados Compactos en el Upstream (`build_derived.py`):**
     - La automatización de GitHub Actions en `Dalaez/app_weather` (`actualizar-clima.yml`) incorporará un paso diario nocturno (`22:00 UTC`) no bloqueante (`continue-on-error: true`) que pre-calcula y emite:
       - `derived/daily/<slug>.json`: Series agregadas diarias (~15 KB/ciudad vs. 130 KB de CSV crudo), con amplitud calculada como `max - min` de las muestras del día (`n >= 2`).
       - `derived/climatology.json`: Normales mensuales y armónicos de Fourier de 168 estaciones.
       - `derived/index.json`: Índice rápido de estaciones y recuentos de registros.
       - `derived/forecast_log/AAAA-MM.csv`: Auditoría idempotente de acierto IA vs. OWM.
  2. **Arquitectura Frontend "Remote-First":**
     - El cliente web (`apps/weather/index.html`) prioriza la lectura directa de los derivados JSON servidos por el CDN de Netlify (`REMOTE_BASE`), utilizando la copia local solo como fallback de contingencia.
     - Se ancla la ventana temporal al último registro real (`last_date`) y se despliega un badge de frescura contextual (`INV-WEATHER-7`).
  3. **Almacenamiento Local Opcional y Acotado (`sync_upstream.py --pull`):**
     - La máquina local no requiere descargar los 168 CSVs completos. El CLI `--pull` descarga exclusivamente los metadatos y resúmenes compactos (≤ 2 MB en total).
  4. **Divulgación Progresiva y Puerta de Suficiencia (`INV-WEATHER-8`):**
     - Se reemplaza la sobrecarga de controles por una Tarjeta Respuesta ejecutiva por ciudad, agrupando gráficas bajo demanda en acordeones `<details>` que solo se renderizan si superan el umbral mínimo de datos históricos.
  5. **PWA Offline Determinista (`INV-WEATHER-10`):**
     - Service Worker (`sw.js`) con estrategia `stale-while-revalidate` para derivados JSON y prohibición estricta de cachear CSVs planos.
- **Alternativas Descartadas:**
  - *Alternativa A: Parsear los 168 CSVs crudos en el navegador con PapaParse.* Descartada porque saturaría el ancho de banda del cliente (>25 MB de descarga total) y degradaría severamente la CPU móvil.
  - *Alternativa B: Generar derivados durante el build estático de Netlify.* Descartada porque Netlify aloja un deploy estático sin runtime persistente de Python programado cada 8 horas.
  - *Alternativa C: Commits y pushes diarios de datos meteorológicos dentro de `datalaria-website`.* Descartada taxativamente para preservar la limpieza del monorepo principal y evitar inundar el historial Git local con telemetría no editable.
- **Consecuencias:**
  - Cero riesgo de pérdida de datos históricos y preservación absoluta del SEO existente.
  - Carga inmediata (<100 ms) de visualizaciones ricas y fiables en cualquier dispositivo sin consumir almacenamiento en la máquina local del desarrollador.
  - Base de datos relacional implícita lista para una migración limpia hacia Supabase en la Etapa 3.

---

## ADR-023: Diagnóstico "¿Es normal?", Warming Stripes, Marcador Público IA vs OWM en Dos Capas y Corrección del Mapeo de Variables (`v3.1.0`)
- **Fecha:** 2026-11-09
- **Estado:** Aceptado (En ejecución en Hito W3.4)
- **Contexto:**
  1. La auditoría empírica de datos en `build_derived.py` reveló un bug crítico de esquema: `col_map` no mapeaba las columnas canónicas `temp_min_c`, `temp_max_c` ni `lluvia_1h`, provocando que en la agregación diaria `tmin` se rellenase con `0.0` y la precipitación diaria fuese evaluada en `0.0 mm` en prácticamente todas las estaciones, distorsionando las normales mensuales de `climatology.json`.
  2. El producto carecía de un diagnóstico contextual intuitivo ("¿Es normal el tiempo de hoy?") que explique la anomalía actual respecto a la ventana estacional real de la ciudad, de una visualización compartible de impacto ("warming stripes" anuales) y de un marcador transparente que audite el acierto predictivo de la IA frente a OpenWeatherMap a 5 días de horizonte.
  3. El registro histórico de predicciones (`forecast_log/`) contenía solo observaciones preliminares de emisión reciente, haciendo inviable computar un MAE en vivo a 5 días con significación estadística sin antes acumular pares reales.
- **Decisión:**
  1. **Corrección P0 del Mapeo de Columnas:** Mapear explícitamente `temp_min_c → temp_min`, `temp_max_c → temp_max` y `lluvia_1h → rain_1h` en `build_derived.py`, rellenando con `NaN` y aplicando `nanmin`/`nanmax` para erradicar el falso cero en mínimas y calcular lluvia real como el máximo horario del día.
  2. **Línea Base Honesta Móvil ($\pm 7$ días del año):** Computar la anomalía y el percentil térmico para `derived/insights.json` y el vector `anom` en cada `daily/<slug>.json` evaluando la media de $tmean$ en una ventana de $\pm 7$ días del año sobre el histórico medido, excluyendo estrictamente el día analizado. Récords mensuales limitados a meses con $\ge 20$ días observados y acotados con la coletilla "desde oct. 2025".
  3. **Marcador Auditable en Dos Capas Desacopladas:**
     - *Capa A (En vivo):* Registra emisiones diarias $[D+1..D+5]$ en `derived/forecast_log/` con upsert por `(fecha_emision, slug)`. Emite `derived/scorecard.json` exigiendo $\ge 7$ pares por horizonte para el estado `"ok"`, manteniendo `"calibrating"` mientras se acumulan observaciones.
     - *Capa B (Retrospectiva):* Computa el backtest walk-forward de la IA a 5 días sobre los últimos 60 días, etiquetado inequívocamente como "Retrospectivo (solo IA)" sin mezclarlo jamás en el MAE observado.
  4. **Explicabilidad Lineal Determinista:** `predicciones.json` incorpora `explain` desglosando la contribución de cada variable temporal y meteorológica ($\text{coef}_k \times (x_k - \bar{x}_k)$) en °C y porcentaje, traducida por plantillas i18n sin recurrir a LLMs.
  5. **Coherencia de Versión `v3.1.0`:** Sincronización atómica de versión en `weather.yaml`, release changelogs, fichas ES/EN y metadatos públicos de la SPA.
- **Alternativas Descartadas:**
  - *Alternativa A: Usar una climatología fija mensual.* Descartada porque una media mensual plana introduce discontinuidades bruscas en los cambios de mes y falsea los percentiles en estaciones de transición como primavera y otoño.
  - *Alternativa B: Reconstruir artificialmente el historial de OWM para simular un marcador en vivo completo.* Descartada por violar el principio de honestidad técnica y veracidad de datos; el marcador en vivo debe reflejar exclusivamente telemetría real capturada por el sistema.
- **Consecuencias:**
  - Corrección matemática de la amplitud térmica diurna y de los días de lluvia en todas las 168 estaciones.
  - Disponibilidad de diagnósticos climáticos inmediatos (0 ms) comprensibles para el usuario general y visualizaciones compartibles (calendario térmico en stripes).
  - Marcador auditable pionero que fortalece la credibilidad técnica de Datalaria sin comprometer la integridad metodológica.

---

## ADR-024: Refactorización SDD de `Autopilot 2.0`, Retirada de `gh copilot` / CrewAI y Arquitectura `Brevo Newsletter 2.0 Anti-Churn`
- **Fecha:** 2026-11-12
- **Estado:** Aceptado (En ejecución en Hito 7.3)
- **Contexto:**
  1. La auditoría de `autopilot/` reveló deuda técnica incompatible con SDD: archivos legacy `*_OLD_DEPRECATED.py`, dependencias pesadas sin uso activo (`crewai`, `langchain-google-genai`), un submódulo `autopilot/ctrl/` acoplado a llamadas externas no deterministas a `gh copilot suggest`, un bug en `NewsletterManager.preview_campaign()` (`AttributeError` por `self.list_id`), asuntos robóticos fijos (`🚀 Nuevo en Datalaria:`) y una plantilla HTML sin imagen Hero, sin bloque *Zero-Click Value*, sin UTMs y con logo duplicado.
  2. La API de pago de X/Twitter supone un coste recurrente innecesario para Datalaria, mientras que `social_pack.yaml` generado en *design-time* por `E06-social-syndicator` requería soporte prioritario en `orchestrator.py` y protección explícita en `config.yaml` (`ignoreFiles`) para evitar su copia hacia `public/`.
- **Decisión:**
  1. **Formalización SDD (`SPEC-OPS-AUTOPILOT v2.0.0`):** Se aprueba `specs/ops/autopilot/spec.md` con las invariantes `INV-AUTO-1..6`, retirando `autopilot/ctrl/` y los archivos `*_OLD_DEPRECATED.py` junto con `crewai` y `langchain-google-genai`.
  2. **Sustitución Determinista (`models.py` + `quality_validator.py`):** Contratos Pydantic v2, cálculo ponderado de Twitter (URL = `23`, emojis fuera de BMP = `2`), `X Web Intent` (`https://x.com/intent/tweet`), validación Broetry de LinkedIn y verificación anti-spam HTML de Brevo 2.0, 100 % cubiertos por `pytest` offline.
  3. **Política X Coste 0 €/mes (`INV-AUTO-1`):** `ENABLE_TWITTER_API="false"` por defecto en código y `.github/workflows/autopilot.yml`; generación sistemática de URL `Web Intent` + hilo de 4–6 tweets listos para copiar.
  4. **Brevo Newsletter 2.0 Anti-Churn (`INV-AUTO-2`):** Rotación determinista de los 5 arquetipos de asunto de `E05`, diseño tabular claro compatible con Outlook/Gmail, preheader oculto, exactamente 1 imagen Hero clicable (`max-width: 560px`, `border-radius: 12px`), caja *"En 60 segundos: Los 3 Insights Clave"*, doble CTA con UTMs seguras ante `HashRouter` (`urlsplit` antes de `#`) y bucle de reenvío `P.D.`.
  5. **Blindaje de Catálogo y Hugo (`INV-AUTO-5` y `INV-AUTO-6`):** Exclusión de `social_pack.ya?ml` en `config.yaml` (`ignoreFiles`) y bloqueo de CTAs hacia apps con `status: incubating` en `data/apps/*.yaml`.
- **Alternativas Descartadas:**
  - *Alternativa A: Mantener `autopilot/ctrl/` con llamadas wrapper a CLI externas.* Descartada por ser opaca, no determinista y requerir autenticación CLI interactiva imposible de reproducir en `pytest` CI.
  - *Alternativa B: Migrar ya CoderLegion y un transformador universal completo en el mismo commit.* Pospuesta al **Hito 7.4** para conservar entregas atómicas (`1 Hito = 1 Turno`) sin romper `test_link_resolver.py`.
- **Consecuencias:**
  - Reducción drástica de dependencias en CI, eliminación de fallos en `DRY_RUN`, cero coste mensual en X/Twitter y garantía reproducible de calidad social/email mediante `pytest`.

---

## ADR-025: Transformador Universal de Markdown (`markdown_syndicator.py`), API `CoderLegion` y Sindicación Canónica (`Hito 7.4`)
- **Fecha:** 2026-11-12
- **Estado:** Aceptado (En ejecución en Hito 7.4)
- **Contexto:**
  1. Aunque `Autopilot 2.0` (`v2.0.0`) consolidó X, LinkedIn y Brevo 2.0, el canal `Dev.to` seguía recibiendo Markdown con shortcodes Hugo complejos sin transformar (`product-card` y `bundle-card` multilínea, `mermaid`, `helix-waitlist`, `youtube`, `buymeacoffee`, `app-ref`), imágenes con títulos opcionales o prefijo `/images/...` sin normalizar, enlaces internos sin UTMs de sindicación ni atribución canónica explícita, y sin integración con **CoderLegion**.
  2. La verificación empírica en esta sesión sobre `GET https://coderlegion.com/api/v1/posts` demostró que el endpoint rechaza `Authorization: Bearer` (`401`) y autentica exclusivamente mediante cabecera **`X-API-Key` (`200`)**, usando el campo **`source_url`** (equivalente a `canonical_url` en Dev.to), `title`, `content`, `tags`, `cover_image_url` y `category`.
  3. Además, generar artefactos `dist_*.md` dentro de `content/` habría provocado páginas duplicadas en Hugo si no se aislaba su ruta de salida y se reforzaba `ignoreFiles`.
- **Decisión:**
  1. **Módulo Dedicado `autopilot/src/markdown_syndicator.py` (`INV-AUTO-7`):** Transforma todos los shortcodes Hugo del repositorio preservando bloques cercados ```` ```...``` ```` (previa conversión de `{{< mermaid >}}` a ```` ```mermaid ````), reutilizando `resolve_image_urls()`, `resolve_markdown_links()`, `append_utm_params()` y el helper compartido de embargo de apps `data/apps/*.yaml` (`INV-AUTO-6`).
  2. **Contratos Tipados (`models.py`) y Auditoría QA (`quality_validator.py`):** Se añaden `SyndicationConfig`, `SyndicationArtifact`, `normalize_syndication_tags()` y `audit_markdown_syndication()` dentro de `audit_social_bundle()`, exigiendo `0` shortcodes residuales, `0` imágenes o enlaces relativos, presencia de atribución canónica, UTMs y validación de tags Dev.to (`^[a-z0-9]{1,30}$`, máx. 4).
  3. **Contrato CoderLegion + Dev.to Enriquecido (`INV-AUTO-8`):** `SocialMediaManager.post_to_coderlegion()` exige `source_url` (`https://datalaria.com/...`) y envía `X-API-Key` desde entorno/Secrets sin imprimir credenciales. Por defecto `CODERLEGION_LANGS="en"` limita la sindicación en CoderLegion a inglés.
  4. **Aislamiento en Dos Capas frente a Hugo:** Los artefactos `dist_devto_{lang}.md` y `dist_coderlegion_{lang}.md` se escriben bajo `autopilot/dist/<slug>/` (ignorado en `autopilot/.gitignore`) y `config.yaml` añade `'(?i)dist_(devto|coderlegion)(_[a-z]{2})?\.md$'` en `ignoreFiles`.
- **Alternativas Descartadas:**
  - *Alternativa A: Sobrecargar `orchestrator.py` con regex ad-hoc de shortcodes y perder la firma de `resolve_markdown_links`.* Descartada para mantener separación de responsabilidades y preservar intactos los 8 tests de `autopilot/tests/test_link_resolver.py`.
  - *Alternativa B: Emitir `dist_*.md` dentro de `content/`.* Descartada por riesgo de contaminación del sitemap e índice de búsqueda de Hugo.
- **Consecuencias:**
  - Sindicación multiplataforma determinista en Dev.to y CoderLegion con protección SEO canónica, trazabilidad completa por UTMs y verificación automatizada offline vía `pytest`.

---

## ADR-026: Buscador Bioclimático de Destinos, Clima Gemelo Z-Score y Enriquecimiento Retrocompatible de `climatology.json` (`Hito W3.5` / `v3.2.0`)
- **Fecha:** 2026-11-13
- **Estado:** Aceptado (En ejecución en Hito W3.5)
- **Contexto:**
  1. En `Weather Intelligence v3.1.0`, `build_derived.py` (`build_climatology`) ya calculaba promedios mensuales de humedad, viento y nubosidad de las 168 estaciones, pero solo serializaba `{tmin, tmax, tmean, rain_days, comfort, n_days}` en `derived/climatology.json`.
  2. Además, debido al arranque de la serie el `2025-10-27`, octubre y noviembre acumulan `36..38` días medidos frente a `28..31` en el resto de meses, por lo que usar `rain_days` crudo introduciría sesgo estacional.
  3. El diseño Focus Mode (W3.2) y el contrato `INV-WEATHER-5` exigen mantener $\le 4$ agrupaciones en cabecera y exactamente 3 vistas top-level (`observatory`, `arena`, `atlas`). Asimismo se detectó que `sync_upstream.py` solo replicaba `index.json` y `climatology.json` hacia `static/apps/weather/derived/`, omitiendo `insights.json` y `scorecard.json`.
- **Decisión:**
  1. **Enriquecimiento Retrocompatible de `climatology.json`:** Se conservan las claves existentes en `months[m]` y se añaden `amp`, `hum`, `wind`, `clouds` y la tasa normalizada `rain_pct = round(100.0 * rain_days / n_days, 1)`, junto con el objeto raíz `feature_stats` (`mean`, `std`) para `{tmean, amp, hum, wind, rain_pct}`.
  2. **Algoritmos 100 % Deterministas en Cliente y Replicados en Python (`INV-WEATHER-15` e `INV-WEATHER-16`):** El Buscador de Destinos evalúa confort personalizado (`0..100`) parametrizado por temperatura ideal y tolerancias de lluvia/viento; Clima Gemelo calcula distancia euclídea ponderada sobre z-scores ($w = [1.5, 0.8, 0.9, 0.8, 1.0]$) excluyendo la ciudad de origen. Ambos enlazan directamente a `focusCityInObservatory()` y copian deep-links compartibles.
  3. **Alojamiento Segmentado en `#view-atlas` (`#atlas-subnav`) y Parche en `sync_upstream.py`:** Se añaden pestañas internas dentro de Atlas sin tocar `<header>` y se amplía la lista de espejo estático de `sync_upstream.py` a `["index.json", "climatology.json", "insights.json", "scorecard.json"]`.
- **Alternativas Descartadas:**
  - *Alternativa A: Crear un endpoint separado `matrix_168x12.json`.* Descartada por duplicar datos ya presentes en `climatology.json` y añadir peticiones extra en red.
  - *Alternativa B: Usar `rain_days` absoluto o distancia euclídea sin estandarizar.* Descartada porque las magnitudes (`0..100 %` humedad vs `-20..40 °C` temperatura) y los meses con `36..38` días distorsionarían las similitudes reales.
  - *Alternativa C: Añadir una 4.ª vista top-level en cabecera.* Descartada por romper la arquitectura Focus Mode W3.2 y los tests `test_inv_weather_5_frontend_contracts_and_tokens`.
- **Consecuencias:**
  - Respuesta instantánea en `0 ms` para las 168 estaciones con una sola descarga cacheable en Service Worker (`weather-v3.2.0`) y cero peticiones HTTP adicionales.

---

## ADR-027: Motor de Crecimiento W3.6 y Solución Intermedia SEO (`v3.3.0`)
- **Fecha:** 2026-11-13
- **Estado:** Aceptado (En ejecución en Hito W3.6)
- **Contexto:**
  1. Tras lanzar el Buscador de Destinos y Clima Gemelo (`v3.2.0`), el *Weather V3 Improvement Plan* contempla cuatro palancas de crecimiento orgánico y viralidad en **W3.6**: tarjeta compartible en PNG (`1200×630`), widget `<iframe>` embebible para sitios externos, exploración SEO de cola larga por ciudad y resumen semanal automático para **Datalaria Scriba**.
  2. Generar de entrada `168 ciudades × 2 idiomas = 336` archivos Markdown/HTML estáticos incrementaría el peso de mantenimiento y los commits en el monorepo antes de comprobar en Google Search Console qué ciudades captan demanda orgánica real. Asimismo, los leaf bundles `content/{es,en}/apps/weather/index.md` y el proxy `static/_redirects` (`/apps/weather/*`) restringen cómo se enrutan sub-URLs en Hugo.
- **Decisión:**
  1. **Solución Intermedia SEO en 2 Páginas Hugo + Directorio SSR (`INV-WEATHER-20`):** Se publican **únicamente 2 páginas** (`/es/apps/weather/clima/` vía `content/es/clima-ciudad.md` y `/en/apps/weather/climate/` vía `content/en/weather-city.md` con `type: weather-city`) servidas por `layouts/weather-city/single.html`. En tiempo de build leen el catálogo compacto `data/weather/cities_catalog.json` (~14 KB, `0` commits diarios) para renderizar enlaces SSR de las 168 estaciones por región y JSON-LD, mientras hidratan la tabla climatológica de 12 meses y KPIs vía `?city=<slug>` desde Netlify CDN. Si Search Console valida tracción futura, la misma plantilla escalará a rutas dedicadas sin refactor.
  2. **Widget Embebible Autónomo (`apps/weather/embed.html` + CSP `frame-ancestors *`):** Se crea un widget independiente `< 25 KB` sin librerías CDN externas (`Leaflet`/`Chart.js`), con sanitización estricta de `?city=` por whitelist de slug y cabeceras `Access-Control-Allow-Origin: *` y `Content-Security-Policy: frame-ancestors *;` exclusivamente en `/embed.html` (`apps/weather/_headers`).
  3. **Share Card PNG 100 % Cliente (`<canvas> 1200×630`):** Generación instantánea sin servidor ni backend de renderizado, respetando el Focus Mode de cabecera al ubicar `📸` y `</>` dentro de `.super-card`.
  4. **Feed Semanal Determinista `derived/weekly_extremes.json` (`INV-WEATHER-19`):** `build_derived.py` calcula los extremos de la última ventana real de 7 días, respeta el aislamiento de capas de `scorecard.json` (`INV-WEATHER-12`) y emite `scriba_ready_snippets` bilingües sin LLM.
- **Alternativas Descartadas:**
  - *Alternativa A: Crear 336 archivos Markdown/Hugo desde el día 1 (`168 × 2`).* Descartada por sobrecarga innecesaria en repo/sitemap antes de validar demanda en GSC.
  - *Alternativa B: Embeber `index.html?embed=1` dentro de `<iframe>`.* Descartada por arrastrar ~280 KB y librerías CDN pesadas en blogs de terceros.
  - *Alternativa C: Servidor Node/Playwright para generar PNGs en servidor.* Descartada por introducir costes/infraestructura fuera de arquitectura 0 € serverless (`Non-Goal #1`).
- **Consecuencias:**
  - Cero costes adicionales, cero mantenimiento diario en `datalaria`, backlinks limpios desde widgets externos y camino despejado para que Datalaria Scriba distribuya resúmenes semanales automatizados.

---

## ADR-028: Orquestación Omnicanal Escalonada en 24h (Protocolo Híbrido de 3 Olas para SEO Canónico y Algoritmo LinkedIn) (`Hito 7.6` / `SPEC-OPS-AUTOPILOT v2.2.0`)
- **Fecha:** 2026-11-16
- **Estado:** Aceptado (En ejecución en Hito 7.6)
- **Contexto:**
  1. Hasta `SPEC-OPS-AUTOPILOT v2.1.1`, cada disparo en vivo publicaba simultáneamente en el mismo minuto todos los idiomas y plataformas (`LinkedIn ES/EN`, `X ES/EN`, `Brevo`, `Dev.to` y `CoderLegion`).
  2. Publicar ES y EN en paralelo genera tres fricciones cuantificables: (a) Dev.to/CoderLegion pueden indexarse antes que una URL recién desplegada en `datalaria.com`; (b) el algoritmo de LinkedIn penaliza publicar dos entradas desde el mismo perfil personal en menos de 4–6 horas, cortando el alcance del post en español y desalineando la ventana US/LATAM; (c) el tráfico inicial se dispersa hacia espejos externos sin modales interactivos de monetización (`19 €` / `7 €` / Sandboxes).
  3. Además, cualquier diagrama `{{< mermaid >}}` sin parámetro `image="..."` se exporta como bloque ```` ```mermaid ```` crudo en plataformas sin renderizador nativo (ej. CoderLegion).
- **Decisión:**
  1. **Protocolo de 3 Olas en 24 Horas (Opción C Híbrida):** Tras el `git push` conjunto ES+EN (obligatorio para preservar `hreflang`) y verificación `HTTP 200` en Netlify, la distribución externa se escalona en **Ola 1 (`T+0h` — `1_es_native`: LinkedIn ES + X ES + Brevo #3)**, **Ola 2 (`T+7h` — `2_en_native`: LinkedIn EN + X EN + Brevo #4)**, **Ola 3A (`T+12h` — `3a_es_syndication`: Dev.to ES)** y **Ola 3B (`T+22h` — `3b_en_syndication`: Dev.to EN + CoderLegion EN)**.
  2. **Filtrado Determinista (`INV-AUTO-9`):** `models.py` añade `ChannelName`, `DispatchWave`, `WAVE_DEFAULT_CHANNELS` y `resolve_allowed_channels(wave, channels)`. `orchestrator.py` audita el 100 % en `DRY_RUN=true` y filtra exclusivamente `allowed_channels` en `LIVE MODE`.
  3. **Cola Declarativa y CI Híbrido (`INV-AUTO-10`):** Se crea `autopilot/src/wave_scheduler.py` operando `data/editorial/dispatch_queue.yaml`. En `.github/workflows/autopilot.yml`, un `push` solo ejecuta validación (`check_changes`), mientras `publish` corre bajo `workflow_dispatch` (con inputs `wave` y `channels`) o `schedule` cron (`ENABLE_STAGGERED_CRON=true`).
  4. **Blindaje Visual Mermaid:** Todo diagrama `{{< mermaid >}}` debe incluir `image="<nombre>.png"` para que `markdown_syndicator.py` emita una imagen PNG verificada en comunidades externas manteniendo el SVG interactivo en Hugo.
- **Alternativas Descartadas:**
  - *Alternativa A: Retrasar el `git push` del artículo EN en Hugo 7 horas.* Descartada porque rompería `hreflang` y la invariante `test_post_bilingual_pairing_parity` (`INV-PULSE-1`).
  - *Alternativa B: Usar trabajos `sleep` largos dentro de GitHub Actions.* Descartada por desperdicio de minutos de runner e inestabilidad ante límites de timeout.
- **Consecuencias:**
  - Coste `0 €`, cero disparos accidentales al hacer `git push`, protección del algoritmo de LinkedIn (`> 6h` de separación), ventaja de indexación de 12–22h para `datalaria.com` y control total manual/cron por ola y canal.

---

## ADR-029: Arquitectura 100 % Client-Side Offline, Currículo Fonético Dual `ES ⇔ EN` y Verificación Lectora Determinista sin STT en Nube (`apps/reading/` / `v1.0.0`)
- **Fecha:** 2026-11-17
- **Estado:** Aceptado (En ejecución en Hito R.1)
- **Contexto:**
  1. Se requiere crear una nueva aplicación educativa lúdica de aprendizaje de la lectura (**Lector Arcade / Reader Arcade**, slug `reading`) con alta comunalidad visual, arquitectónica y de PWA offline respecto a [`apps/maths/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/apps/maths/spec.md) (*Ábaco Arcade v2.3*).
  2. El público objetivo abarca niños de 4 a 11 años y familias internacionales (`ES` y `EN`), cubriendo desde letras y sílabas simples/complejas hasta lectura cronometrada de palabras sin ayuda y frases de 2–3 líneas con cierre instantáneo del cronómetro al finalizar la lectura.
  3. Validar la lectura mediante reconocimiento de voz en la nube (`SpeechRecognition`) rompería la invariante PWA 100 % offline (`INV-READ-8`), fallaría en navegadores sin soporte (Firefox / Safari restringido) y expondría audio infantil a servidores de terceros.
- **Decisión:**
  1. **Arquitectura Monolítica Estática Reutilizada de `apps/maths/` (`INV-READ-3`, `INV-READ-8`):** Código fuente modular en `apps/reading/` (`catalog.js`, `engine.js`, `audio.js`, `app.js`, `styles.css`, `build.py`, `build_icons.py`) compilado inline en `static/apps/reading/index.html` con cero CDNs externos, 6 iconos PWA y shims `/es/` + `/en/`.
  2. **Currículo Fonético Nativo Bilingüe (`INV-READ-6`):** El conmutador `ES | EN` adapta tanto los textos de interfaz como el currículo de lectura (`es`: vocales, consonantes, sílabas directas, inversas, trabadas y dígrafos `CH/LL/RR/QU/Ñ`; `en`: *Phonics* CVC, *blends*, *digraphs* y *magic-e*), manteniendo paridad del 100 % en niveles (`l1`–`l6`), modos (`normal`, `stopwatch`, `sprint`, `daily`) y medallas.
  3. **Verificación Determinista Offline sin STT en Nube (`INV-READ-2`):** En `stopwatch`, el cronómetro se congela determinísticamente al completar el teclado táctil 3D (`l3`) o al pulsar `✅ ¡Leído!` (`l2`, `l4`–`l6`) antes de mostrar un **Micro-Check de comprensión en 1 toque** (3 opciones) que valida la lectura real y calcula las Palabras Por Minuto (`computeWpm()`).
  4. **Embargo Editorial (`Constitución Art. 7`):** La app permanece en `status: incubating` (`launch_date: "2026-12-16"`) hasta publicar su post bilingüe en la 2.ª–3.ª semana de diciembre de 2026.
- **Alternativas Descartadas:**
  - *Alternativa A: Usar `webkitSpeechRecognition` en nube para evaluar lectura en voz alta.* Descartada por pérdida de soporte offline, incompatibilidad cross-browser y privacidad infantil.
  - *Alternativa B: Silabear palabras dinámicamente en runtime mediante heurísticas JS.* Descartada por riesgo de fallos en hiatos/diptongos; se impone segmentación curada en `catalog.js` verificada por `pytest` (`INV-READ-1`).
  - *Alternativa C: Crear un proyecto React/Vite separado o backend Supabase.* Descartada por *over-engineering* frente a la arquitectura ligera probada de `apps/maths/`.
- **Consecuencias:**
  - Cero costes de servidor, latencia `0 ms` en tablet/móvil offline, privacidad total para menores y ~85 % de reutilización de patrones verificados de `apps/maths/` y `apps/flashcards/`.

---

## ADR-030: Paginación Server-Side `12/24/48` con Resumen Desacoplado (`include_summary`), Join Embebido PostgREST, Verificación JWT Local `ECC (P-256)` vía JWKS y Resiliencia Móvil en LifeOps (`v1.2.0` — Hitos 1.8 a 1.11)
- **Fecha:** 2026-11-19
- **Estado:** Aceptado (En ejecución en Hitos 1.8 a 1.11)
- **Contexto:**
  1. Con 70+ actividades deportivas registradas y en crecimiento continuo, el módulo *Sport & Fitness* de **LifeOps** sufría degradación lineal $O(N)$ y bloqueos de carga de hasta 48 horas en móvil por la combinación de cinco factores empíricos verificados en el diagnóstico T0:
     - **Descarga y renderizado completos ($O(N)$):** `SportModule.jsx` descargaba hasta 500 actividades sin paginar, serializaba la colección completa en `localStorage` y montaba todas las tarjetas/filas en el DOM.
     - **Antipatrón `.in_()` lineal en PostgREST:** `activities.py` concatenaba los $N$ UUIDs de actividades en la URL HTTP (`workouts.in_("activity_id", activity_ids)`), creciendo a razón de ~37 bytes/UUID hasta arriesgar fallos `HTTP 414 / 400` en el gateway.
     - **Autenticación remota por petición (`ECC P-256` sin JWKS local):** El proyecto Supabase `datalaria-core` firma los tokens JWT con criptografía asimétrica de curva elíptica **`ECC (P-256)` (`ES256`)**, mientras `auth.py` solo intentaba verificación local `HS256` (y Render carecía de `SUPABASE_JWT_SECRET`). Como resultado, el 100 % de las peticiones en producción caían al fallback de red `client.auth.get_user(token)`, añadiendo 200–500 ms por llamada.
     - **Fragilidad móvil ante Cold-Start y suspensión de PWA:** El timeout de cliente (`45 s`) era inferior al spin-up de Render free (`~60 s`); `SportModule` no leía la caché SWR, no reintentaba, ocultaba cualquier excepción mostrando el estado vacío *"Aún no hay entrenamientos"*, `apiFetch` no ejecutaba `supabase.auth.refreshSession()` ante un `401` tras días de suspensión en móvil, y `Header.jsx` competía lanzando `/api/v1/alerts/` (3 queries SQL) al montar y cada 60 s incluso con la pestaña oculta.
- **Decisión:**
  1. **Endpoint Paginado Server-Side con Resumen Desacoplado (`GET /api/v1/activities/paged`, `INV-12..14`):**
     - Soporta `page >= 1`, `page_size ∈ {12, 24, 48}` (por defecto `12`) y `include_summary: bool = True`.
     - Garantiza orden total determinista (`date DESC, created_at DESC, id DESC`) con `.range(offset, offset + page_size - 1)` y `count="exact"`.
     - Cuando `include_summary=true` (carga inicial o tras mutación CRUD), devuelve `summary` (`count`, `total_km`, `total_seconds`, `total_kcal`, `pb_count`) calculado sobre todo el histórico del usuario mediante la función SQL `lifeops.sport_summary(p_user_id UUID)` (`< 5 ms`, con fallback automático en Python por bloques si la RPC aún no ha sido aplicada). Cuando `include_summary=false` (cambio de página o prefetch), omite el cálculo de `summary` para que cada navegación sea **1 única consulta `O(page_size)`**.
  2. **Join Embebido PostgREST e Índices SQL (`INV-15`):**
     - Tanto `/paged` como `/details` reemplazan las consultas secundarias `.in_("activity_id", ...)` por join embebido PostgREST (`select("*, workouts(*)")`) normalizando la relación hija a objeto singular, respaldado por índices explícitos en `workouts/books/films(activity_id)` y el índice compuesto `idx_activities_user_type_date_order`.
  3. **Verificación JWT Local por Algoritmo con `PyJWKClient` Cacheado (`INV-17`):**
     - `get_current_user` inspecciona `alg` en la cabecera del token: para `ES256/RS256` verifica la firma en memoria (`~0,1 ms`, `0` llamadas de red) usando `PyJWKClient` cacheado (`lifespan=3600, timeout=5`) sobre `{SUPABASE_URL}/auth/v1/.well-known/jwks.json`; para `HS256` usa `SUPABASE_JWT_SECRET`. Ante `InvalidSignatureError` o `ExpiredSignatureError`, devuelve `HTTP 401` inmediato sin invocar `client.auth.get_user()`.
  4. **Resiliencia Móvil, Hidratación SWR en `0 ms` y 4 Estados Explícitos (`INV-16`, `INV-18`):**
     - `apiFetch` ejecuta 1 intento automático de `supabase.auth.refreshSession()` ante `HTTP 401`, amplía el timeout de lecturas a `75 s` con retry backoff exponencial (`2-4-8-16 s` en red/timeout/`5xx`), y `Header.jsx` difiere `3 s` la carga inicial de alertas pausando el polling cuando `document.hidden === true`.
     - `usePagedActivities` hidrata en `0 ms` desde la caché SWR por página (o desde el *seed* del Dashboard en la página 1), precarga la página siguiente en idle y expone 4 estados diferenciados (nunca falso estado vacío ante error).
- **Alternativas Descartadas:**
  - *Alternativa A: Paginación únicamente en cliente (seguir descargando 500 filas y cortar a 12 en React).* Descartada porque mantiene el coste lineal de red, base de datos y `localStorage`, y no corrige el límite de URL de `.in_()`.
  - *Alternativa C: Paginación por cursor/keyset opaco.* Descartada por impedir el salto directo a página $k$ (`1 2 3 … N`) y añadir complejidad innecesaria para volúmenes personales ($10^2$–$10^4$ filas).
  - *Alternativa D: Cron externo haciendo ping a Render cada 14 minutos 24/7.* Descartada en esta fase porque consume $\sim 744\text{ h/mes}$ de las $750\text{ h/mes}$ gratuitas de Render.
- **Consecuencias:**
  - Coste fijo `0 €/mes`, reducción del payload y DOM inicial en un **> 80 %** (constante $O(12)$ aunque el histórico supere miles de actividades), autenticación JWT en `0,1 ms` sin viajes de red a Supabase Auth y recuperación automática en móvil tras cold-starts o sesiones suspendidas.

---

## ADR-031: Auditoría Integral y Actualización de Skills del Escuadrón Helix (`v2.0`), Integración de Google Chrome Modern Web Guidance 1.0 y Consolidación de Aprendizajes Empíricos (`2026-11-21`)
- **Fecha:** 2026-11-21
- **Estado:** Aceptado (Implementado en `specs/squad/`, `specs/squad-editorial/`, `.agents/skills/modern-web-guidance/` y `specs/_templates/design.template.md`)
- **Contexto:**
  1. Desde la última revisión de las 12 fichas canónicas de **Datalaria Helix** y `TECH_RADAR.yaml` (`2026-11-04`), el ecosistema Datalaria ejecutó con éxito múltiples hitos de alta complejidad (`ADR-020` a `ADR-030`: Datalaria Scriba, Weather Intelligence v3.3.3, Pulse Go-Live + remediación GitGuardian `INV-PULSE-10`, Autopilot 2.2 con Protocolo de 3 Olas, Lector Arcade v1.1.0 y LifeOps `LO-PERF v1.2.0`), generando aprendizajes empíricos críticos de seguridad, rendimiento móvil, FastAPI/Pydantic v2, JWT JWKS y PWA Gold que aún no estaban consolidados en la Capa Caliente del escuadrón Helix.
  2. Paralelamente, el equipo de Google Chrome junto con Microsoft Edge, Mozilla Firefox y MDN publicó **Modern Web Guidance 1.0** (`GoogleChrome/modern-web-guidance-src`, `modern-web-guidance@latest` v1.0.1: 209 guías cross-browser sobre 262 APIs modernas + 52 reglas deterministas `legacy-scan`), diseñada específicamente para evitar que los agentes de codificación recaigan en patrones web legacy y librerías JS pesadas en lugar de primitivas nativas **Baseline**.
  3. Cualquier actualización de capacidades debe respetar de forma innegociable la invariante Anti-Bloat **`INV-HELIX-8`** (fichas canónicas $\le 85$ líneas y máx. 6 reglas en §6), la separación de veto **`INV-HELIX-1`** y la cohesión del superequipo Helix ⇔ Scriba.
- **Decisión:**
  1. **Skill Progresiva de Workspace `.agents/skills/modern-web-guidance/SKILL.md`:** Adoptar el formato estándar de divulgación progresiva (descubierto automáticamente por Antigravity y copiado en Helix Core Kit por `build_core_kit.py`), manteniendo cero sobrecarga de contexto en tareas Python/SQL/Docs y activando `npx.cmd -y modern-web-guidance@latest search/retrieve` (y `legacy-scan --json` en modernizaciones) en tareas web/UI.
  2. **Política Oficial de Soporte de Navegadores (*Baseline Policy*):** Adoptar directamente APIs **Baseline Widely Available** sin polyfills (`<dialog>`, Popover API, Container Queries, `:has()`, `subgrid`, `oklch()`, `light-dark()`, `:user-invalid`, `text-wrap: balance`, `content-visibility: auto`); admitir **Newly Available** únicamente con mejora progresiva `@supports`/detección de características (`<= 20` líneas de fallback, cero dependencias externas).
  3. **Actualización Integral de los 12 Agentes Helix (`specs/squad/01..12`) y Sincronización Scriba (`E02/E03/E04/E08`):**
     - `01-orchestrator`: Enrutado selectivo de workspace skills, orquestación híbrida (`ADR-021`) y relevo formal Helix ⇔ Scriba.
     - `02-product-analyst`: Divulgación progresiva (*Content-First*) y puertas de honestidad/suficiencia muestral (`ADR-022`/`ADR-023`).
     - `03-architect`: Principio *Platform-First* (Baseline), escalado coste 0 € en 3 etapas y contratos paginados $O(page\_size)$.
     - `04-ux-ui` y `05-frontend`: Flujo obligatorio `modern-web-guidance` (primitivas nativas, CSS moderno, WCAG 2.2 AA, INP/`scheduler.yield()`, PWA Gold Network-First + `hadController`, resiliencia móvil SWR/75s/`401` y estabilidad móvil `<= 56px`).
     - `06-backend-data` y `07-apis-integrations`: Reglas FastAPI/Pydantic v2 (`Hito 1.9`), joins embebidos PostgREST, `NaN` sin falsos ceros, verificación local JWT `ECC P-256` vía `PyJWKClient`, contratos CoderLegion/`HashRouter` y vigilancia de **WebMCP / Built-in AI**.
     - `08-media-i18n` y `09-monetization`: Vectores SVG inline (`INV-READ-13`), iconos PWA `maskable`, media CWV (`fetchpriority`/`width`/`height`), `Mermaid image="..."`, checkout `?embed=1`, guardia embargo `INV-AUTO-6` y GA4 `beacon`.
     - `10-security-privacy`, `11-qa-verifier` y `12-release-devops`: Cero credenciales demo hardcoded (`INV-PULSE-10`), filtro `INV-PULSE-9`, Modern Web Security (XSS/Sanitizer/CSP), Gate E2E Headless Desktop+Móvil, `legacy-scan --json`, rollback quirúrgico, orden Core→Starter en kits y armonización SemVer + SW `CACHE_NAME`.
  4. **Actualización de Plantilla de Diseño, Radar `v2.0.0` y Adaptadores Compilados:** Actualizados `specs/_templates/design.template.md`, `specs/squad/TECH_RADAR.yaml` (`v2.0.0`), `specs/squad/OPPORTUNITY_BACKLOG.md`, `specs/squad/README.md` y recompilados los 44 adaptadores (`26` Helix + `18` Scriba) mediante `ops/helix/build_adapters.py`.
- **Alternativas Descartadas:**
  - *Incrustar el texto de las 209 guías de Modern Web Guidance dentro de `04-ux-ui.md` y `05-frontend.md`:* Descartada por violar `INV-HELIX-8` (`<= 85` líneas) y degradar la ventana de contexto (*Lost in the Middle*).
  - *Ejecutar `npx modern-web-guidance install` directamente de forma no supervisada:* Descartada para evitar sobrescribir `AGENTS.md`/`CLAUDE.md` o crear symlinks conflictivos en Windows/OneDrive; en su lugar se integró una `SKILL.md` limpia, versionada y verificada por `pytest`.
- **Consecuencias:**
  - Todo el superequipo Helix (12 agentes) + Scriba (8 agentes) opera sincronizado con estándares web 2026 verificados por Chrome/Edge/Firefox/MDN y con todas las lecciones empíricas acumuladas de Datalaria, manteniendo 100 % de cumplimiento de `INV-HELIX-1..8` y cero deuda de contexto.

---

## ADR-032: Arquitectura Zero-CDN Dual-Mode, Motor Determinista BOM/LTB en Cliente y Unificación FastAPI sobre `obs_radar` (`apps/obs-management/` v2.0.0 — Hitos `OBS-1` a `OBS-5`)
- **Fecha:** 2026-11-22
- **Estado:** Aceptado (En ejecución en Hitos `OBS-1` a `OBS-5`)
- **Contexto:**
  1. La auditoría integral de **Datalaria Helix** sobre [`apps/obs-management/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/apps/obs-management) y [`static/apps/obs-management/index.html`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/static/apps/obs-management/index.html) reveló que **Agentic Radar** es el **2.º activo con mayor tracción orgánica de Datalaria** (`285` vistas/30d en sus artículos vinculados, con **> 80 % de audiencia en inglés** y `174 s` de engagement medio en Parte 7), pero presentaba deuda crítica incompatible con la Constitución SDD y con el lanzamiento inminente de **`pack-stock` (26 Nov, 7 €)** y **`suite-03` (30 Nov, 22 €)**:
     - **Frontend bloqueante y sin conversión:** Dependencia de `https://cdn.tailwindcss.com` en producción (sin SRI), interfaz pasiva en *Spanglish* sin selector `ES | EN` ni `?lang=`, botones hardcoded a `/es/recursos/`, `0` eventos GA4, vulnerabilidad XSS en `tr.innerHTML` en modo Live y `5` hallazgos confirmados en `modern-web-guidance legacy-scan`.
     - **Spec y Catálogo desincronizados:** `SpecQualityScore = 50/100` (sin `Non-Goals` ni invariantes `INV-OBS-*`), ausencia de `design.md`, y `layouts/apps/list.html` anunciando versión falsa `v3.1.0` y stack falso `React`.
     - **Backend fragmentado e incumplimiento de Art. 4:** Dos procesos FastAPI separados (`main.py` puerto 8000 y `dashboard_api.py` puerto 8001 devolviendo JSON hardcoded), `supabase_schema.sql` operando sobre `public` con 3 de 5 tablas sin RLS ni `user_id`, incoherencia en `gross_margin` (ratios `0.45` frente a euros absolutos), recursividad N+1 sin prevención de ciclos en `supabase_tools.py`, `0` tests `pytest` y archivos de debug (`out.txt`, `out_utf8.txt`) versionados en Git.
- **Decisión:**
  1. **Arquitectura Frontend Zero-CDN & Platform-First (`INV-OBS-1`, `INV-OBS-3`, `ADR-031`):** Mover la fuente canónica a `apps/obs-management/web/` (HTML semántico + CSS tokens `design.md` + JS modular + script `sync_static.py` hacia `static/apps/obs-management/`), erradicando por completo `cdn.tailwindcss.com` (`< 45 KB` totales) y aplicando primitivas Baseline (`<dialog>`, Popover, `@container`, `responsive-table`, `sortable-table`, `scrollbar-color`/`scrollbar-width`, `.replaceChildren()`, `AbortSignal.timeout(800)`).
  2. **Motor Determinista Dual en Paridad (`engine.js` ⇔ `bom_engine.py`, `INV-OBS-4`, `INV-OBS-7`):** Replicar el cálculo determinista de recorrido DAG BOM (con guardia `visited` anti-ciclos y deduplicación de SKUs), puntuación de criticidad **IEC 62402** ($0..100$) y simulación **LTB vs. Rediseño FFF** (con Stock de Seguridad puente APICS $SS_{\text{LTB}}$) tanto en el navegador (habilitando simulación interactiva en `< 16 ms` e importación CSV BOM 100 % privada en memoria) como en Python puro testeable offline con `pytest`.
  3. **Bilingüismo Nativo ES/EN y Puente PLG Directo (`INV-OBS-2`, `INV-OBS-8`):** Base única de código con paridad `ES ⇔ EN` al 100 %, deep-linking (`?lang=&view=&scenario=`), telemetría GA4 no bloqueante (`beacon`) y checkout embebido Lemon Squeezy (`?embed=1`) hacia `pack-stock` (7 €), `pack-amfe` (7 €) y `suite-03` (22 €), evitando lanzar un kit adicional durante la semana 26–30 Nov para prevenir canibalización.
  4. **Unificación FastAPI y Esquema `obs_radar` con RLS Real (`INV-OBS-5`):** Consolidar `main.py` y `dashboard_api.py` en una única API FastAPI con Pydantic v2, `/health`, CORS controlado por `.env` y autenticación HMAC/Bearer en webhooks; migrar `supabase_schema.sql` explícitamente a `CREATE SCHEMA IF NOT EXISTS obs_radar;` con columna `user_id` y RLS `auth.uid() = user_id` en las 5 tablas base + `eol_alerts`.
- **Alternativas Descartadas:**
  - *Alternativa A: Reescribir el frontend en React + Vite + Tailwind compilado.* Descartada por *over-engineering* para un Cockpit B2B estático autocontenido donde el patrón Zero-CDN probado en `apps/weather/` y `apps/reading/` logra mejor LCP (`< 1.2 s`), menor peso (`< 45 KB`) y cero mantenimiento de dependencias npm.
  - *Alternativa B: Parchear primero el `index.html` heredado con CDN antes de diseñar v2.0.* Descartada porque todos los hitos `OBS-1` a `OBS-5` se ejecutan en la misma semana (antes del 30 Nov), evitando retrabajo y respetando estrictamente *Spec-First* (Constitución Art. 1).
  - *Alternativa C: Lanzar simultáneamente un nuevo Kit IEC 62402 de 19 € la semana del 26–30 Nov.* Pospuesta a `OBS-6` (Q1 2027 / staged) para concentrar la conversión sobre `pack-stock` (7 €), `suite-03` (22 €) y `mega-bundle` (39 €).
- **Consecuencias:**
  - Cumplimiento integral de la Constitución SDD (`SpecQualityScore = 100/100`), cero vulnerabilidades XSS ni fugas de CDN, conversión habilitada sobre el > 80 % de tráfico internacional en inglés, utilidad real instantánea (simulador PDN/BOM + LTB + CSV local + PWA offline) y backend Python/SQL auditable con cobertura `pytest` del 100 %.

---

### ADR-033: Telemetría Omnicanal Federada a Coste 0 € en Datalaria Pulse (GA4 Acquisition + GSC + Dev.to + CoderLegion + LinkedIn Empresa; X Nativo en Stand-by)
- **Fecha:** 2026-11-23
- **Estado:** Aceptada
- **Contexto:**
  - Datalaria ya sincroniza métricas por `pagePath` desde GA4 y métricas paginadas de Google Search Console (`Hito 7.7`, `SPEC-APP-PULSE v1.4.0`), y distribuye contenido en LinkedIn (Página de Empresa `LINKEDIN_COMPANY_ID`), X/Twitter (`Web Intent` a coste `0 €`), Dev.to y CoderLegion (`Autopilot 2.0`, `ADR-024/025/028`).
  - Sin embargo, la auditoría federada **Helix + Scriba** detectó 4 puntos ciegos que impedían optimizar la captación de audiencia por fuente:
    1. `ops/pulse/sync_metrics.py` solo consulta `pagePath` en GA4 (sin desglose de adquisición `sessionSource`/`sessionMedium`/`sessionCampaignName` ni eventos clave de conversión).
    2. `autopilot/src/orchestrator.py` inyecta UTMs en Dev.to, CoderLegion y Brevo, pero envía `post_url` sin UTMs a LinkedIn y a `X Web Intent`, generando fuga de tráfico hacia `(direct) / (none)` (*Dark Social*).
    3. `autopilot/src/social_manager.py` descarta los IDs externos devueltos tras publicar (`urn:li:ugcPost:...`, `devto_id`, `coderlegion_id`), impidiendo cruzar métricas nativas de cada plataforma con el tráfico real en `datalaria.com`.
    4. En 2026 la API v2 de X/Twitter eliminó el Free Tier y pasó a un modelo *pay-per-use* con créditos prepago para lectura de `public_metrics`.
- **Decisión:**
  1. **Política Estricta de Coste `0 €` y Stand-by de X Nativo (`INV-PULSE-12`):** Queda descartado pagar créditos API en X/Twitter o cualquier otra plataforma. La lectura nativa de X queda explícitamente en **stand-by**; la medición de rendimiento de X se realiza a coste `0 €` exclusivamente mediante UTMs automáticos en `X Web Intent` cruzados en GA4 (`utm_source=x&utm_medium=social`).
  2. **Atribución GA4 + Taxonomía UTM Unificada (Hito `7.11`):** Inyectar UTMs obligatorios (vía `append_utm_params` con `urlsplit`, seguro para `HashRouter`, `ADR-025`) en LinkedIn y X Web Intent; ampliar `ops/pulse/sync_metrics.py` con consultas GA4 de adquisición y eventos clave (`join_waitlist_helix`, clics Apps/Kits) + ventana previa de GSC (`60d..31d`) para medir *GSC Lift* y *Dark Social*.
  3. **Distribution Ledger + Conectores Gratuitos Dev.to y CoderLegion (Hito `7.12`):** Persistir cada publicación externa en `data/pulse/private/distribution_ledger.json` (`asset_id ↔ canal ↔ idioma ↔ external_id ↔ url`) e implementar `ops/pulse/sync_social_metrics.py` para lectura gratuita de **Dev.to** (`GET /api/articles/me/published`) y **CoderLegion** (`GET /api/v1/posts/{id}` con header `X-API-Key`, `ADR-024`), habilitando el cálculo determinista del *Pull-Through Rate* ($\text{PTR} = \text{sesiones GA4} / \text{vistas nativas}$) en `impact_analyzer.py`.
  4. **Monitorización Exclusiva de Página de Empresa en LinkedIn (Hito `7.13`):** Monitorizar únicamente la Página de Empresa (`LINKEDIN_COMPANY_ID`, excluyendo perfiles personales) mediante arquitectura dual de coste `0 €`: (a) conector API oficial gratuito `organizationalEntityShareStatistics` + `followerStatistics` cuando la app disponga del producto gratuito **Community Management API** (`rw_organization_admin`), y (b) parser determinista `openpyxl` para exports oficiales `.xlsx` de LinkedIn Company Page Analytics en `data/pulse/private/imports/linkedin/` como respaldo inmediato sin scraping (veto estricto de `10-security-privacy` al uso de cookies `li_at`).
  5. **Privacidad y Cierre en Pulse Cockpit Admin (Hito `7.14`):** Toda métrica absoluta social, ledger de IDs externos e importaciones residen exclusivamente en `data/pulse/private/` y en `pulse.private_snapshot` (RLS estricto Admin), prohibiendo su exportación a `static/apps/pulse/data/public.json` (`INV-PULSE-1/2/9/12`), y alimentan el *Editorial ROI Score v2* y las 6 reglas deterministas de crecimiento en `specs/audit/IMPACT_REPORT.md`.
- **Alternativas Descartadas:**
  - *Alternativa A: Pagar créditos pay-per-use de X API v2 o herramientas SaaS de analítica social (Shield, Metricool, Buffer).* Descartada por incumplir la política innegociable de coste fijo `0 €/mes`.
  - *Alternativa B: Scraping de LinkedIn o X con cookies de sesión (`li_at`, Playwright).* Vetada por `10-security-privacy` por violación de ToS, fragilidad y riesgo de suspensión de cuentas oficiales de Datalaria.
  - *Alternativa C: Monitorizar también el perfil personal de LinkedIn vía API.* Descartada por petición expresa del propietario (foco 100 % en Página de Empresa `LINKEDIN_COMPANY_ID`) y por las restricciones adicionales de *Member Post Analytics API*.
- **Consecuencias:**
  - Atribución de tráfico y conversiones de las 4 plataformas + SEO lista desde el primer hito (`7.11`) a coste `0 €`.
  - Embudo completo (*Alcance Nativo → PTR → Retención/Conversión en Datalaria → Lift SEO GSC*) automatizado en CI (`pulse.yml`) con degradación elegante independiente por fuente (`INV-PULSE-11`) y cero exposición de datos privados en `/static/`.

---

## ADR-034: Federación en 3 Capas (`Datalaria OS`), Escuadrón `Datalaria Mercator` (`M01`–`M04`), Arquitectura de Marca en 3 Verticales y Privacidad Financiera (`INV-PULSE-13`)
- **Fecha:** 2026-11-24
- **Estado:** Aceptado (En ejecución en FASE 9 — Hitos 9.1 a 9.4)
- **Contexto:**
  1. La auditoría estratégica del ecosistema agéntico (`2026-11-24`) confirmó una asimetría estructural: **Datalaria Helix** (12 agentes) y **Datalaria Scriba** (8 agentes) producen oferta técnica y contenido a gran velocidad (`192` activos, `10` Apps, `21` Kits/Suites, `20.482` impresiones GSC con `72.3%` EN), pero existían `17` alertas de *releases silenciosas*, un CTR orgánico del `0.58%`, solo `12` eventos clave GA4/30d (`0` en orgánico/newsletter), `0` seguidores reportados en LinkedIn Página de Empresa y **cero telemetría real de ventas** en Lemon Squeezy ni secuencias automatizadas evergreen en Brevo.
  2. Se detectaron solapamientos sin dueño único del embudo de ingresos (`09-monetization` vs `E05-content-monetizer` vs `02-product-analyst`), divergencias SEO (`E04` `35–75` / `80–180` frente a `impact_analyzer.py` `35–95` / `140–160`), riesgo de dilución de marca al mezclar Suites B2B C-Level con utilidades educativas/personales y ausencia de una memoria estratégica común.
  3. Toda evolución debe preservar **intacto al 100 % el paquete comercial Datalaria Helix de 12 agentes** (`specs/squad/` para lanzamiento `2027-01-19`, `ADR-017`/`ADR-019`), cumplir `INV-HELIX-8` ($\le 85$ líneas por ficha) y mantener política estricta de coste fijo `0 €/mes`.
- **Decisión:**
  1. **Arquitectura Federada en 3 Capas (`Datalaria OS`):**
     - **Capa 0 (`specs/squad-os/00-chief-orchestrator.md`):** Director Estratégico y Router Maestro que dialoga **exclusivamente** con los 3 Orquestadores de Escuadrón (`01-orchestrator`, `E01-editorial-orchestrator`, `M01-revenue-orchestrator`), custodia `specs/STRATEGY.md` y aplica **bypass de coste 0** en tareas mono-dominio (`XS`/`S`).
     - **Capa 1 (3 Escuadrones Autónomos):** **Helix** (`specs/squad/`, 12 agentes intactos), **Scriba** (`specs/squad-editorial/`, 8 agentes) y el nuevo **Datalaria Mercator** (`specs/squad-mercator/`, 4 agentes núcleo `M01`–`M04`: `M01-revenue-orchestrator`, `M02-cro-pricing-revops`, `M03-lifecycle-retention`, `M04-distribution-marketplaces`).
     - **Capa 2 (4 Guilds Transversales sin Amputar Escuadrones):** *Revenue & Pricing* (`M02` dicta estrategia/precios → `09` y `E05` ejecutan localmente), *SEO & Demanda* (`E02` + `ops/pulse/` → `02`, `08`, `E04`, `M02`), *Marca & Voz* (`specs/_brand.md` → `04`, `08`, `E03`, `E04`, `E06`, `M01`–`M04`) y *Seguridad/Garantía* (`10-security-privacy`, `11-qa-verifier` y `E07-editorial-qa` reutilizados como veto vinculante sin duplicar agentes de QA).
  2. **Estrategia de Autonomía Pasiva (`specs/STRATEGY.md`):** Adopción de la **Escalera Híbrida EN-First** (Kits `5–39 €` para volumen → Licencias Equipo/B2B `99–249 €` para margen → SaaS/Pro o consultoría cuando exista tracción validada), gobernada por compuertas de ingresos: Estadio 1 (`0 → 500 €/mes`, Q2 2027) → Estadio 2 (`500 → 2.500 €/mes`, 2028, desbloqueando `M05` Brand Guardian y `M06` Customer Success) → Estadio 3 (`> 2.500 €/mes`, desbloqueando Escuadrón `Aegis` FinOps/Legal).
  3. **Arquitectura de Marca en 3 Verticales (`specs/_brand.md`):** Estructuración *Branded House* en **Executive B2B**, **AI Systems** y **Open Lab**, desplegada en 2 pasos sin riesgo SEO: campo opcional `brand_vertical` en `data/apps/*.yaml` (`Hito 9.1`) y refactor visual de Home + `/apps/` (`Hito 9.4`).
  4. **Privacidad Financiera Máxima (`INV-PULSE-13`) y Regla Anti-Releases Silenciosas:** Los conectores gratuitos de Lemon Squeezy y Brevo (`Hito 9.2`) descartarán el 100 % de PII antes de persistir, mantendrán `revenue_metrics.json`, `executive_state.json` y `REVENUE_REPORT.md` en `.gitignore` y sincronizarán solo agregados anónimos hacia Supabase `pulse.private_snapshot` (RLS Admin). Ninguna release `MAJOR`/`MINOR` podrá cerrarse en `ROADMAP.md` sin emitir su relevo hacia Scriba/Mercator.
- **Alternativas Descartadas:**
  - *Súper-Orquestador plano sobre 24 agentes:* Descartado por violar `INV-HELIX-2`/`INV-HELIX-8` y romper el encapsulamiento comercial de Helix.
  - *Extraer `08-media-i18n` y `09-monetization` fuera de `specs/squad/`:* Descartado porque rompería el producto vendible Helix Core Kit de 12 agentes (`ADR-017`).
  - *Commitear ingresos reales en `€` en Git:* Descartado por privacidad financiera y prevención de exposición de métricas sensibles.
- **Consecuencias:**
  - Alineación total de Ingeniería, Editorial y Revenue bajo una estrategia común y coste fijo `0 €/mes`, compilación determinista ampliada en `ops/helix/build_adapters.py` y escalabilidad modular por estadios de ingresos reales.

---

## ADR-035: Consultor Directivo en Capa 0 (`00B-board-advisor`), Portfolio Balance `70/20/10`, Telemetría Dual, Reinversión Cash-Positive y Hoja de Ruta `Datalaria Apex` / `Datalaria Media` (`Hito 9.4b`)
- **Fecha:** 2026-11-25
- **Estado:** Aceptado (Implementado en Hito `9.4b`; ejecución comercial en Hitos `9.5`–`9.8`)
- **Contexto:**
  1. La auditoría de *Due Diligence* sobre [`data/pulse/private/`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/data/pulse/private/impact_report.json) (`2026-11-25`) reveló 4 tensiones reales: (a) el `73,4%` del tráfico GA4 es `(direct)` con ruido sin filtrar (`localhost:1313` = `90` sesiones, spam `aocr.org` = `127` sesiones `0%` eng.) y el `100%` de las impresiones de marca GSC son consultas `site:datalaria.com*`; (b) el `59,8%` de impresiones GSC non-brand provienen de biografías/startups/cultura pop frente al `2,5%` de keywords comerciales B2B; (c) los asistentes IA (`chatgpt.com` + `gemini.google.com` = `24` sesiones/30d) superan ya a Brevo Newsletter (`11`) y Dev.to (`1`); y (d) el catálogo de pago único de `5–19 €` necesita una palanca de ticket medio-alto (`49–299 €`).
  2. Al mismo tiempo, el fundador mantiene deliberadamente 3 horizontes coexistentes sin inversión externa: *Career Equity / Hobby Premium* (incluyendo apps familiares), *Estudio Bootstrapped Mercator* y *Spin-off SaaS B2B autofinanciado*, además de querer preservar la curva GA4 bruta como motivación hasta la 1.ª venta y explorar en 2027 un sistema agéntico C-Level (**Datalaria Apex**) y una futura vertical editorial (**Datalaria Media**).
- **Decisión:**
  1. **Nuevo Agente Consultivo en Capa 0 (`specs/squad-os/00B-board-advisor.md`):** Se integra `00B-board-advisor` (*Consultor Directivo y Business Angel*) como *Red-Team* bajo demanda que emite la tarjeta `BOARD BRIEF` (6 líneas) ante nuevos contenidos, apps, pricing o cambios operativos. No escribe código ni posee veto bloqueante (`INV-OS-2`: la decisión final siempre es del fundador; `10`/`11`/`E07` conservan el veto técnico/editorial y el paquete de 12 agentes Helix permanece 100 % intacto).
  2. **Portfolio Balance `70 / 20 / 10` (`STRATEGY.md v1.1.0`):** Mientras los ingresos sean `< 500 €/mes`, el foco se asigna en `70 %` Armas B2B/Mercator (`pack-obs`, `Helix`, `Apex`), `20 %` Blog semanal amplio (`1` post/sem con bloque obligatorio mid-article *«De la teoría a tu empresa»* → Kit/App + bloque GEO) y `10 %` *Open Lab* (máx. `1` hito ligero/mes).
  3. **Telemetría en Doble Capa (`ops/pulse/impact_analyzer.py`):** Se mantiene GA4 producción intacto hasta la 1.ª venta (curva motivacional), añadiendo en paralelo el cálculo determinista `compute_net_external_traffic_summary()` en `IMPACT_REPORT.md` (*Tráfico Externo Neto* excluyendo `localhost:*` y spam `0%` eng., tráfico AI/GEO y separación de marca real vs. `site:`). Tras la 1.ª venta se filtrará GA4 en origen.
  4. **Compuertas de Reinversión Cash-Positive y Multi-Marca (`_brand.md v1.1.0`):** Desde el `1.er €` neto, se autoriza reinvertir `<= 50 %` del beneficio acumulado en capacidades agénticas (*Gemini Plus*, APIs, hardware) sin deuda ni VC. Publicidad display/patrocinios y desdoblamiento hacia **Datalaria Media** (libros, podcasts, webs separadas `Datalaria B2B` / `AI Systems` / `Media`) se desbloquean exclusivamente en Estadio 2 (`> 500 €/mes` sostenidos o `> 10.000` sesiones orgánicas netas/mes).
  5. **Plan Comercial Q4–Q1 (`Hitos 9.5–9.8`) y `Datalaria Apex`:** Se formalizan los hitos `9.5` (encendido `sync_revenue.py`, Brevo evergreen, directorios, LinkedIn), `9.6` (Día D `pack-obs` `9 Dic`), `9.7` (Día D `Helix` `19 Ene` + repo gratuito **Helix Starter MIT** en GitHub) y `9.8` (**Datalaria Apex**, Consejo Directivo Agéntico C-Level sobre Suites 1–3 + `pack-obs`, arrancando tras el `19 Ene` con compuerta previa de `>= 3` señales reales de demanda, pricing `39–49 €` Early-Bird / `79 €` Bundle / `199–299 €` Equipo).
- **Alternativas Descartadas:**
  - *Congelación total (`0 %`) de Open Lab y blog amplio:* Descartada por sacrificar aprendizaje, testeo familiar y *career equity* que el fundador busca explícitamente.
  - *Otorgar veto bloqueante a `00B-board-advisor`:* Descartado por violar `INV-OS-2` y restar soberanía al fundador.
  - *Crear webs separadas para Media/B2B antes de monetizar:* Descartado por fragmentar la autoridad SEO en Estadio 1.
- **Consecuencias:**
  - Compilador `ops/helix/build_adapters.py` escala limpiamente de `58` a `60` adaptadores (`6` en Capa 0) sin alterar Helix (`26`), Scriba (`18`) ni Mercator (`10`).
  - Toda propuesta nueva puede someterse a escrutinio realista de negocio (`BOARD BRIEF`) sobre métricas netas reales antes de consumir tiempo de desarrollo.

---

## ADR-036: Consolidación Estratégica de Monetización Antifrágil AGI (2026–2030), Descarte de *Pay-Per-Crawl* (`0A`) y Plan Escalonado P0/P1/P2 (`Hito 9.5b`)
- **Fecha:** 2026-11-29
- **Estado:** Aceptado (Consolidado en `STRATEGY.md v1.2.0` y `ROADMAP.md` — Hito `9.5b`; informe completo en [`docs/strategy/datalaria_roi_agi_evaluation.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/docs/strategy/datalaria_roi_agi_evaluation.md))
- **Contexto:**
  1. La auditoría empírica integral cruzando todo el repositorio (`195` activos, `113` posts publicados ES/EN, `10` apps, `21` kits/suites, `~40k` LOC Python reutilizables) con GA4 (`channel_metrics.json`, `monthly_metrics.json` 14 meses) y GSC (`gsc_queries.json`: `1,597` filas) confirmó: (a) **`600` sesiones externas netas/30d** (`3,545` brutas, `76.3%` direct), `23,532` imp. GSC (`71.9%` EN, CTR `0.60%`), `23` suscriptores Brevo y `0.00 €` facturados; (b) **`27` sesiones directas desde asistentes IA** (`chatgpt.com` `13` con **`1` `begin_checkout` real / `992 s`**, `gemini.google.com` `12`, `perplexity.ai` `1` directo a `/en/resources`, `vertexaisearch` `1`) y `10+` queries conversacionales LLM en posiciones `3.0–9.8` sin disponer aún de `static/llms.txt`; y (c) activos de alta intención sin monetización (`pgvector_vs_vectordb` `1,666` imp. / `77.6 s/u`, `economia_oculta_ia` `430` imp. / pos `3.0`, `eu_ai_act` + `evaluacion_agentes_ia` `550` imp. / `0` clics, y Dev.to `8,993` vistas con `0.01%` PTR).
  2. Paralelamente, el cierre definitivo del procesamiento de pagos en **Lemon Squeezy el `31 de marzo de 2027`** impone una migración obligatoria de Merchant of Record en Q1 2027 (`Hito 9.7b`, futuro `ADR-037`).
- **Decisión:**
  1. **Adopción de Opción 0B (Contenido 100 % Abierto + `llms.txt` + GEO/AIO) y Descarte de Opción 0A (*Pay-Per-Crawl* / `HTTP 402`):** A nuestra escala actual, *Pay-Per-Crawl* rendiría `0,92–8,00 €/mes` (base) destruyendo recomendaciones de LLMs que ya generan intención de compra (`0B` ofrece `37×–48×` mayor retorno). Se ejecuta el cimiento técnico GEO (`build_llms_txt.py` con guarda `INV-AUTO-6`, `static/robots.txt`, Schema `SoftwareApplication` y telemetría AI/in-app) en **`Hito 9.5c` (P0)**.
  2. **Doble Motor Principal Antifrágil ante la AGI (2026–2030):**
     - **Foco #1 (`Opción 2`, Score `86.4/100` — Vertical `ai_systems`):** *Datalaria Helix* + ***Production Agent Harnesses*** asíncronos (`19–39 €` Core · `79 €` Pro Harness con *circuit breakers* FinOps y contratos Pydantic/OpenAPI · `149–249 €` Team License + `helix-starter` MIT + auditor CLI `verify_agent_constitution.py`), desplegado en **`Hito 9.7` ampliado (P1)**.
     - **Foco #2 (`Opción 4`, Score `78.6/100` — Vertical `executive_b2b`):** Evolución BYOD (`/apps/`, empezando por `OBS-Radar` PDF/XLSX sobre CSV propio + `Datalaria Apex` tras compuerta `>= 3` señales) como embudo automático hacia Licencias Equipo (`99–299 €`) y ***Deployable Architecture as a Service*** en VPC privada del cliente (`3.500–15.000 €`, **`Hito 9.8` / `9.8b`**).
  3. **Experimento Asimétrico Controlado (`Opción 5`, Score `68.1/100`):** Inyectar afiliación B2B transparente en los `5` posts de infraestructura huérfanos + rescate PTR Dev.to en **`Hito 9.5d` (P1)** y ejecutar `1` benchmark empírico reproducible (*DevRel 2.0*, **`Hito 9.7c`**) como palanca GEO/backlinks antes de comercializar patrocinios (`>= 500–1.500 €/pieza`).
  4. **Posposición Disciplinada con Semillas de Bajo Coste:**
     - **Opción 1 (MCP Remoto de Pago `x402`/API Key, Score `59.0`):** Pospuesta a `Q4 2027+` por demanda orgánica nula hoy (`mcp_protocol`: `0` imp. GSC) y madurez temprana de `x402`; se publicará `1` servidor **MCP local gratuito MIT (`datalaria-obs-mcp`)** en Mes 3 (`Hito 9.8b`) como motor de distribución.
     - **Opción 3 (Suite EU AI Act + Agent Evals, Score `59.3`):** Pospuesta a `H2 2027` (`~95 h` de construcción). En Dic (`Hito 9.5d`) se optimiza SEO/GEO de los `2` posts existentes; en **Enero 2027** se crearán las listas Brevo dedicadas (`evals`) para validar `>= 15` leads antes de construir.
  5. **Kill Criteria y Gobernanza de Modelos:** Toda línea se audita a D+30 y D+60 según los umbrales de [`docs/strategy/datalaria_roi_agi_evaluation.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/docs/strategy/datalaria_roi_agi_evaluation.md) §7, asignando **`Gemini 4 Neon`** a estrategia/specs/SEO/GEO/lanzamientos y **`Gemini 4 Hydrogen`** a ingeniería determinista, CLI, integraciones y tests.
- **Alternativas Descartadas:**
  - *Activar Cloudflare Pay-Per-Crawl / TollBit en Estadio 1:* Descartada por destruir valor (`< 10 €/mes` frente a pérdida de tráfico GEO cualificado).
  - *Construir ya un servidor MCP remoto multi-tenant de pago o la Suite EU AI Act completa en Q1 2027:* Descartada por alto coste de oportunidad (`150 h` combinadas) frente a `Helix` (`85%` construido) y `OBS-Radar`/`Apex` (`70%` construido).
- **Consecuencias:**
  - `specs/STRATEGY.md` evoluciona a `v1.2.0` preservando `<= 80` líneas (`INV-OS-1`), manteniendo `coste fijo 0 €/mes` (techo `<= 25–50 €/mes` solo si autofinanciado *cash-positive*) y dotando al roadmap de una secuencia atómica P0/P1/P2 alineada con la resiliencia AGI 2026–2030.

---

## ADR-037 (Reservado — Hito 9.7b, 2027-01-26): Sustitución de Merchant of Record (MoR) Post-Lemon Squeezy
- **Estado:** Reservado (decisión empírica programada el `2027-01-26` tras compras reales Dic–Ene; ver `ROADMAP.md` Hito `9.7b`).

---

## ADR-038: Estrategia *Validate-First* de Mini-Activos Interactivos Embebidos en Artículos → App Dedicada (`Simuladores de Negocio y Técnicos`)
- **Fecha:** 2026-11-30
- **Estado:** Aceptado (Registrado en `STRATEGY.md v1.3.0` y `ROADMAP.md` — Piloto `Hito 9.5e` sobre `D6` Monte Carlo)
- **Contexto:**
  1. Los datos reales de [`IMPACT_REPORT.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/audit/IMPACT_REPORT.md) (`2026-11-30`) muestran una asimetría clara: la categoría **`Estrategia y Operaciones`** lidera el *Editorial ROI Score* (`78.5`, `36.5` vistas/post, `89.5%` cobertura comercial), pero registra solo **`18.3 s` de engagement medio**; en paralelo, Dev.to acumula `10,135` vistas nativas con apenas **`0.01%` de PTR** por falta de un imán interactivo imposible de replicar en texto estático.
  2. Construir directamente una Web App independiente Dual-Mode en `/apps/` (`spec.md` + `design.md` + ficha + PWA + tests + mantenimiento) exige `15–40 h` de ingeniería antes de saber si ese modelo cuantitativo concreto despierta demanda real del usuario.
  3. El artículo `D6` (*Simulación de Monte Carlo en Excel y Python para Business Cases*, `#3` del backlog con ROI `82.3`, ya redactado en ES/EN en la rama `editorial/dec-d5-d13` para el `2026-12-13`) presenta un modelo determinista compacto (`CAPEX`, `CF1`, `g`, `WACC`, `10.000` iteraciones, `P10/P50/P90`, `P(VAN < 0)`, `Stage Gate`) ideal para validar un **mini-simulador interactivo embebido** dentro del propio artículo antes de decidir construir una aplicación dedicada.
- **Decisión:**
  1. **Embudo de Graduación en 3 Fases (*Validate-First*):**
     - **Fase 1 — Mini-Activo Embebido en el Artículo (`coste 2–4 h`, cuota `20 %`):** Shortcode Hugo reutilizable y autocontenido (`Zero-CDN`, `<= 15 KB` comprimido, sin frameworks externos, `100 %` cliente, modo oscuro/claro alineado con PaperMod, paridad bilingüe `ES ⇔ EN` y **paridad matemática exacta** con el código Python/Excel del post, Constitución Art. 1.3 y Art. 5). Incluye presets en 1 clic, canvas/SVG nativo de resultado inmediato (`< 16 ms`) y CTA contextual al Kit/Suite correspondiente (con datos dinámicos del resultado simulado).
     - **Fase 2 — Telemetría de Tracción Real (`D+30` / `D+60`):** Instrumentación uniforme vía `transport_type: 'beacon'` (`extend_footer.html`) emitiendo `sim_view` (al entrar en viewport con `IntersectionObserver`), `sim_interact` (al mover sliders o recalcular, con *debounce*), `sim_preset` (cambio de escenario/Stage-Gate) y `sim_cta_click` (salto a Kit/Checkout desde el mini-activo), diferenciando además tráfico proveniente de Dev.to/LinkedIn/GEO.
     - **Fase 3 — Compuerta de Graduación a App Dedicada (`/apps/` o *Hub de Simuladores*):** Un mini-simulador solo se promueve a App Dual-Mode independiente (con exportación PDF/Excel, BYOD CSV, deep-linking y ficha `data/apps/*.yaml`) si supera **al menos uno** de estos umbrales empíricos en `30–60` días: **`>= 100` eventos `sim_interact` externos netos**, **tasa de interacción `>= 15 %`** sobre lecturas del post, o **`>= 5` clics `sim_cta_click` / `>= 2` ventas atribuidas**. Los simuladores que no superen la compuerta permanecen como activos evergreen embebidos de coste de mantenimiento `0 €`.
  2. **Catálogo Priorizado de Mini-Simuladores (Negocio + Técnicos):**
     - *Piloto #1 (Negocio — `Hito 9.5e`, `13 Dic`):* **Monte Carlo CAPEX & VAN (`D6`)** → puente directo a `pack-business-case` (`9 €`), `suite-02` (`15 €`) y `mega-bundle` (`39 €`).
     - *Candidatos Negocio (`executive_b2b`):* **Colas de Little & Kingman (`D5`, ya en rama)** → `suite-03`; **Stock de Seguridad & ROP (`pack-stock`)**; **Frontera Pareto RICE/DAR (`suite-02`)**; **Curva S EVM & PERT 3 Puntos (`suite-03`)**.
     - *Candidatos Técnicos (`ai_systems`):* **Calculadora de Coste de Tokens, Context Bloat & ROI de Agent Harness (`D7` / `Helix`)**; **Estimador de Memoria y Latencia `pgvector` vs. Vector DB (`pgvector_vs_vectordb`)**.
  3. **Disciplina de Foco (`70 / 20 / 10`):** El piloto `9.5e` se ejecuta exclusivamente tras proteger la ventana de lanzamiento de `pack-obs` (`9 Dic`) y nunca puede retrasar `Hito 9.6` (`9 Dic`) ni `Hito 9.7` (`Helix` `19 Ene`).
- **Alternativas Descartadas:**
  - *Construir directamente una App completa `/apps/montecarlo/` antes del `13 Dic`:* Descartada por alto coste de oportunidad (`20–30 h`) en plena semana de lanzamiento de `pack-obs` y riesgo de sobre-ingeniería pre-validación (`00B-board-advisor`).
  - *Embeber Pyodide/Streamlit o librerías CDN (`Chart.js`/`Plotly`) en posts:* Descartada por penalizar LCP/INP (`> 500 KB`–`10 MB`), violar el patrón Zero-CDN y depender de terceros.
- **Consecuencias:**
  - Convierte artículos clave en **herramientas interactivas citables** imposibles de sustituir por un resumen LLM (reforzando GEO `0B` y el rescate PTR de Dev.to).
  - Crea una fábrica reproducible de validación de demanda real para futuras Apps y Suites B2B con inversión acotada (`2–4 h` por mini-activo) y coste operativo `0 €/mes`.

---

## ADR-039: Evolución a *Datalaria Agent Harness 2.0* (Alineación con *Building Reliable AI Agents with Gemini Neon 4*, 4 Capas *Learn / Guard / Review / Score* y Plan en 3 Olas)
- **Fecha:** 2026-12-02
- **Estado:** Aceptado (Ola 0 implementada en Hito `9.5f`; Ola 1 en Hitos `9.6b`–`9.6c` pre-Helix Launch Week; Ola 2 en Hitos `9.7d`–`9.7e`)
- **Contexto:**
  1. La auditoría arquitectónica de los 4 sistemas agénticos de Datalaria (**Datalaria OS**, **Helix**, **Scriba/Autopilot** y **Mercator**) frente al playbook oficial de Google *Building Reliable AI Agents with Gemini Neon 4* (20 secciones; `Agent system = Model + Tools + State + Control flow + Guardrails + Evals`) arrojó una madurez inicial de `6,8 / 10`: alta excelencia en determinismo ("Cerebro vs. Músculo", `ADR-024`) y control anti-bloat de fichas (`47–59` líneas vs. tope `85`), pero **7 brechas estructurales claras**:
     - **Context Bloat en Arranque (Layer 1):** [`specs/ROADMAP.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/ROADMAP.md) alcanzó **`299,8 KB` (`701` líneas)**, [`specs/DECISIONS.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/DECISIONS.md) **`118,8 KB`** y [`AGENTS.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/AGENTS.md) **`21,1 KB`**, penalizando cada sesión desde el paso 1 de arranque.
     - **Revisión en el Mismo Contexto (*Same-Context Roleplay*, Layer 3):** `10-security-privacy`, `11-qa-verifier`, `E07-editorial-qa` y `00B-board-advisor` operaban con frecuencia dentro de la misma ventana conversacional del constructor, sin aislamiento real de contexto ni contrato JSON estructurado (§15).
     - **Controles de Aplicación & Anti-Gaming (Layer 2 / CI):** Ausencia de un workflow CI de gobernanza (`governance.yml`), ausencia de bloqueo anti-gaming de tests/linters (`guard-diff`), `ops/helix/cli.py` limitando anti-bloat solo a `specs/squad/` con `&&` incompatible en PowerShell 5.1, y ausencia de `idempotency_key` *pre-flight* en herramientas de escritura de `autopilot/src/`.
     - **Evals & Observabilidad (Layer 4):** Cobertura `0 %` de evaluaciones de trayectoria/adversarias (`evals/`), vulnerabilidad de gaming en `score_spec_markdown()` y ausencia de trazas JSONL estructuradas (12 eventos §12) y telemetría de tasa de fallback LLM en `autopilot/src/brain.py`.
     - **Memoria Semántica & Hechos Efímeros:** Fechas y cifras transitorias incrustadas en fichas de agentes (`M01`–`M03`, `00`) y falta de `provenance`/`TTL` en aprendizajes §6, más solapes de escritura entre roles de los 3 escuadrones.
  2. La ventana comercial crítica (`pack-obs` Día D el `9 Dic 2026` y **Helix Launch Week** `12–16 Ene 2027`) exige cero distracción pre-`9 Dic` (`00B-board-advisor`: anti-over-engineering pre-venta) y maximizar el doble retorno empaquetando las capacidades de Harness en **Helix Starter (MIT)** y **Helix Pro Harness (`79 €`)**.
- **Decisión:**
  1. **Ejecución Disciplinada en 3 Olas (`Hitos 9.5f`, `9.6b`, `9.6c`, `9.7d`, `9.7e`):**
     - **Ola 0 (`Hito 9.5f`, `2 Dic`, `Gemini 4 Neon`):** Particionado de memoria caliente vs. fría (`ROADMAP.md` caliente `~32 KB < 45 KB` + archivo histórico [`specs/archive/ROADMAP_ARCHIVE_F0_F8.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/archive/ROADMAP_ARCHIVE_F0_F8.md), índice compacto [`specs/DECISIONS_INDEX.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/DECISIONS_INDEX.md), compactación de `AGENTS.md`), correcciones en `ops/helix/{cli,models,build_adapters}.py` (anti-bloat multi-escuadrón, eliminación de `&&` en defaults, `v1.2.0`), desacoplo de hechos efímeros en `M01`–`M03`/`00`, baja de `.github/workflows/debug_twitter.yml` y playbook de prompts en [`specs/squad-os/NEON4_HARNESS_ROADMAP.md`](file:///c:/Users/dalae/OneDrive/Emprendiendo/datalaria/specs/squad-os/NEON4_HARNESS_ROADMAP.md).
     - **Ola 1A (`Hito 9.6b`, `15–20 Dic`, `Gemini 4 Neon` → `Gemini 4 Hydrogen`):** Revisor independiente en contexto limpio (`ReviewerVerdict` JSON §15 vía subagente aislado para `10`/`11`/`E07`/`00B`), contrato Pydantic `HandoffPacket`, *Single-Writer Ownership Matrix* inter-escuadrón, `helix triage --squad`, CI `.github/workflows/governance.yml` y gate anti-gaming `helix guard-diff`.
     - **Ola 1B (`Hito 9.6c`, `21–30 Dic`, `Gemini 4 Hydrogen`):** Suite `evals/` v1 (25+ casos dorados y adversarios: triaje, `TRG-SEC`, embargo, PII, calibración *known-good/known-bad* de `SpecQualityScore` endurecido) y `ops/helix/tracing.py` (JSONL 12 eventos §12 sin secretos, coste `0 €`), empaquetables en `Hito 9.7` (*Helix Starter MIT* + *Pro Harness `79 €`*).
     - **Ola 2A (`Hito 9.7d`, `Feb 2027`, `Gemini 4 Hydrogen`):** Hardening de runtime Scriba (`autopilot/src/brain.py` con `GEMINI_MODEL` env, `response_schema` Pydantic v2, timeout y métrica `fallback_rate`; `idempotency_key` *pre-flight* + persistencia incremental por canal en `SocialMediaManager`/`NewsletterManager`; suite `evals/scriba_autopilot/` con mocks).
     - **Ola 2B (`Hito 9.7e`, `Feb–Mar 2027`, `Gemini 4 Neon` + `Gemini 4 Hydrogen`):** Nodo de política determinista comercial (`ops/pulse/check_commercial_guards.py` con lock Brevo `E05`/`M03`, coherencia de precios y embargos), skills progresivas para Scriba y Mercator (`.agents/skills/{scriba-editorial-ops,mercator-growth-ops}/`), y `specs/squad-os/lessons_ledger.yaml` (`provenance`, `confidence`, `expires_at`) con flujo obligatorio *Incidente → Regresión*.
  2. **Invariantes Preservadas (`INV-OS-2` / `ADR-024`):** Los 12 agentes de `specs/squad/01..12` permanecen 100 % intactos para su comercialización; se rechaza introducir frameworks pesados (LangGraph/CrewAI/ADK runtime) o bases vectoriales innecesarias para memoria de reglas en Estadio 1; Mercator mantiene cero duplicación de QA.
- **Alternativas Descartadas:**
  - *Reescribir los 3 escuadrones sobre un motor de grafos pesado en runtime:* Descartada por infringir `ADR-024`, `INV-HELIX-5` (0 dependencias) y la propia §2 del playbook de Google (*"When not to use a graph"*).
  - *Ejecutar toda la Ola 1 antes del 9 Dic:* Descartada por `00B-board-advisor` al poner en riesgo el foco de ejecución del Día D de `pack-obs` (`Hito 9.6`).
- **Consecuencias:**
  - Ahorro inmediato de `~89 %` en bytes cargados en el paso 1 de arranque (`ROADMAP.md` `299,8 KB` → `~32 KB < 45 KB`, 1 lectura íntegra) a coste `0 €`.
  - Eleva el valor comercial tangible de **Datalaria Helix** en la *Helix Launch Week* (`12–16 Ene 2027`) al convertir los patrones de producción de Google Neon 4 en código verificable y vendible.




