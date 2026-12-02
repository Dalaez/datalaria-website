---
title: "Simulación de Monte Carlo en Excel y Python: Más Allá del VAN Determinista"
date: 2026-12-13
draft: false
cover:
  image: "cover.png"
  alt: "Distribución Monte Carlo de 10.000 escenarios de VAN y TIR frente al caso base determinista"
  caption: "Monte Carlo en Excel y Python — P10 / P50 / P90 del VAN y riesgo real de inversión"
  relative: true
images: ["cover.png", "monte_carlo_npv_distribution.png", "monte_carlo_flow.png"]
category: "Estrategia y Operaciones"
categories: ["Finanzas Corporativas", "Estrategia Corporativa", "Excel & Python", "Toma de Decisiones", "Estrategia y Operaciones"]
tags: ["Monte Carlo", "Business Case", "VAN", "TIR", "Excel", "Python", "NumPy", "INV.NORM", "Suite 02", "Mega Bundle"]
description: "Aprende de forma visual cómo simular 10.000 escenarios en NumPy y Excel sin VBA (INV.NORM), medir VAN/TIR en P10/P50/P90 y blindar tu Business Case."
summary: "Presentar un Business Case con un único VAN 'promedio' ante el CFO es como cruzar un río cuya profundidad media es de 1 metro sin mirar si hay una poza de 3 metros en mitad del cauce. En esta guía práctica hacemos fácil la simulación de Monte Carlo: comparamos el caso determinista engañoso con 10.000 escenarios reales en NumPy (Python), explicamos cómo replicarlo en Excel en 4 clics sin VBA usando INV.NORM + Tabla de Datos, interpretamos P10/P50/P90 y lo conectamos con Business Case (9 €), Suite 02 (15 €) y Mega Bundle (39 €)."
translationKey: "monte-carlo-business-case"
---

Imagina que un ingeniero te asegura que un río tiene **1 metro de profundidad media** y te anima a cruzarlo andando sin salvavidas. El promedio suena tranquilizador, hasta que descubres demasiado tarde que la primera mitad mide 20 centímetros y en el centro hay un pozo de 3 metros donde no haces pie.

En finanzas estadísticas eso tiene nombre propio: **el Defecto de los Promedios** (*The Flaw of Averages*, de Sam Savage). Y ocurre todos los lunes en miles de comités de inversión cuando alguien defiende un proyecto de `250.000 €` con una única columna en Excel: *"Coste inicial `250k €`, ingresos crecientes al `12 %`, VAN positivo de `+67.623 €` y TIR del `21,2 %`. Proyecto aprobado"*.

Ese único número oculta la pregunta que de verdad quita el sueño al Director Financiero (CFO): **si el proyecto se desvía un poco en coste y las ventas arrancan más despacio de lo esperado, ¿qué probabilidad real tenemos de perder dinero?** Con una simulación de **Monte Carlo** pasas de cruzar los dedos a contestar esa pregunta en cinco minutos, tanto en **Python** como en **Excel sin una sola macro VBA**.

