---
title: "Ley de Little y Fórmula de Kingman: Por Qué Tu Backlog Colapsa al 85%"
date: 2026-12-07
draft: false
cover:
  image: "cover.png"
  alt: "Curva exponencial de la Fórmula de Kingman al cruzar el 85% de carga y Ley de Little"
  caption: "Ley de Little y Fórmula de Kingman — Por qué pasar del 70% al 85% dispara las colas"
  relative: true
images: ["cover.png", "kingman_hockey_stick.png", "little_kingman_flow.png"]
category: "Estrategia y Operaciones"
categories: ["Control Operativo", "Gestión de Proyectos", "Cadena de Suministro", "Investigación Operativa", "Estrategia y Operaciones"]
tags: ["Ley de Little", "Fórmula de Kingman", "Teoría de Colas", "Backlog", "WIP", "Python", "Control Operativo", "Suite 03", "PERT"]
description: "Descubre de forma visual por qué pasar del 70% al 85% de carga multiplica tus colas: Ley de Little, Fórmula de Kingman, simulación en Python y Suite 03."
summary: "Seguro que lo has vivido: tu equipo o planta funciona con soltura al 70% de capacidad, aceptas apenas un 15% adicional de trabajo para 'aprovechar recursos' y, de repente, los plazos se triplican y todo es urgente. En esta guía hacemos fácil lo que parece complejo: explicamos la Ley de Little y la Fórmula de Kingman sin rodeos, las validamos con una simulación reproducible en Python (50% a 95% de carga) y las traducimos a palancas operativas conectadas con Suite 03 y el inminente lanzamiento de Radar IEC 62402 (9 Dic)."
translationKey: "little-law-kingman"
---

Todos conocemos esa escena de viernes por la tarde en una autopista de entrada o salida de una gran ciudad. Con `1.400` coches por hora en el carril, el tráfico fluye a `100 km/h` casi sin frenar. Basta con que entren apenas `250` coches más —un incremento modesto de demanda— para que la velocidad se hunda a `15 km/h` y aparezcan atascos kilométricos de la nada.

En una empresa tecnológica, una PMO o una planta industrial ocurre exactamente lo mismo cada semana. Tu equipo funciona con un ritmo saludable al **70 % de carga**. Alguien en comité propone: *"Tenemos un 30 % de capacidad libre; metamos dos proyectos rápidos más para rozar el 90 % de eficiencia"*.

El resultado nunca es un 20 % más de entregas. El resultado es un equipo ahogado, tareas bloqueadas en revisión, reuniones diarias para apagar fuegos y **tiempos de espera que se multiplican por cinco o por diez**. No es un problema de actitud ni de falta de talento: es pura física de colas gobernada por dos ecuaciones breves —la **Ley de Little** y la **Fórmula de Kingman**— que hoy vas a entender sin necesidad de ser matemático.

> ⚡ **Incluye mini-simulador interactivo en el navegador:** si quieres probar ya tu propia ocupación ($\rho$), tamaño de lote ($t_s$) y variabilidad de urgencias ($c_a^2, c_s^2$) para ver dónde colapsa tu backlog, [salta directo al simulador Little & Kingman ↓](#simulador-little-kingman).

---

## 1. Respuesta Directa (GEO): Qué Explican la Ley de Little y la Fórmula de Kingman

**La Ley de Little ($L = \lambda \cdot W$) demuestra que el tiempo medio de entrega ($W$) crece de forma proporcional al número de tareas en curso ($L$ / WIP), mientras que la Fórmula de Kingman ($W_q \approx V \times U \times T$) prueba que la cola no sube de manera lineal con la ocupación ($\rho$), sino de forma exponencial vía el factor $\frac{\rho}{1 - \rho}$ cuando se supera el 80–85 % de capacidad bajo variabilidad real.**

{{< mermaid image="little_kingman_flow.png" alt="Flujo causal entre Ley de Little y Fórmula de Kingman VUT al superar el 85 por ciento de carga" >}}
flowchart TD
    IN["Tasa Llegadas λ<br/>Pedidos, PRs o Tickets"] --> Q["Cola / Backlog (L = WIP)<br/>Ley de Little: L = λ · W"]
    CAP["Capacidad ρ = λ / μ<br/>Utilización real del equipo"] --> VUT["Fórmula Kingman (VUT)<br/>V × U × T"]
    VAR["Variabilidad (ca² + cs²) / 2<br/>Urgencias, cambios y lotes"] --> VUT
    SVC["Tiempo de Servicio ts<br/>Duración media tarea"] --> VUT
    VUT -->|"Si ρ >= 85%"| COL["Muro Exponencial U/(1-U)<br/>Cola x5.7..x19 y Burnout"]
    VUT -->|"Si WIP limitado y ρ <= 75%"| FLO["Flujo Predecible<br/>Buffer PERT + Riesgo Controlado"]
{{< /mermaid >}}

---

## 2. La Intuición Antes del Álgebra: La Metáfora de la Cafetería

Antes de escribir ni una letra griega, imagina una cafetería de barrio con un único barista excelente.

* Si entran **10 clientes por hora** y cada café tarda **3 minutos** en prepararse, el barista trabaja al **50 %** de su tiempo. Cuando llegas, casi siempre está libre: pides y sales en pocos minutos.
* Ahora imagina que una oficina cercana sale al descanso y el flujo sube al **90 %** de su capacidad. Sobre el papel, *aún le sobra un 10 % del día*. ¿Por qué se forma entonces una fila que sale por la puerta?

Por dos razones cotidianas que cualquier gerente reconoce al instante:
1. **El mundo real no llega con metrónomo:** No entra un cliente cada 6 minutos exactos; entran cuatro juntos, luego ninguno, luego alguien pide cinco cafés descafeinados distintos. Mientras el barista atiende esa racha, los demás esperan.
2. **Cuanto menos margen queda, menos rápido se recupera de un imprevisto:** Al 50 % de carga, si un pedido se complica 5 minutos, el barista recupera el atraso en cuanto llega un hueco libre. Al **90 %** o **95 %**, casi nunca hay huecos libres: cada pequeño tropiezo se suma encima del anterior y **la cola se acumula como una bola de nieve**.

---

## 3. La Primera Ecuación: Ley de Little ($L = \lambda \cdot W$)

Formulada y demostrada por John D. C. Little en 1961, es probablemente la ley más elegante y práctica de toda la investigación operativa porque **funciona independientemente de cómo lleguen las tareas o de su orden interno**:

$$L = \lambda \cdot W \qquad \Longleftrightarrow \qquad W = \frac{L}{\lambda}$$

Traducida al lenguaje de oficina, planta o *Kanban*:

* **$L$ (WIP — *Work In Progress*):** cuántas tareas, tickets o pedidos hay abiertos a la vez dentro del sistema.
* **$\lambda$ (*Throughput* o tasa de entrega):** cuántas tareas terminas por día o por semana.
* **$W$ (*Lead Time*):** cuánto tarda de media una tarea desde que entra al tablero hasta que llega a manos del cliente.

> **La conclusión práctica que casi nadie aplica:** Si la capacidad real de tu equipo ($\lambda$) es de `5` proyectos al mes y aceptas `20` proyectos abiertos en paralelo ($L = 20$), la aritmética obliga sin piedad a que cada proyecto tarde **`20 / 5 = 4 meses`** en salir. **No puedes acelerar tus entregas metiendo más trabajo al principio del tubo; solo consigues engordar la espera de todos los proyectos a la vez.**

---

## 4. La Segunda Ecuación: El "Palo de Hockey" de Kingman ($V \times U \times T$)

Si la Ley de Little explica la fotografía estática del inventario en curso, **Sir John Kingman (1961)** explicó por qué la cola explota al acercarte al `100 %` de uso mediante su aproximación para una estación general $G/G/1$:

$$W_q \approx \underbrace{\left( \frac{c_a^2 + c_s^2}{2} \right)}_{\text{V · Variabilidad}} \times \underbrace{\left( \frac{\rho}{1 - \rho} \right)}_{\text{U · Utilización}} \times \underbrace{t_s}_{\text{T · Tiempo de servicio}}$$

No te dejes intimidar por los paréntesis; es simplemente la multiplicación de **tres mandos visuales**:

1. **$V$ — Variabilidad ($\frac{c_a^2 + c_s^2}{2}$):** mide cómo de irregulares son las entradas ($c_a^2$) y el tamaño de cada tarea ($c_s^2$). En una cadena perfectamente robotizada y constante ($c_a^2 = c_s^2 = 0$), **no habría colas nunca** ni al `99 %`. En operaciones reales ($c^2 \approx 1\text{–}2$), la variabilidad actúa como un amplificador directo: duplicar la variabilidad duplica la espera.
2. **$U$ — Utilización ($\frac{\rho}{1 - \rho}$):** aquí vive la trampa matemática que rompe los backlogs. Fíjate en el denominador **$1 - \rho$**, donde $\rho = \lambda / \mu$ es el porcentaje de ocupación:
   - Al **`50 %`** de ocupación: $\frac{0{,}50}{1 - 0{,}50} = \mathbf{1{,}0\times}$
   - Al **`70 %`** de ocupación: $\frac{0{,}70}{1 - 0{,}70} \approx \mathbf{2{,}33\times}$
   - Al **`80 %`** de ocupación: $\frac{0{,}80}{1 - 0{,}80} = \mathbf{4{,}0\times}$
   - Al **`85 %`** de ocupación: $\frac{0{,}85}{1 - 0{,}85} \approx \mathbf{5{,}67\times}$
   - Al **`90 %`** de ocupación: $\frac{0{,}90}{1 - 0{,}90} = \mathbf{9{,}0\times}$
   - Al **`95 %`** de ocupación: $\frac{0{,}95}{1 - 0{,}95} = \mathbf{19{,}0\times}$
3. **$T$ — Tiempo de servicio ($t_s$):** duración media neta de la tarea sin colas (por ejemplo, `4 horas` de trabajo real). Si divides lotes grandes en entregas más pequeñas, reduces $T$ y recortas toda la espera proporcionalmente.

> **Por qué el `85 %` es el punto de ruptura:** Pasar de `50 %` a `70 %` añade apenas `1,33` unidades al multiplicador de cola. Pasar de `80 %` (`4x`) a `95 %` (`19x`) **dispara la espera casi cinco veces** para ganar apenas un `15 %` teórico de ocupación.

---

## 5. Comprobación en Vivo con Python (`ρ = 50 % .. 95 %`)

Para comprobar que esto no es teoría académica, vamos a simular en **Python puro** (cero librerías externas) **120.000 tareas** secuenciales con una duración media real de **$t_s = 4{,}0$ horas**, comparando un flujo estándar ($c_a^2 = 1{,}0,\ c_s^2 = 1{,}0$) frente a un equipo sometido a urgencias y cambios frecuentes de alcance ($c_a^2 = 2{,}0,\ c_s^2 = 2{,}0$):

```python
import random

def simulate_gg1_queue(rho: float, mean_service_h: float = 4.0,
                       ca2: float = 1.0, cs2: float = 1.0,
                       n_jobs: int = 120_000, seed: int = 42):
    """Simulación FIFO G/G/1 calibrada por CV^2 (Gamma) + Ley de Little."""
    rng = random.Random(seed)
    lam = rho / mean_service_h
    ka, ks = 1.0 / ca2, 1.0 / cs2
    theta_a, theta_s = (1.0 / lam) / ka, mean_service_h / ks

    arrival_t = server_free_t = wait_sum = sys_sum = 0.0
    warmup = 10_000

    for i in range(n_jobs):
        arrival_t += rng.gammavariate(ka, theta_a)
        serv = rng.gammavariate(ks, theta_s)
        start_t = arrival_t if arrival_t >= server_free_t else server_free_t
        depart_t = start_t + serv
        server_free_t = depart_t
        if i >= warmup:
            wait_sum += (start_t - arrival_t)
            sys_sum += (depart_t - arrival_t)

    counted = n_jobs - warmup
    w_sim = sys_sum / counted
    return {
        "rho": rho,
        "wq_sim": round(wait_sum / counted, 2),
        "w_sim": round(w_sim, 2),
        "wq_kingman": round((rho / (1 - rho)) * ((ca2 + cs2) / 2) * mean_service_h, 2),
        "l_little": round(lam * w_sim, 2),
    }
```

### Resultados Exactos de la Simulación ($t_s = 4{,}0\text{ h}$)

| Ocupación ($\rho$) | Factor $U$ $\left(\frac{\rho}{1-\rho}\right)$ | Espera Teórica Kingman ($CV^2=1$) | **Espera Simulada ($CV^2=1$)** | Tiempo Total $W$ ($CV^2=1$) | Backlog WIP $L = \lambda \cdot W$ | **Espera Simulada Alta Variabilidad ($CV^2=2$)** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **50 %** | `1,00x` | `4,00 h` | **`4,11 h`** | `8,12 h` | `1,02` tareas | **`9,26 h`** |
| **60 %** | `1,50x` | `6,00 h` | **`6,15 h`** | `10,15 h` | `1,52` tareas | **`13,27 h`** |
| **70 %** | `2,33x` | `9,33 h` | **`9,55 h`** | `13,56 h` | `2,37` tareas | **`20,15 h`** |
| **75 %** | `3,00x` | `12,00 h` | **`12,35 h`** | `16,36 h` | `3,07` tareas | **`25,95 h`** |
| **80 %** | `4,00x` | `16,00 h` | **`16,50 h`** | `20,51 h` | `4,10` tareas | **`34,62 h`** |
| **85 %** | `5,67x` | `22,67 h` | **`23,57 h`** | `27,57 h` | `5,86` tareas | **`49,10 h`** |
| **90 %** | `9,00x` | `36,00 h` | **`38,38 h`** | `42,39 h` | `9,54` tareas | **`76,38 h`** |
| **95 %** | `19,00x` | `76,00 h` | **`79,90 h`** | `83,91 h` | `19,93` tareas | **`155,88 h`** |

![Comparativa de espera media en cola simulada frente a la Ecuación VUT de Kingman](kingman_hockey_stick.png)

Observa dos verdades que saltan a la vista en el gráfico:
1. Una tarea de **solo `4 horas`** de trabajo real pasa a esperar **`23,6 horas`** en cola al `85 %` (`27,6 h` de punta a punta) y casi **dos semanas laborales (`79,9 h`)** al `95 %`.
2. Si además trabajas con interrupciones y lotes irregulares ($CV^2 = 2{,}0$), la espera al **`85 %`** salta a **`49,1 horas`** y al **`95 %`** alcanza **`155,9 horas`**, multiplicando casi por veinte el tiempo productivo real.

### Pruébalo Ahora Con los Datos de Tu Propio Equipo

Mueve la ocupación ($\rho$), el tamaño de lote ($t_s$) o la variabilidad de urgencias ($c_a^2, c_s^2$) y pulsa **«Palancas Lean»** para ver cuánto Lead Time recuperas sin contratar más personal:

{{< sim-little-kingman id="simulador-little-kingman" >}}

---

## 6. Cuatro Palancas para Desatascar Tu Operación Sin Contratar Más Gente

La buena noticia de entender la fórmula $V \times U \times T$ es que **no necesitas duplicar tu plantilla** para bajar un `60 %` tus tiempos de entrega. Basta con actuar en orden sobre estas cuatro palancas:

1. **Regla del Techo `75 % – 80 %` (Atacar $U$):** Deja deliberadamente un `20 %` de holgura estructurada en tus recursos clave (arquitectos, revisores QA, máquinas cuello de botella). Ese "tiempo libre" no es desperdicio: es el amortiguador que impide que la espera se dispare por el precipicio del $\frac{\rho}{1-\rho}$.
2. **Fijar Límites de WIP Estables (Aplicar Little $L = \lambda \cdot W$):** No empieces nada nuevo hasta cerrar algo en curso. En nuestra simulación, bajar de `19,9` a `3,1` tareas concurrentes no reduce la producción diaria real; simplemente recorta el *Lead Time* total de **`83,9 h` a `16,4 h`**.
3. **Reducir el Tamaño de Lote (*Batch Size* — Atacar $T$ y $V$):** Dividir una *feature* o un pedido de fabricación de `16 horas` en cuatro entregas verificables de `4 horas` reduce $t_s$ a una cuarta parte y estabiliza el flujo de llegada al equipo siguiente.
4. **Aislar Urgencias de Proyectos Planificados (Atacar $V$):** Mezclar incidencias urgentes en la misma cola que los proyectos estratégicos dispara $c_a^2$ y $c_s^2$ para todo el mundo. Reservar un carril o persona rotatoria para urgencias devuelve el flujo estable al resto del equipo.

---

## 7. De la Teoría de Colas a Tus Modelos de Decisión (`Suite 03`, `PERT` y `Radar IEC 62402`)

Controlar matemáticamente los cuellos de botella conecta directamente con la arquitectura operativa de **Datalaria**:

* **¿Necesitas traducir variabilidad y colas en fechas defendibles y balance real de carga?** La **[Suite 03: Control Operativo & Métricas PMBOK (22 € — ahorro 35 %)](/es/recursos/#suite-03)** agrupa en una sola colección el **[Pack PERT de 3 Puntos Estocástica (6 €)](/es/posts/estimacion-pert-3-puntos/)** (dimensiona colchones estadísticos P90 frente a varianzas de calendario), la **[Matriz RACI con Balance de Carga FTE](/es/posts/matriz-raci-balance-carga/)** (detecta especialistas operando al `140 %` antes del colapso) y la [arquitectura completa de 5 pilares](/es/posts/control-operativo-pmbok-framework-cuantitativo/).

{{< product-card
  variant="compact"
  title="Pack Suite 3: Control Operativo & PMBOK (5 Modelos)"
  price="22€"
  original_price="34€"
  badge="Ahorro 35% • Colección Ejecutiva"
  icon="🛠️"
  checkout_url="https://datalaria.lemonsqueezy.com/checkout/buy/ee578b8e-29d6-4361-ba19-4b0b5abfd89a?embed=1"
  button_text="Obtener Suite 03 Completa • 22€"
  guide_url="/es/posts/estimacion-pert-3-puntos/"
  guide_text="Explorar Pack PERT (6 €)"
  details_target="/es/recursos/#suite-03"
  details_text="Ver desglose en /recursos/ →"
  deliverables="10 Modelos Excel + Sheets | 10 Decks PPTX 16:9 | 5 Guías PDF"
>}}
Incluye **Matriz RACI FTE**, **AMFE / FMEA**, **PERT de 3 Puntos (6 € individual)**, **EVM Curva S** y **Stock de Seguridad & ROP**.
{{< /product-card >}}

* **¿Y cuando el cuello de botella viene de componentes obsoletos en tu cadena de suministro?** En un par de días (**miércoles 9 de diciembre**) estrenamos el kit comercial **Radar IEC 62402 de Obsolescencia & Last Time Buy (`pack-obs`)**, construido sobre nuestra aplicación en vivo que ya puedes probar gratis hoy mismo:

{{< app-ref slug="obs-management" >}}

---

### En Resumen: Tu Checklist para Mañana Lunes

1. Calcula el porcentaje de uso real ($\rho$) de tu persona o máquina más solicitada; si pasa del **`85 %`**, estás pagando un impuesto invisible de `5,7x` o más en tiempos de espera.
2. Mide tu **WIP ($L$)** actual frente a tu **velocidad de cierre semanal ($\lambda$)** con $W = L / \lambda$.
3. Protege un **`20 %` de margen** antes de aceptar la siguiente urgencia "que solo tarda un ratito".

¿En qué punto de la curva $\rho$ está operando hoy tu equipo cuello de botella?