> ⚡ **Incluye mini-simulador interactivo en el navegador:** si quieres probar ya tus propios supuestos de `CAPEX`, `WACC`, crecimiento y el recorte de riesgo con *Stage-Gate* sobre `10.000` escenarios, [salta directo al simulador Monte Carlo ↓](#simulador-monte-carlo).

---

## 1. Respuesta Directa (GEO): Determinista vs. Estocástico en un Business Case

**Un Business Case determinista sustituye cada variable incierta (CAPEX, flujo del año 1, crecimiento) por su promedio, devolviendo un único VAN ficticio sin medida de probabilidad; la Simulación de Monte Carlo sustituye esos puntos fijos por distribuciones aleatorias (por ejemplo `=INV.NORM(ALEATORIO(); media; desv)` en Excel o `rng.normal()` en NumPy), calcula 10.000 futuros posibles y entrega la curva completa de riesgo (P10 pesimista, P50 mediana, P90 optimista y probabilidad exacta de VAN < 0).**

### ¿Qué es exactamente la Simulación de Monte Carlo? (En 60 segundos)

Si nunca la has usado antes, no te dejes intimidar por el nombre: la técnica nació en los años 40 de la mano de Stanislaw Ulam y [John von Neumann](/es/posts/john_von_neumann/) y se bautizó así por el famoso **casino de Montecarlo (Mónaco)** porque se apoya exactamente en el mismo principio que tirar unos dados miles de veces para medir tus probabilidades reales antes de apostar.

En lugar de hacer **una sola cuenta optimista** en tu hoja de cálculo, una simulación de Monte Carlo sigue 3 pasos muy sencillos:
1. **Cambias cada número fijo por un rango realista:** en vez de decir *"el proyecto costará exactamente `250.000 €`"* o *"venderemos `85.000 €` el primer año"*, defines un valor esperado y cuánto suele desviarse hacia arriba o hacia abajo (su volatilidad $\sigma$).
2. **Haces que el ordenador «viva» el proyecto 10.000 veces:** en cada repetición (escenario), sortea una combinación distinta de coste, ventas iniciales y crecimiento, y calcula el VAN y la TIR de ese futuro concreto.
3. **Lees el mapa completo de probabilidades:** en lugar de un único número que te da falsa seguridad, obtienes un histograma con **qué porcentaje de futuros pierden dinero (`VAN < 0`)**, cuánto puedes perder si se tuercen las cosas (**`P10`**, el 10 % peor de los casos) y cuánto puedes ganar si el viento sopla a favor (**`P90`**).

Es una técnica universal: sirve igual para validar una inversión de **`5.000 €`** de un negocio pequeño o un autónomo que un proyecto industrial o de IA de **`750.000 €`**.

{{< mermaid image="monte_carlo_flow.png" alt="Pipeline de Simulación Monte Carlo en Excel y Python para decisiones CAPEX" >}}
flowchart TD
    SUP["Supuestos con Incertidumbre<br/>CAPEX, Ventas Y1 y Crecimiento g"] --> DIST["Modelado Probabilístico<br/>NumPy Normal / Excel INV.NORM"]
    DIST --> SIM["10.000 Escenarios Cruzados<br/>DCF por cada iteración con WACC"]
    SIM --> OUT["Curva VAN & TIR Completa<br/>P10 Pesimista · P50 Mediana · P90"]
    OUT -->|"P(VAN < 0) > Umbral"| GATE["Stage Gate & Kill Criteria<br/>Dividir CAPEX en tramos o rediseñar"]
    OUT -->|"P10 / P50 Sólidos"| GO["Aprobación Blindada CFO<br/>Business Case 9€ + Suite 02"]
{{< /mermaid >}}

---

## 2. Caso Real Paso a Paso: El Proyecto Que Parecía "Infalible"

Pongamos un ejemplo cotidiano fácil de visualizar. Tu empresa quiere lanzar una nueva plataforma o línea de automatización a **4 años** con una tasa de descuento (**WACC**) del **`10 %`**. En la hoja tradicional, metemos los tres promedios esperados:

* **Inversión inicial (CAPEX):** `250.000 €`
* **Flujo de caja neto Año 1:** `85.000 €`
* **Crecimiento anual del flujo (años 2 a 4):** `+12 %` anual

Si calculas el **VAN determinista** tradicional con esos tres números fijos, sale un resultado brillante:
* **VAN Caso Base Determinista:** **`+67.623 €`**
* **TIR Caso Base Determinista:** **`21,2 %`** (más del doble que el `10 %` del WACC).

Cualquier comité tradicional firmaría el cheque ahí mismo. **Pero en el mundo real nadie clava los tres números a la vez.** ¿Qué ocurre si modelamos la incertidumbre realista observada en proyectos similares?
* El **CAPEX** puede desviarse ($\sigma = 42.000\text{ €}$).
* Las **ventas del Año 1** pueden enfriarse o acelerar ($\sigma = 26.000\text{ €}$).
* La **tasa de crecimiento** oscila según el mercado ($\sigma = 8\ \%$).

### Pruébalo en Vivo Antes de Ver el Código (`10.000` Escenarios en Tu Navegador)

Ajusta los deslizadores con las cifras de este proyecto —o introduce las de tu propia propuesta CAPEX— y pulsa **`Activar Stage-Gate (90k + 160k €)`** para ver en tiempo real cómo se recorta la cola roja de pérdidas:

{{< sim-monte-carlo id="simulador-monte-carlo" >}}

---

## 3. Simulación en Python con `10.000` Escenarios (`NumPy`)

En lugar de inventar "3 escenarios a ojo" (Optimista / Base / Pesimista), lanzamos **`10.000` combinaciones aleatorias coherentes** en diez líneas de **NumPy** y medimos qué pasa de verdad con nuestro dinero:

```python
import numpy as np

def solve_irr(cashflows: np.ndarray) -> float:
    """TIR exacta por bisección sobre [-CAPEX, CF1, CF2, CF3, CF4]."""
    lo, hi = -0.85, 2.50
    t = np.arange(len(cashflows), dtype=float)
    f_lo = np.sum(cashflows / ((1.0 + lo) ** t))
    if f_lo * np.sum(cashflows / ((1.0 + hi) ** t)) > 0:
        return float("nan")
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        f_mid = np.sum(cashflows / ((1.0 + mid) ** t))
        if abs(f_mid) < 1e-4:
            return mid
        if f_lo * f_mid <= 0:
            hi = mid
        else:
            lo, f_lo = mid, f_mid
    return 0.5 * (lo + hi)

rng = np.random.default_rng(42)
n_sim, wacc = 10_000, 0.10
disc = (1.0 + wacc) ** np.array([1.0, 2.0, 3.0, 4.0])

capex = np.clip(rng.normal(250_000.0, 42_000.0, n_sim), 150_000.0, 450_000.0)
cf1   = np.clip(rng.normal(85_000.0,  26_000.0, n_sim),  10_000.0, 180_000.0)
g     = np.clip(rng.normal(0.12, 0.08, n_sim), -0.25, 0.45)

cfs = cf1[:, None] * ((1.0 + g[:, None]) ** np.array([0.0, 1.0, 2.0, 3.0])[None, :])
npv = -capex + np.sum(cfs / disc[None, :], axis=1)
```

### Lo Que Descubren los `10.000` Futuros (`P10 / P50 / P90`)

| Métrica Financiera | Hoja Determinista (Promedios) | **P10 (Escenario Adverso)** | **P50 (Mediana Real)** | **P90 (Escenario Favorable)** | Media Estocástica |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **VAN (Valor Actual Neto)** | `+67.623 €` | **`-70.344 €`** | **`+68.385 €`** | **`+217.502 €`** | `+72.013 €` |
| **TIR (Tasa Interna Retorno)** | `21,2 %` | **`-2,3 %`** | **`21,5 %`** | **`46,6 %`** | — |
| **Probabilidad de Pérdida (`VAN < 0`)** | *"Invisible"* (`0 %` aparente) | **⚠️ `26,1 %`** (1 de cada 4 casos destruye caja) | — | — | `50,4 %` iguala o supera al Base |

![Distribución del VAN tras 10.000 escenarios Monte Carlo comparada con el Caso Base](monte_carlo_npv_distribution.png)

Fíjate en la fotografía real del gráfico: aunque la mediana (`+68.385 €`) y el potencial optimista (`+217.502 €` en el `P90`) confirman que el proyecto tiene sentido económico, **existe un `26,1 %` de probabilidad de perder hasta `-70.344 €` (`P10`)** si concurren desvíos en CAPEX y una rampa comercial más lenta.

---

## 4. Cómo Replicarlo en Excel en 4 Clics (100 % Sin Macros VBA)

Lo mejor de esta técnica es que **no necesitas saber programar ni comprar licencias caras** (como *@RISK* o *Crystal Ball*) para llevarla mañana a tu Excel de dirección. Basta con combinar `INV.NORM` + `ALEATORIO()` + una **Tabla de Datos**:

1. **Sustituye tus 3 celdas fijas de entrada por celdas aleatorias:**
   - Celda **CAPEX**: `=MAX(150000; MIN(450000; INV.NORM(ALEATORIO(); 250000; 42000)))` *(en inglés: `NORM.INV(RAND(); ...)`)*
   - Celda **Flujo Año 1**: `=MAX(10000; MIN(180000; INV.NORM(ALEATORIO(); 85000; 26000)))`
   - Celda **Crecimiento $g$**: `=MAX(-0,25; MIN(0,45; INV.NORM(ALEATORIO(); 0,12; 0,08)))`
   *(Cada vez que pulsas `F9`, todo tu Business Case recalcula un futuro nuevo posible).*
2. **Prepara una columna con `1.000` o `5.000` filas numeradas** (por ejemplo `1` a `1000` en `A10:A1009`) y en `B9` enlaza directamente tu celda de **VAN (`=B4`)** y en `C9` tu celda de **TIR (`=B5`)**.
3. **Lanza las 1.000 simulaciones sin código:** Selecciona el bloque `A9:C1009` → pestaña **Datos → Análisis de hipótesis → Tabla de datos**. Deja vacía "Celda de entrada (fila)" y apunta "Celda de entrada (columna)" a cualquier celda vacía (por ejemplo `Z1`). Pulsa **Aceptar**.
4. **Saca tu tablero `P10 / P50 / P90`:** En tres celdas resumen calcula `=PERCENTIL.INC(B10:B1009; 0,10)`, `=PERCENTIL.INC(B10:B1009; 0,50)`, `=PERCENTIL.INC(B10:B1009; 0,90)` y `=CONTAR.SI(B10:B1009; "<0") / CONTAR(B10:B1009)` para mostrar al comité tu porcentaje exacto de riesgo.

---

## 5. Cómo Blindar el "Sí" Ante el CFO Sin Paralizar el Proyecto

Un error habitual al presentar un `26,1 %` de riesgo no es que te cancelen el proyecto, sino **no proponer cómo cortar la cola roja antes de gastar todo el dinero**:

* **Regla de Oro para el Comité (Desembolso por Tramos / *Stage Gates*):** Propón dividir los `250.000 €` en **dos tramos condicionados**: apruebas primero `90.000 €` para validar prototipo y primeros clientes piloto; solo liberas los `160.000 €` restantes si las métricas de conversión confirman que estás en el lado derecho del histograma. Así transformas un riesgo abierto de `-70.344 €` en una opción acotada —[compruébalo en 1 clic activando **`Stage-Gate`** en el simulador de arriba ↑](#simulador-monte-carlo).

---

## 6. De Tu Simulación a un Arsenal C-Level Listo para el Consejo

Si quieres partir ya de modelos auditados en **Excel y PowerPoint 16:9** sin construir desde cero el motor de flujos descontados, el WACC ni la sensibilidad Tornado antes de añadir tu pestaña `INV.NORM`:

1. **[Business Case Financiero (9 € — antes 29 €)](/es/posts/business-case-financiero-van-tir/):** plantilla DCF a 3 y 5 años, cálculo CAPM/WACC, VAN, TIR, MIRR, Payback descontado y Gráfico Tornado automatizado con Slide lista para el CFO.
2. **[Suite 02: Toma de Decisiones & Priorización (15 € — ahorro 25 %)](/es/recursos/#suite-02):** combina la [Matriz DAR](/es/posts/toma-decisiones-priorizacion-framework-cuantitativo/), Priorización RICE/ICE y el Business Case Financiero completo para elegir *qué* proyectos merecen capital antes de simular riesgos.
3. **[Mega Bundle Total: Las 3 Suites · 13 Kits (39 € — ahorro >52 %)](/es/recursos/#mega-bundle):** todo el [ecosistema cuantitativo de estrategia, decisiones y control operativo](/es/posts/executive-decision-packs-framework-cuantitativo/) (incluyendo PERT y EVM) en edición dual ES/EN.

{{< product-card
  variant="compact"
  title="Executive Decision Pack: Business Case Financiero (VAN, TIR & Tornado)"
  price="9€"
  original_price="29€"
  badge="📈 Base Perfecta para Monte Carlo"
  icon="📈"
  checkout_url="https://datalaria.lemonsqueezy.com/checkout/buy/c2ff153f-2f95-4671-ab14-1b8e02301079?embed=1"
  button_text="Descargar Business Case • 9€"
  guide_url="/es/posts/business-case-financiero-van-tir/"
  guide_text="Ver Guía DCF + WACC"
  details_target="/es/recursos/#mega-bundle"
  details_text="O ahorra >52% con Suite 02 (15€) y Mega Bundle (39€) →"
  deliverables="Excel 2016/365 sin VBA | Deck PPTX 16:9 CFO | Guía PDF"
>}}
Incluye el modelo institucional DCF a 5 años (VAN, TIR, MIRR, Payback y Tornado) donde enchufar `=INV.NORM(...)` en minutos. Disponible individual (**9 €**), dentro de [**Suite 02 (15 €)**](/es/recursos/#suite-02) o en el [**Mega Bundle Total (39 €)**](/es/recursos/#mega-bundle).
{{< /product-card >}}

---

### En Resumen: 3 Preguntas Antes de Pedir Presupuesto

1. ¿Qué variable dispara más mi riesgo en el Gráfico Tornado (CAPEX, precio o rampa comercial)?
2. ¿Cuál es mi **`VAN P10`** y mi probabilidad exacta de **`VAN < 0`** si ejecuto 1.000 escenarios con `INV.NORM`?
3. ¿Puedo partir el CAPEX en dos *stage gates* para blindar la aprobación del CFO?

¿Cuál de tus inversiones actuales aprobaría o suspendería un examen P10 con 10.000 escenarios?
