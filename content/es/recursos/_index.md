---
title: "Executive Decision Packs"
description: "Modelos cuantitativos en Excel, presentaciones PowerPoint 16:9 C-Level y guías metodológicas para defender decisiones estratégicas en comités de dirección."
draft: false
hidemeta: true
translationKey: resources
---

<div class="catalog-wrapper">

  <!-- Navegación superior -->
  <div class="catalog-nav">
    <a href="/es/" class="catalog-back">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
      Volver a Portada
    </a>
    <span style="font-size: 12px; color: var(--text-muted);" id="catalog-counter">Mostrando 15 Kits (14 Disponibles)</span>
  </div>

  <!-- HERO COMPACTO -->
  <div class="catalog-hero">
    <div class="catalog-hero-top">
      <div class="catalog-hero-text">
        <span class="hero-pill">⚡ Ecosistema de Decisión & Ingeniería de Software</span>
        <h1 class="hero-title">Kits de Decisión, Plantillas & Recursos Profesionales</h1>
        <p class="hero-desc">
          Modelos cuantitativos protegidos, presentaciones C-Level maquetadas y especificaciones formales listas para defender decisiones ante comités de dirección o acelerar tu desarrollo de software con IA.
        </p>
      </div>
    </div>
    <div class="hero-badges">
      <div class="hero-badge-item">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
        Descarga Inmediata (.ZIP)
      </div>
      <div class="hero-badge-item">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
        Factura B2B con IVA / VIES
      </div>
      <div class="hero-badge-item">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>
        Excel + Sheets + PPTX + Markdown
      </div>
    </div>
  </div>

  <!-- SHOWCASE SUPERIOR DE BUNDLES (Visible en la pestaña 'Todos') -->
  <div class="bundles-showcase" id="bundles-showcase">
    <!-- MEGA BUNDLE -->
    <div class="mega-banner" id="mega-bundle">
      <div class="mega-info">
        <div class="mega-icon">👑</div>
        <div class="mega-title-box">
          <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 4px;">
            <h3>MEGA BUNDLE: Colección Completa <span class="mega-tag">Ahorro >52%</span></h3>
            <span class="launch-badge">⚡ Precio de Lanzamiento • Sube a 59€ próximamente</span>
          </div>
          <p class="mega-desc">El arsenal completo con los 13 kits estratégicos y operativos para directores y consultores.</p>
        </div>
      </div>
      <div class="mega-action-box">
        <div class="mega-pricing">
          <div class="mega-price-now">39€</div>
          <div class="mega-price-old">82€ individual</div>
        </div>
        <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
          <button type="button" class="btn-kit-info" onclick="openModal('mega-bundle')">
            Detalles ℹ️
          </button>
          {{- if $megaBundlePost }}
          <a href="{{ $megaBundlePost.RelPermalink }}" class="btn-kit-info" title="Leer artículo técnico">
            Artículo técnico 📖
          </a>
          {{- else }}
          <span class="btn-kit-info btn-disabled" title="Artículo técnico próximamente">
            Artículo próximamente
          </span>
          {{- end }}
          <a href="https://datalaria.lemonsqueezy.com/checkout/buy/88a976a2-f0e5-4e8e-a954-516767c7fed5?embed=1" class="btn-mega-buy lemonsqueezy-button">
            Descargar Mega Bundle • 39€ →
          </a>
        </div>
      </div>
    </div>

    <!-- ACCESO RÁPIDO A SUITES INDIVIDUALES -->
    <div class="suites-quick-grid" id="suites-quick-grid">
      <!-- Suite 01 -->
      <div class="suite-mini-card" id="suite-01" onclick="setTopic('estrategia')">
        <div class="suite-mini-info">
          <div class="suite-mini-icon">🏛️</div>
          <div>
            <div class="suite-mini-title">Pack Suite 1: Estrategia MBA</div>
            <div class="suite-mini-desc">5 packs (DAFO, Porter, PESTEL, BCG, McKinsey)</div>
          </div>
        </div>
        <div class="suite-mini-action">
          <div class="kit-pricing-box">
            <span class="suite-mini-price">19€</span>
            <span class="kit-price-orig">28€</span>
          </div>
          <div class="kit-btns-group">
            <button type="button" class="btn-kit-info" onclick="event.stopPropagation(); openModal('suite-01')">
              Detalles ℹ️
            </button>
            <a href="/es/posts/estrategia-corporativa-mba-framework-cuantitativo/" class="btn-kit-info" onclick="event.stopPropagation()" title="Leer artículo técnico">
              Artículo técnico 📖
            </a>
            <a href="https://datalaria.lemonsqueezy.com/checkout/buy/6afa0df4-fec1-4227-a183-9e5bcc738bdd?embed=1" class="btn-suite-buy-mini lemonsqueezy-button" onclick="event.stopPropagation()">
              Comprar Suite →
            </a>
          </div>
        </div>
      </div>

      <!-- Suite 02 -->
      <div class="suite-mini-card" id="suite-02" onclick="setTopic('decisiones')">
        <div class="suite-mini-info">
          <div class="suite-mini-icon">⚖️</div>
          <div>
            <div class="suite-mini-title">Pack Suite 2: Decisiones</div>
            <div class="suite-mini-desc">3 packs (DAR Veto, RICE/ICE, Business Case)</div>
          </div>
        </div>
        <div class="suite-mini-action">
          <div class="kit-pricing-box">
            <span class="suite-mini-price">15€</span>
            <span class="kit-price-orig">20€</span>
          </div>
          <div class="kit-btns-group">
            <button type="button" class="btn-kit-info" onclick="event.stopPropagation(); openModal('suite-02')">
              Detalles ℹ️
            </button>
            <a href="/es/posts/toma-decisiones-priorizacion-framework-cuantitativo/" class="btn-kit-info" onclick="event.stopPropagation()" title="Leer artículo técnico">
              Artículo técnico 📖
            </a>
            <a href="https://datalaria.lemonsqueezy.com/checkout/buy/4e2ca8b1-a6f9-43b7-851a-72c44d9bc13d?embed=1" class="btn-suite-buy-mini lemonsqueezy-button" onclick="event.stopPropagation()">
              Comprar Suite →
            </a>
          </div>
        </div>
      </div>

      <!-- Suite 03 -->
      <div class="suite-mini-card" id="suite-03" onclick="setTopic('operaciones')">
        <div class="suite-mini-info">
          <div class="suite-mini-icon">⚙️</div>
          <div>
            <div class="suite-mini-title">Pack Suite 3: Control Operativo</div>
            <div class="suite-mini-desc">5 packs PMBOK (RACI, AMFE, PERT, EVM, Stock)</div>
          </div>
        </div>
        <div class="suite-mini-action">
          <div class="kit-pricing-box">
            <span class="suite-mini-price">22€</span>
            <span class="kit-price-orig">34€</span>
          </div>
          <div class="kit-btns-group">
            <button type="button" class="btn-kit-info" onclick="event.stopPropagation(); openModal('suite-03')">
              Detalles ℹ️
            </button>
            {{- if $suite3Post }}
            <a href="{{ $suite3Post.RelPermalink }}" class="btn-kit-info" onclick="event.stopPropagation()">
              Artículo técnico 📖
            </a>
            {{- else }}
            <span class="btn-kit-info btn-disabled" onclick="event.stopPropagation()" title="Artículo técnico próximamente">
              Artículo próximamente
            </span>
            {{- end }}
            <a href="https://datalaria.lemonsqueezy.com/checkout/buy/ee578b8e-29d6-4361-ba19-4b0b5abfd89a?embed=1" class="btn-suite-buy-mini lemonsqueezy-button" onclick="event.stopPropagation()">
              Comprar Suite →
            </a>
          </div>
        </div>
      </div>
    </div>

    <!-- BANNER CONTEXTUAL DE SUITE DEDICADA -->
    <div class="suite-contextual-banner" id="suite-contextual-banner">
      <div class="suite-context-flex">
        <div class="suite-context-info">
          <div class="suite-context-icon" id="suite-ctx-icon">🏛️</div>
          <div>
            <div class="suite-context-title">
              <span id="suite-ctx-title">Pack Suite 1: Estrategia Corporativa & MBA</span>
              <span class="suite-context-tag" id="suite-ctx-tag">Ahorro 32%</span>
            </div>
            <div class="suite-context-desc" id="suite-ctx-desc">
              Descarga todos los packs de esta temática en un solo archivo con descuento de paquete.
            </div>
          </div>
        </div>
        <div class="suite-context-actions">
          <div class="suite-context-pricing">
            <div class="suite-context-curr" id="suite-ctx-price">19€</div>
            <div class="suite-context-orig" id="suite-ctx-orig">28€ por separado</div>
          </div>
          <div id="suite-ctx-btn-box">
            <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
              <button type="button" class="btn-kit-info" onclick="openModal('suite-01')">
                Detalles ℹ️
              </button>
              <a href="/es/posts/estrategia-corporativa-mba-framework-cuantitativo/" class="btn-kit-info" title="Leer artículo técnico">
                Artículo técnico 📖
              </a>
              <a href="https://datalaria.lemonsqueezy.com/checkout/buy/6afa0df4-fec1-4227-a183-9e5bcc738bdd?embed=1" class="btn-kit-buy lemonsqueezy-button" title="Descargar Suite Completa (.ZIP)">
                Descargar →
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- BARRA DE FILTROS & CONTROL COMPACTA -->
  <div class="filter-section">
    <!-- Pestañas temáticas -->
    <div class="tabs-header">
      <div class="topic-pills" id="topic-pills-container">
        <button class="topic-pill active" data-topic="all" onclick="setTopic('all')">
          ✨ Todos los Kits <span class="pill-count">15</span>
        </button>
        <button class="topic-pill" data-topic="estrategia" onclick="setTopic('estrategia')">
          🏛️ Estrategia MBA <span class="pill-count">5</span>
        </button>
        <button class="topic-pill" data-topic="decisiones" onclick="setTopic('decisiones')">
          ⚖️ Decisiones <span class="pill-count">3</span>
        </button>
        <button class="topic-pill" data-topic="operaciones" onclick="setTopic('operaciones')">
          ⚙️ Control Operativo <span class="pill-count">5</span>
        </button>
        <button class="topic-pill" data-topic="software" onclick="setTopic('software')">
          💻 Software, IA & SDD <span class="pill-count">2</span>
        </button>
      </div>
    </div>

    <!-- Barra secundaria: Búsqueda, Filtro Estado y Switch de Vista -->
    <div class="filter-controls-row">
      <div class="search-box">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>
        <input type="text" class="search-input" id="search-input" placeholder="Buscar kit (ej. DAFO, Porter, RACI, VAN)..." oninput="handleSearch()">
      </div>

      <div class="filter-right-tools">
        <div class="status-segment">
          <button class="btn-segment active" data-status="all" onclick="setStatus('all')">Todos (15)</button>
          <button class="btn-segment" data-status="available" onclick="setStatus('available')">🟢 Disponibles (14)</button>
          <button class="btn-segment" data-status="coming" onclick="setStatus('coming')">🔒 Próximamente (1)</button>
        </div>

        <div class="view-switcher">
          <button class="btn-view active" id="btn-view-grid" onclick="setView('grid')" title="Vista Tarjetas Compactas">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>
            <span>Tarjetas</span>
          </button>
          <button class="btn-view" id="btn-view-table" onclick="setView('table')" title="Vista Directorio / Tabla Resumen">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>
            <span>Tabla</span>
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- VISTA 1: GRID DE TARJETAS COMPACTAS -->
  <div class="kits-grid" id="kits-grid">
<div class="kit-card" id="pack-dafo">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">🎯</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Estrategia MBA</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">DAFO Cuantitativo & Matriz CAME</h3>
</div>
</div>
<p class="kit-card-desc">Ponderación numérica de Fortalezas y Debilidades, formulación automática de acciones CAME y slide ejecutiva para Comité de Dirección.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-dafo')">
Detalles ℹ️
</button>
<a href="/es/posts/dafo-cuantitativo-matriz-came/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/b7f8cf34-a569-426d-b41c-5fde52640e61?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-porter">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">🛡️</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Estrategia MBA</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">5 Fuerzas de Porter Ponderadas</h3>
</div>
</div>
<p class="kit-card-desc">Scoring cuantitativo por fuerza competitiva, gráfico Radar dinámico auto-generado y diagnóstico de foso defensivo (Moat).</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-porter')">
Detalles ℹ️
</button>
<a href="/es/posts/5-fuerzas-porter-cuantitativas/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/90206641-21f3-4e06-9163-9bb90b16cbc9?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-pestel">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">🌐</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Estrategia MBA</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Matriz PESTEL con Severidad & Volatilidad</h3>
</div>
</div>
<p class="kit-card-desc">Evaluación de 6 factores macro con índice de impacto compuesto y mapa térmico de riesgos regulatorios y macroeconómicos.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-pestel')">
Detalles ℹ️
</button>
<a href="/es/posts/matriz-pestel-cuantitativa/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/17a0781c-8001-47df-9cdd-25923041e1de?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-bcg">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⭐</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Estrategia MBA</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Matriz BCG Dinámica de Cartera</h3>
</div>
</div>
<p class="kit-card-desc">Cálculo automático de Cuota de Mercado Relativa, tasa de crecimiento y gráfico dinámico de burbujas según facturación.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-bcg')">
Detalles ℹ️
</button>
<a href="/es/posts/matriz-bcg-dinamica/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/52cf8aa6-a595-49fe-b470-421140317013?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-mckinsey">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">💎</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Estrategia MBA</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Matriz McKinsey / GE (3x3 Multicriterio)</h3>
</div>
</div>
<p class="kit-card-desc">Ponderación multicriterio de Atractivo de Mercado y Posición Competitiva con matriz 3x3 y prescripción estratégica.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-mckinsey')">
Detalles ℹ️
</button>
<a href="/es/posts/matriz-mckinsey-ge/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/ae0c6cd8-bb86-4a56-ad87-9625301afda9?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-dar">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⚖️</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Decisiones</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Matriz de Decisión DAR con Criterios Veto</h3>
</div>
</div>
<p class="kit-card-desc">Decide, Act, Review con cláusulas de veto inmediato (Knockout Criteria) y ponderación de alternativas técnicas y de negocio.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-dar')">
Detalles ℹ️
</button>
<a href="/es/posts/matriz-dar-cuantitativa/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/17db9367-dd18-4bb6-8f47-722d738c43c3?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-rice">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⚡</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Decisiones</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Priorización RICE & ICE Ágil</h3>
</div>
</div>
<p class="kit-card-desc">Reach, Impact, Confidence y Effort normalizados para priorizar backlogs de ingeniería y hojas de ruta de producto.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-rice')">
Detalles ℹ️
</button>
<a href="/es/posts/matriz-rice-ice-priorizacion/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/4d360fcd-60d5-402a-9e58-3833e467fd3a?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-business-case">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">💰</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Decisiones</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Business Case Financiero (VAN, TIR & Payback)</h3>
</div>
</div>
<p class="kit-card-desc">Modelo de flujos de caja descontados (DCF), cálculo de VAN/NPV, TIR/IRR, Payback dinámico y análisis de sensibilidad Tornado.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">9€</span>
<span class="kit-price-orig">29€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-business-case')">
Detalles ℹ️
</button>
<a href="/es/posts/business-case-financiero-van-tir/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/c2ff153f-2f95-4671-ab14-1b8e02301079?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-raci">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">👥</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Control Operativo</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Matriz RACI con Balance de Carga</h3>
</div>
</div>
<p class="kit-card-desc">Gobernanza operativa, validación de Accountable único por entregable y balance de carga por rol para evitar cuellos de botella.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-raci')">
Detalles ℹ️
</button>
<a href="/es/posts/matriz-raci-balance-carga/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/97eec34f-011e-410c-a623-714218871b1a?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-amfe">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⚠️</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Control Operativo</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Matriz de Riesgos & AMFE / FMEA (NPR)</h3>
</div>
</div>
<p class="kit-card-desc">Análisis Modal de Fallos y Efectos con Número de Prioridad de Riesgo (NPR = Severidad x Ocurrencia x Detección) y plan de contingencia.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">7€</span>
<span class="kit-price-orig">22€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-amfe')">
Detalles ℹ️
</button>
<a href="/es/posts/matriz-riesgos-amfe-fmea/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/6eea6aa0-fe9f-440b-8bb9-6f29b303e57a?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-pert">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📅</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Control Operativo</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Estimación PERT Estocástica (3 Puntos)</h3>
</div>
</div>
<p class="kit-card-desc">Distribución Beta y Normal para calcular duración esperada, desviación estándar y probabilidad de cumplimiento de hitos críticos.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-pert')">
Detalles ℹ️
</button>
<a href="/es/posts/estimacion-pert-3-puntos/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/47843201-4db9-4d80-bb88-e59364fb6117?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-evm">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📈</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Control Operativo</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Cuadro de Mando EVM (Valor Ganado)</h3>
</div>
</div>
<p class="kit-card-desc">Curva S, variaciones CPI y SPI, previsión a la conclusión (EAC/ETC) y diagnóstico predictivo de sobrecostes y retrasos.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">7€</span>
<span class="kit-price-orig">24€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-evm')">
Detalles ℹ️
</button>
<a href="/es/posts/cuadro-mando-evm-valor-ganado/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/188950c2-0fd9-4331-919f-237880e2c78b?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-stock">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📦</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Control Operativo</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Calculadora de Stock de Seguridad & ROP</h3>
</div>
</div>
<p class="kit-card-desc">Modelado estocástico de demanda y lead time de proveedores con nivel de servicio (Ciclo de Servicio Z) y Punto de Pedido óptimo.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">Guía PDF</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-stock')">
Detalles ℹ️
</button>
<a href="/es/posts/calculadora-stock-seguridad-rop/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/513e5cad-9f9f-4b53-a435-b511a846d79e?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-pulse">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📊</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Software, IA & SDD</span>
<span class="kit-status-badge avail">🟢 Disponible</span>
</div>
<h3 class="kit-card-title">Datalaria Pulse: Content Ops & Notion Migration Kit</h3>
</div>
</div>
<p class="kit-card-desc">Toolkit comercial Dual (ES/EN) para equipos editoriales: Plantillas maestras Excel automatizadas con 6 hojas, tablas nativas y filtros, conectores Power Query M duales (Notion CSV & Git public.json), script CLI de migración y Guía ejecutiva PDF de 5 páginas.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel Dual ES/EN</span>
<span class="deliv-chip">Power Query M</span>
<span class="deliv-chip">Guía PDF 5p + CLI</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">19€</span>
<span class="kit-price-orig">39€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-pulse')">
Detalles ℹ️
</button>
<a href="/es/posts/pulse-parte1-adios-notion-content-ops/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/3aac3253-2081-44b5-af4d-c0ecfc257be0?embed=1" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>
</div>
</div>
</div>

<div class="kit-card is-locked" id="pack-sdd">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">🧬</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Software, IA & SDD</span>
<span class="kit-status-badge soon">🔒 Enero 2027</span>
</div>
<h3 class="kit-card-title">Datalaria Helix: Kit SDD & Escuadrón 12 Agentes</h3>
</div>
</div>
<p class="kit-card-desc">Sistema operativo Spec-Driven Development con 12 agentes especializados, triaje determinista XS–XL, contrato UX/UI y CLI de verificación con rollback.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">12 AI Agents Squad</span>
<span class="deliv-chip">CLI Verify & Rollback</span>
<span class="deliv-chip">Spec & UX Blueprints</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">19€</span>
<span class="kit-price-orig">39€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-sdd')">
Detalles ℹ️
</button>
<a href="/es/posts/sdd_vs_vibe_coding/" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>
<button type="button" class="btn-kit-waitlist" onclick="openWaitlistModal('pack-sdd')" title="Unirme a la lista prioritaria Early-Bird">Avisarme 🧬</button>
</div>
</div>
</div>
  </div>

  <!-- VISTA 2: TABLA / DIRECTORIO EJECUTIVO -->
  <div class="kits-table-wrap" id="kits-table-wrap">
    <table class="kits-table">
      <thead>
        <tr>
          <th>Herramienta / Kit</th>
          <th>Temática</th>
          <th>Entregables</th>
          <th>Precio</th>
          <th>Estado</th>
          <th style="text-align: right;">Acciones</th>
        </tr>
      </thead>
      <tbody id="kits-table-body"></tbody>
    </table>
  </div>

  <!-- Estado vacío -->
  <div class="kits-empty" id="kits-empty">
    <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>
    <h3>No se encontraron kits coincidentes</h3>
    <p style="font-size: 13px; margin-top: 4px;">Prueba a cambiar el filtro o la palabra clave de búsqueda.</p>
  </div>

  <!-- BLOQUE COMPARATIVO DE AHORRO REAL (M02 CRO · Hito 9.3) -->
  <section class="savings-compare-section" id="pricing-comparison" aria-labelledby="pricing-compare-heading">
    <div class="savings-compare-head">
      <span class="savings-kicker">💎 Comparativa de Ahorro Real</span>
      <h2 id="pricing-compare-heading" class="savings-title">Elige el nivel adecuado: Kit individual, Suite, Mega Bundle o Licencia Equipo</h2>
      <p class="savings-subtitle">Todos los packs son pago único con descarga inmediata (.ZIP), factura B2B IVA/VIES y cero macros VBA.</p>
    </div>
    <div class="savings-compare-grid">
      <article class="savings-tier-card">
        <div class="savings-tier-badge">Entrada rápida</div>
        <h3 class="savings-tier-name">Kit Individual</h3>
        <div class="savings-tier-price">5€ – 9€ <span>/ pago único</span></div>
        <ul class="savings-tier-list">
          <li>1 modelo cuantitativo (.xlsx + Sheets)</li>
          <li>Slide PowerPoint 16:9 + Guía PDF</li>
          <li>Ideal para una decisión puntual</li>
        </ul>
        <a href="#kits-grid" class="btn-kit-info savings-tier-btn">Explorar 14 kits →</a>
      </article>

      <article class="savings-tier-card">
        <div class="savings-tier-badge savings-badge-accent">Ahorro 25% – 35%</div>
        <h3 class="savings-tier-name">Suite Temática</h3>
        <div class="savings-tier-price">15€ – 22€ <span>vs. 20€–34€</span></div>
        <ul class="savings-tier-list">
          <li>3 a 5 modelos de una misma disciplina</li>
          <li>Estrategia MBA, Decisiones u Operaciones</li>
          <li>Ahorro inmediato de hasta 12€ por suite</li>
        </ul>
        <a href="#suites-quick-grid" class="btn-kit-info savings-tier-btn">Ver las 3 Suites →</a>
      </article>

      <article class="savings-tier-card is-featured">
        <div class="savings-tier-badge savings-badge-gold">Mejor Valor · Ahorro &gt;52%</div>
        <h3 class="savings-tier-name">Mega Bundle Total</h3>
        <div class="savings-tier-price">39€ <span>vs. 82€ por separado</span></div>
        <ul class="savings-tier-list">
          <li>Los 13 kits estratégicos y operativos</li>
          <li>Ahorro directo de 43€ (precio lanzamiento)</li>
          <li>Uso individual profesional ilimitado</li>
        </ul>
        <a href="https://datalaria.lemonsqueezy.com/checkout/buy/88a976a2-f0e5-4e8e-a954-516767c7fed5?embed=1" class="btn-mega-buy lemonsqueezy-button savings-tier-btn">Descargar Mega Bundle • 39€ →</a>
      </article>

      <article class="savings-tier-card">
        <div class="savings-tier-badge savings-badge-b2b">Equipos &amp; PMOs</div>
        <h3 class="savings-tier-name">Licencia Equipo · Mega Bundle</h3>
        <div class="savings-tier-price">99€ – 149€ <span>/ 5 a 20 usuarios</span></div>
        <ul class="savings-tier-list">
          <li>Mega Bundle completo (13 kits) en 1 solo .ZIP</li>
          <li>Certificado PDF de licencia + factura VIES/PO</li>
          <li>Sin instalación ni macros · 12 meses de updates</li>
        </ul>
        <a href="#b2b-team-license" class="btn-kit-info savings-tier-btn">Ver Licencias Equipo ↓</a>
      </article>
    </div>
  </section>

  <!-- TIER LICENCIA EQUIPO / CORPORATIVA B2B (99€ - 149€ · Formulario directo) -->
  <section class="b2b-license-banner" id="b2b-team-license" aria-labelledby="b2b-license-heading">
    <div class="b2b-license-content">
      <span class="b2b-license-pill">🏢 Licencias Multi-Usuario B2B · Pago Único · Sin Instalación</span>
      <h2 id="b2b-license-heading">¿Vas a usar los kits con tu equipo, PMO o consultora?</h2>
      <p>
        Comparte el <strong>Mega Bundle completo (13 kits)</strong> o nuestros Kits Software/IA en el SharePoint, Teams o Drive de tu empresa sin bloqueos IT (0 macros VBA). Entregamos <strong>1 único archivo .ZIP</strong> acompañado de <strong>Certificado PDF de Licencia B2B</strong>, factura con IVA/VIES u orden de compra (PO) y 12 meses de actualizaciones: <strong>Licencia Equipo (hasta 5 usuarios · 99 €)</strong> o <strong>Licencia Corporativa (hasta 20 usuarios · 149 €)</strong> en pago único (sin suscripciones ni despliegue en servidores). ¿Ya compraste un kit individual? Tu correo post-compra incluye un <strong>20% de crédito cross-sell</strong>.
      </p>
      <div class="b2b-license-tiers-inline">
        <div class="b2b-tier-chip"><strong>Equipo · Mega Bundle (5 usuarios):</strong> 99 € pago único</div>
        <div class="b2b-tier-chip"><strong>Corporativa / PMO (20 usuarios):</strong> 149 € pago único</div>
        <div class="b2b-tier-chip"><strong>Entrega digital:</strong> 1 .ZIP + Certificado PDF + Factura VIES/PO</div>
      </div>
    </div>
    <div class="b2b-license-actions">
      <a href="/es/contact/?topic=b2b-license" class="btn-mega-buy b2b-license-cta" data-tier="b2b-team-99-149">
        Solicitar Licencia Equipo (99€–149€) →
      </a>
      <span class="b2b-license-note">Respuesta en &lt;24h laborables · Formulario directo B2B</span>
    </div>
  </section>

  <!-- FAQ COMPACTA NATIVA (<details> · Modern Web Guidance accordion) -->
  <section class="catalog-faq" id="catalog-faq" aria-labelledby="catalog-faq-heading">
    <div class="catalog-faq-head">
      <h2 id="catalog-faq-heading">Preguntas Frecuentes sobre Licencias, Formatos y Garantía</h2>
      <p>Respuestas directas para compras individuales, departamentos de compras y auditorías IT.</p>
    </div>
    <div class="catalog-faq-list">
      <details class="catalog-faq-item">
        <summary>¿Qué licencia incluye cada compra individual y cómo funciona la Licencia Equipo (99 €–149 €)?</summary>
        <div class="catalog-faq-body">
          <p>Cada compra individual (Kit, Suite o Mega Bundle 39 €) otorga licencia perpetua para <strong>1 profesional</strong> (puedes presentar los resultados ante clientes o comités directivos). Si quieres compartir los archivos editables del <strong>Mega Bundle completo</strong> internamente con 2–5 compañeros en vuestro SharePoint/Drive, elige la <strong>Licencia Equipo (99 €)</strong>; para PMOs, áreas completas o consultoras de hasta 20 personas, la <strong>Licencia Corporativa (149 €)</strong>. Recibirás <strong>1 único paquete .ZIP</strong>, un <strong>Certificado PDF de licencia comercial</strong> a nombre de tu empresa y factura deducible IVA/VIES (sin instalación técnica ni soporte 1-a-1).</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>¿Los archivos Excel llevan macros VBA o son bloqueados por seguridad corporativa IT?</summary>
        <div class="catalog-faq-body">
          <p><strong>Cero macros VBA.</strong> Todos los modelos están construidos con fórmulas nativas auditables en formato estándar <code>.xlsx</code> compatibles con Microsoft 365, Excel 2016+ y Google Sheets, junto a presentaciones PowerPoint 16:9 y guías PDF vectoriales. Pasan sin fricción los filtros de seguridad IT corporativos.</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>¿Cómo recibo la descarga y la factura deducible con IVA / VIES?</summary>
        <div class="catalog-faq-body">
          <p>El checkout está gestionado por <strong>Lemon Squeezy</strong> (Merchant of Record). Al completar el pago obtienes descarga inmediata del archivo <code>.ZIP</code> y enlace automático a tu factura oficial B2B donde puedes introducir razón social y NIF/CIF o VAT intracomunitario (VIES).</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>¿Incluyen actualizaciones y puedo escalar de un Kit individual a una Suite o Mega Bundle?</summary>
        <div class="catalog-faq-body">
          <p>Sí. Las mejoras menores y correcciones del kit adquirido se entregan sin coste desde tu enlace de Lemon Squeezy. Además, tras comprar cualquier kit individual recibirás un crédito exclusivo del <strong>20%</strong> para dar el salto a una Suite o al Mega Bundle completo.</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>¿Cuándo estarán disponibles los kits en lanzamiento programado (pack-obs y Datalaria Helix)?</summary>
        <div class="catalog-faq-body">
          <p>Respetamos fechas de lanzamiento cerradas con auditoría QA completa: <strong>IEC 62402 Obsolescencia &amp; LTB Kit (pack-obs)</strong> se estrena el <strong>9 de diciembre de 2026</strong> (puedes probar gratis el Sandbox de Agentic Radar v2.0 hoy) y <strong>Datalaria Helix (12 Agentes SDD)</strong> el <strong>19 de enero de 2027</strong> con lista prioritaria Early-Bird a 19 € (PVP 39 €).</p>
        </div>
      </details>
    </div>
  </section>

  <!-- PIE DE GARANTÍA Y CONFIANZA B2B COMPACTO -->
  <div class="b2b-trust-row">
    <div class="trust-col">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
      <div>
        <strong>Factura Oficial B2B con IVA</strong>
        <p>Generación automática de factura deducible con NIF/CIF o VAT intracomunitario (VIES) para empresas y autónomos.</p>
      </div>
    </div>
    <div class="trust-col">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
      <div>
        <strong>Descarga Inmediata y Segura</strong>
        <p>Acceso instantáneo al archivo .ZIP tras completar el pago cifrado mediante Lemon Squeezy (Merchant of Record).</p>
      </div>
    </div>
    <div class="trust-col">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
      <div>
        <strong>Compatibilidad Garantizada</strong>
        <p>Modelos validados en Microsoft 365, Excel 2016+, Google Sheets, PowerPoint 16:9 y sin macros VBA vulnerables.</p>
      </div>
    </div>
  </div>

</div>

<!-- MODAL DE DETALLE 'QUÉ INCLUYE EL KIT' -->
<div class="modal-backdrop" id="modal-backdrop" onclick="closeModalOnBackdrop(event)">
  <div class="modal-box" id="modal-box">
    <div class="modal-head">
      <div class="modal-head-title-wrap">
        <span class="modal-head-icon" id="modal-icon">🎯</span>
        <div>
          <div class="modal-title" id="modal-title">DAFO Cuantitativo &amp; Matriz CAME</div>
          <div class="modal-cat" id="modal-cat">Estrategia MBA</div>
        </div>
      </div>
      <button class="btn-modal-close" onclick="closeModal()" title="Cerrar modal">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
    </div>

    <div class="modal-body">
      <p id="modal-desc" style="color: var(--text-muted); line-height: 1.5; margin-bottom: 14px;">
        Descripción detallada del kit.
      </p>

      <div class="modal-preview-box" id="modal-preview"></div>

      <div class="modal-section-title">Entregables incluidos en la descarga:</div>
      <div class="modal-deliv-tags" id="modal-delivs"></div>

      <div class="modal-section-title">Características técnicas & ejecutivas:</div>
      <ul class="modal-features-list" id="modal-features"></ul>
    </div>

    <div class="modal-foot">
      <div>
        <span style="font-size: 12px; color: var(--text-muted);">Precio:</span>
        <span id="modal-price" style="font-size: 18px; font-weight: 700; color: var(--text-main); font-family: var(--font-mono); margin-left: 4px;">5€</span>
      </div>
      <div style="display: flex; gap: 8px;">
        <a href="#" id="modal-guide-link" class="btn-kit-info" style="text-decoration: none;">Leer guía gratuita →</a>
        <a href="#" id="modal-buy-link" class="btn-kit-buy lemonsqueezy-button">Descargar Kit →</a>
      </div>
    </div>
  </div>
</div>

<!-- MODAL DE LISTA DE ESPERA BREVO (HELIX WAITLIST) -->
<div class="modal-backdrop" id="waitlist-modal-backdrop" onclick="closeWaitlistModalOnBackdrop(event)" style="display: none; z-index: 10000;">
  <div class="modal-box" id="waitlist-modal-box" style="max-width: 500px; padding: 24px; border-radius: 16px; background: #0f172a; border: 1px solid rgba(56, 189, 248, 0.35); box-shadow: 0 20px 45px -10px rgba(0, 0, 0, 0.8); color: #f8fafc;">
    <div class="modal-head" style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 16px;">
      <div style="display: flex; gap: 12px; align-items: center;">
        <span style="font-size: 28px;">🧬</span>
        <div>
          <div style="font-size: 18px; font-weight: 700; color: #f8fafc;">Lista Prioritaria Datalaria Helix</div>
          <div style="font-size: 12px; color: #38bdf8; font-weight: 600;">Lanzamiento Enero 2027 · Precio Early-Bird 19€ (PVP 39€)</div>
        </div>
      </div>
      <button class="btn-modal-close" onclick="closeWaitlistModal()" title="Cerrar" style="background: none; border: none; color: #94a3b8; cursor: pointer; padding: 4px;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
    </div>
    <div style="margin-bottom: 16px; font-size: 13px; line-height: 1.5; color: #cbd5e1;">
      Apúntate para recibir el Starter Kit gratuito en el lanzamiento y asegurar tu plaza con el <strong>descuento Early-Bird de 19€</strong> para el escuadrón completo de 12 agentes SDD.
    </div>
    <form id="waitlist-form-catalog" onsubmit="submitCatalogWaitlist(event)" style="display: flex; flex-direction: column; gap: 12px;">
      <input type="text" id="wl-name" name="name" autocomplete="name" required placeholder="Tu nombre" style="padding: 10px 14px; border-radius: 8px; border: 1px solid #334155; background: #020617; color: #f8fafc; font-size: 14px;" />
      <input type="email" id="wl-email" name="email" autocomplete="email" required placeholder="Tu correo profesional" style="padding: 10px 14px; border-radius: 8px; border: 1px solid #334155; background: #020617; color: #f8fafc; font-size: 14px;" />
      <button type="submit" id="wl-submit-btn" style="padding: 12px; border-radius: 8px; border: none; background: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%); color: #ffffff; font-weight: 700; font-size: 14px; cursor: pointer; margin-top: 4px;">
        Reservar Plaza Early-Bird (19€) →
      </button>
    </form>
    <div id="wl-feedback" style="display: none; margin-top: 12px; font-size: 13px; font-weight: 600; text-align: center;"></div>
    <div style="margin-top: 14px; font-size: 11px; color: #94a3b8; text-align: center;">
      🔒 Cero spam. Solo te escribiremos para darte acceso prioritario al Kit.
    </div>
  </div>
</div>


<script src="https://assets.lemonsqueezy.com/lemon.js" defer></script>

<script>

  // Telemetría Transaccional GA4 B2B (transporte beacon no bloqueante)
  function trackKitEvent(eventName, eventParams) {
    try {
      const payload = Object.assign({ transport_type: 'beacon' }, eventParams || {});
      if (typeof window.gtag === 'function') {
        window.gtag('event', eventName, payload);
      } else if (Array.isArray(window.dataLayer)) {
        window.dataLayer.push(Object.assign({ event: eventName }, payload));
      }
      if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
        console.log('[GA4 Telemetry]', eventName, payload);
      }
    } catch (e) {}
  }

  // Telemetría GA4 para CTA Licencia B2B y FAQ nativa <details>
  document.addEventListener('click', function(e) {
    const b2bBtn = e.target.closest('.b2b-license-cta');
    if (b2bBtn) {
      trackKitEvent('b2b_license_inquiry', {
        tier: b2bBtn.dataset.tier || 'b2b-team',
        language: 'es',
        source: 'recursos_catalog'
      });
    }
  });
  document.addEventListener('toggle', function(e) {
    if (e.target && e.target.matches('.catalog-faq-item') && e.target.open) {
      const q = e.target.querySelector('summary')?.textContent.trim().slice(0, 80) || 'faq';
      trackKitEvent('faq_expand', { question: q, language: 'es' });
    }
  }, true);

  // Delegación de clic en enlaces Lemon Squeezy
  document.addEventListener('click', function(e) {
    const btn = e.target.closest('.lemonsqueezy-button');
    if (!btn) return;
    let itemId = 'unknown';
    let itemName = btn.textContent.trim();
    const card = btn.closest('.kit-card');
    const mini = btn.closest('.suite-mini-card');
    const mega = btn.closest('.mega-banner');
    const modal = btn.closest('#modal-box');
    const ctx = btn.closest('#suite-contextual-banner');

    if (card && card.id) {
      itemId = card.id;
      itemName = card.querySelector('.kit-card-title')?.textContent.trim() || itemName;
    } else if (mini && mini.id) {
      itemId = mini.id;
      itemName = mini.querySelector('.suite-mini-title')?.textContent.trim() || itemName;
    } else if (mega) {
      itemId = 'mega-bundle';
      itemName = 'MEGA BUNDLE';
    } else if (ctx) {
      itemId = 'suite-bundle';
      itemName = document.getElementById('suite-ctx-title')?.textContent.trim() || itemName;
    } else if (modal) {
      itemId = document.getElementById('modal-title')?.dataset.kitId || 'modal-kit';
      itemName = document.getElementById('modal-title')?.textContent.trim() || itemName;
    }

    trackKitEvent('begin_checkout_kit', {
      item_id: itemId,
      item_name: itemName,
      language: 'es'
    });
  });

  // Renderizado de Vista Previa Visual (WebP o Mock SVG/CSS)
  function renderModalPreview(kit, isES) {
    const previewEl = document.getElementById('modal-preview');
    if (!previewEl) return;

    previewEl.style.display = 'block';
    if (kit.previewImg && kit.previewImg.trim() !== '') {
      previewEl.innerHTML = `
        <div class="modal-preview-wrapper">
          <img src="${kit.previewImg}" alt="${kit.title}" class="modal-preview-img" loading="lazy" decoding="async" onerror="this.parentElement.innerHTML = getModalMockSvg('${kit.id}', '${kit.icon}', '${kit.title.replace(/'/g, "\\'")}', ${isES});">
        </div>
      `;
      return;
    }
    previewEl.innerHTML = getModalMockSvg(kit.id, kit.icon, kit.title, isES);
  }

  function getModalMockSvg(kitId, icon, title, isES) {
    if (kitId === 'pack-sdd' || kitId === 'suite-sdd') {
      return `
        <div class="modal-mock-canvas">
          <div class="modal-mock-chrome">
            <div class="modal-mock-dots">
              <span class="modal-mock-dot dot-red"></span>
              <span class="modal-mock-dot dot-yellow"></span>
              <span class="modal-mock-dot dot-green"></span>
            </div>
            <div class="modal-mock-title">
              <span>${icon}</span>
              <span>${title}</span>
            </div>
            <div class="modal-mock-badges">
              <span class="modal-mock-badge badge-xlsx">12 AGENTS</span>
              <span class="modal-mock-badge badge-pptx">SPEC + UX</span>
              <span class="modal-mock-badge badge-pdf">CLI VERIFY</span>
            </div>
          </div>
          <div class="modal-mock-split">
            <div class="modal-mock-panel-excel">
              <div class="mock-excel-formula">$ helix triage --spec specs/app/spec.md</div>
              <table class="mock-excel-table">
                <thead>
                  <tr>
                    <th>${isES ? 'Célula / Agente' : 'Cell / Agent'}</th>
                    <th>${isES ? 'Talla' : 'Size'}</th>
                    <th>${isES ? 'Estado Gate' : 'Gate Status'}</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td>00 Orchestrator + Analyst</td>
                    <td>M</td>
                    <td><strong style="color: #38bdf8;">SPEC READY</strong></td>
                  </tr>
                  <tr>
                    <td>03 UX/UI + 04 Frontend</td>
                    <td>M</td>
                    <td><strong style="color: #a855f7;">design.md OK</strong></td>
                  </tr>
                  <tr>
                    <td>10 QA Verifier (Veto)</td>
                    <td>M</td>
                    <td><strong style="color: #34d399;">18/18 PASS</strong></td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="modal-mock-panel-pptx">
              <div>
                <div class="mock-pptx-header">${isES ? 'ESCUADRÓN SDD' : 'SDD SQUAD'}</div>
                <div style="font-size: 11px; font-weight: 700; color: #f8fafc; margin-bottom: 4px;">${isES ? '0 Vibe Debt · Rollback Atómico' : '0 Vibe Debt · Atomic Rollback'}</div>
                <div class="mock-pptx-kpi-row">
                  <div class="mock-pptx-kpi">
                    <div class="mock-pptx-kpi-val">12</div>
                    <div class="mock-pptx-kpi-lbl">${isES ? 'Agentes IA' : 'AI Agents'}</div>
                  </div>
                </div>
              </div>
              <div class="mock-pptx-footer">
                <span>${isES ? '🟢 Verificado' : '🟢 Verified'}</span>
                <span>Datalaria Helix</span>
              </div>
            </div>
          </div>
        </div>
      `;
    }
    const formulaText = isES ? 'fx =SUMAPRODUCTO(Ponderación; Puntuaciones)' : 'fx =SUMPRODUCT(Weights, Scores)';
    const colHeader = isES ? 'Factor Estratégico' : 'Strategic Factor';
    const weightHeader = isES ? 'Peso' : 'Weight';
    const scoreHeader = isES ? 'Score' : 'Score';
    const deckHeader = isES ? 'SLIDE EJECUTIVA 16:9' : '16:9 EXECUTIVE SLIDE';
    const committeeLabel = isES ? 'Comité de Dirección / Board' : 'Executive Board Review';
    const decisionLabel = isES ? 'Veredicto Cuantitativo' : 'Quantitative Verdict';
    const moatStatus = isES ? '🟢 Decisión Aprobada' : '🟢 Approved Decision';

    return `
      <div class="modal-mock-canvas">
        <div class="modal-mock-chrome">
          <div class="modal-mock-dots">
            <span class="modal-mock-dot dot-red"></span>
            <span class="modal-mock-dot dot-yellow"></span>
            <span class="modal-mock-dot dot-green"></span>
          </div>
          <div class="modal-mock-title">
            <span>${icon}</span>
            <span>${title}</span>
          </div>
          <div class="modal-mock-badges">
            <span class="modal-mock-badge badge-xlsx">.XLSX</span>
            <span class="modal-mock-badge badge-pptx">.PPTX 16:9</span>
            <span class="modal-mock-badge badge-pdf">.PDF</span>
          </div>
        </div>
        <div class="modal-mock-split">
          <div class="modal-mock-panel-excel">
            <div class="mock-excel-formula">${formulaText}</div>
            <table class="mock-excel-table">
              <thead>
                <tr>
                  <th>${colHeader}</th>
                  <th>${weightHeader}</th>
                  <th>${scoreHeader}</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>Criterio Estratégico A</td>
                  <td>35%</td>
                  <td><strong style="color: #34d399;">8.8 / 10</strong></td>
                </tr>
                <tr>
                  <td>Barrera Competitiva B</td>
                  <td>40%</td>
                  <td><strong style="color: #38bdf8;">9.2 / 10</strong></td>
                </tr>
                <tr>
                  <td>Factibilidad Operativa C</td>
                  <td>25%</td>
                  <td><strong style="color: #fbbf24;">7.5 / 10</strong></td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="modal-mock-panel-pptx">
            <div>
              <div class="mock-pptx-header">${deckHeader}</div>
              <div style="font-size: 11px; font-weight: 700; color: #f8fafc; margin-bottom: 4px;">${committeeLabel}</div>
              <div class="mock-pptx-kpi-row">
                <div class="mock-pptx-kpi">
                  <div class="mock-pptx-kpi-val">8.64</div>
                  <div class="mock-pptx-kpi-lbl">${decisionLabel}</div>
                </div>
              </div>
            </div>
            <div class="mock-pptx-footer">
              <span>${moatStatus}</span>
              <span>Datalaria Engine</span>
            </div>
          </div>
        </div>
      </div>
    `;
  }

  const SUITES_CONFIG = {
  "mega-bundle": {
    "id": "mega-bundle",
    "title": "MEGA BUNDLE: Executive PM & Strategy Suite (3 Suites · 13 Packs)",
    "topic": "all",
    "topicLabel": "Colección Completa C-Level",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • 13 Packs (ES + EN)",
    "price": "39€",
    "origPrice": "82€",
    "icon": "👑",
    "tag": "👑 Ahorro >52% • 78 Archivos Ejecutivos",
    "delivs": [
      "26 Modelos Excel + Sheets (ES+EN)",
      "26 Decks PowerPoint 16:9",
      "26 Guías Metodológicas PDF"
    ],
    "desc": "El arsenal completo con las 3 Suites (13 herramientas cuantitativas) en edición dual español e inglés: Suite 01 Estrategia MBA, Suite 02 Toma de Decisiones y Suite 03 Control Operativo PMBOK.",
    "features": [
      "Suite 01 Estrategia MBA (5 packs): PESTEL, 5 Fuerzas de Porter, DAFO-CAME, Matriz BCG Dinámica y McKinsey/GE 3×3",
      "Suite 02 Toma de Decisiones (3 packs): Matriz DAR CMMI con Criterios Veto, RICE/ICE Ágil y Business Case DCF (VAN/TIR/Tornado)",
      "Suite 03 Control Operativo PMBOK (5 packs): Matriz RACI con carga FTE, AMFE/FMEA, PERT 3 Puntos, EVM Curva S y Stock Seguridad ROP",
      "Cero macros VBA bloqueadas: fórmulas matriciales protegidas en Excel/Sheets, decks Pirámide de Minto 16:9 y guías PDF"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/88a976a2-f0e5-4e8e-a954-516767c7fed5?embed=1",
    "guideUrl": "",
    "previewImg": "/images/recursos/mega-bundle-preview-es.png"
  },
  "estrategia": {
    "id": "suite-01",
    "title": "Pack Suite 1: Estrategia Corporativa & MBA",
    "topic": "estrategia",
    "topicLabel": "Estrategia MBA",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Suite Completa (5 Packs)",
    "price": "19€",
    "origPrice": "28€",
    "icon": "🏛️",
    "tag": "👑 Suite 01 Completa • Ahorro 32%",
    "delivs": [
      "10 Modelos Excel + Sheets",
      "10 Decks PowerPoint 16:9",
      "5 Guías Metodológicas PDF"
    ],
    "desc": "Incluye los 5 Executive Decision Packs: DAFO CAME, Porter, PESTEL, BCG y McKinsey con todos sus modelos matriciales, presentaciones ejecutivas y guías metodológicas.",
    "features": [
      "Colección completa de 5 marcos analíticos: PESTEL, Porter, DAFO-CAME, BCG y McKinsey/GE",
      "10 plantillas automatizadas en Excel y Google Sheets con validaciones y gráficos dinámicos",
      "10 presentaciones ejecutivas en PowerPoint 16:9 con Action Titles listos para Consejo",
      "Guías metodológicas PDF completas con formulación matemática y casos empresariales integrados"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/6afa0df4-fec1-4227-a183-9e5bcc738bdd?embed=1",
    "guideUrl": "/es/posts/estrategia-corporativa-mba-framework-cuantitativo/",
    "previewImg": "/images/recursos/suite-01-preview-es.png"
  },
  "decisiones": {
    "id": "suite-02",
    "title": "Pack Suite 2: Toma de Decisiones & Priorización",
    "topic": "decisiones",
    "topicLabel": "Toma de Decisiones",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Suite Completa (3 Packs)",
    "price": "15€",
    "origPrice": "20€",
    "icon": "⚖️",
    "tag": "👑 Suite 02 Completa • Ahorro 25%",
    "delivs": [
      "6 Modelos Excel + Sheets",
      "6 Decks PowerPoint 16:9",
      "3 Guías Metodológicas PDF"
    ],
    "desc": "Las 3 herramientas indispensables para comités de inversión y PMs: Matriz DAR Criterios Veto, RICE & ICE Ágil y Business Case Financiero VAN/TIR.",
    "features": [
      "Matriz DAR con Criterios Veto para blindar decisiones críticas de comité",
      "Framework de priorización RICE & ICE con scoring normalizado y roadmap",
      "Business Case Financiero completo con proyección a 5 años, VAN, TIR y Payback",
      "Decks ejecutivos PowerPoint 16:9 y guías paso a paso"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/4e2ca8b1-a6f9-43b7-851a-72c44d9bc13d?embed=1",
    "guideUrl": "/es/posts/toma-decisiones-priorizacion-framework-cuantitativo/",
    "previewImg": "/images/recursos/suite-02-preview-es.png"
  },
  "operaciones": {
    "id": "suite-03",
    "title": "Pack Suite 3: Control Operativo & PMBOK",
    "topic": "operaciones",
    "topicLabel": "Control Operativo",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Suite Completa (5 Packs)",
    "price": "22€",
    "origPrice": "34€",
    "icon": "⚙️",
    "tag": "👑 Suite 03 Completa • Ahorro 35%",
    "delivs": [
      "10 Modelos Excel + Sheets",
      "10 Decks PowerPoint 16:9",
      "5 Guías Metodológicas PDF"
    ],
    "desc": "Los 5 Executive Packs para directores de operaciones y project managers: RACI, AMFE, PERT, EVM Curva S y Stock de Seguridad.",
    "features": [
      "Matriz RACI con validación de singularidad (1 Accountable estricto por tarea)",
      "Análisis AMFE / FMEA con cálculo automático del Número de Prioridad de Riesgo (NPR)",
      "Estimación probabilística PERT con cálculo de ruta crítica y varianza",
      "EVM (Valor Ganado) con Curva S, CPI, SPI y previsión EAC / ETC",
      "Modelo de Stock de Seguridad con nivel de servicio, demanda estocástica y punto de pedido"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/ee578b8e-29d6-4361-ba19-4b0b5abfd89a?embed=1",
    "guideUrl": "/es/posts/control-operativo-pmbok-framework-cuantitativo/",
    "previewImg": "/images/recursos/suite-03-preview-es.png"
  },
  "software": {
    "id": "suite-sdd",
    "title": "Datalaria Helix: Suite SDD & Escuadrón de 12 Agentes IA",
    "topic": "software",
    "topicLabel": "Ingeniería de Software & IA",
    "status": "coming",
    "statusLabel": "🔒 LANZAMIENTO ENERO 2027 • Early-Bird",
    "price": "19€",
    "origPrice": "39€",
    "icon": "🧬",
    "tag": "🧬 Lanzamiento Enero 2027 • Early-Bird 19€",
    "delivs": [
      "12 AI Agents Squad",
      "CLI Verify & Rollback",
      "Spec & UX Blueprints"
    ],
    "desc": "Sistema operativo SDD con escuadrón coordinado de 12 agentes especializados, triaje determinista XS–XL, contratos de diseño UX/UI y CLI de verificación con rollback.",
    "features": [
      "Escuadrón coordinado de 12 Agentes IA con Orquestador (triaje XS–XL), Diseñador UX/UI y QA Verifier con derecho a veto",
      "Adaptadores nativos para Google Antigravity, Claude Code, Cursor y Codex con memoria persistente",
      "Plantillas ejecutables SPEC.md, AGENT_SPEC.md y contrato visual design.md",
      "CLI determinista en Python (init, triage, checkpoint, verify, rollback) y Guía Ejecutiva PDF"
    ],
    "checkoutUrl": "#",
    "guideUrl": "/es/posts/sdd_vs_vibe_coding/",
    "previewImg": "/images/recursos/helix-preview-es.png"
  }
};
  const KITS_DATA = [
  {
    "id": "pack-dafo",
    "title": "DAFO Cuantitativo & Matriz CAME",
    "topic": "estrategia",
    "topicLabel": "Estrategia MBA",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Bestseller C-Level",
    "price": "5€",
    "origPrice": "19€",
    "icon": "🎯",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Ponderación numérica de Fortalezas y Debilidades, formulación automática de acciones CAME y slide ejecutiva para Comité de Dirección.",
    "features": [
      "Ponderación normalizada de factores con evidencia objetiva auditable",
      "Matriz CAME automatizada (Corregir, Afrontar, Mantener, Explotar)",
      "Slide PowerPoint 16:9 con Action Titles y caja de decisión requerida",
      "Guía metodológica PDF con fórmulas y caso práctico real"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/b7f8cf34-a569-426d-b41c-5fde52640e61?embed=1",
    "guideUrl": "/es/posts/dafo-cuantitativo-matriz-came/",
    "previewImg": "/images/recursos/dafo-preview-es.png"
  },
  {
    "id": "pack-porter",
    "title": "5 Fuerzas de Porter Ponderadas",
    "topic": "estrategia",
    "topicLabel": "Estrategia MBA",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Análisis Industrial",
    "price": "6€",
    "origPrice": "19€",
    "icon": "🛡️",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Scoring cuantitativo por fuerza competitiva, gráfico Radar dinámico auto-generado y diagnóstico de foso defensivo (Moat).",
    "features": [
      "Scoring numérico de 0 a 10 por dimensión de poder de mercado",
      "Gráfico Radar dinámico exportable directamente a presentación",
      "Slide PPTX con contenedor ajustado para exportación con un clic",
      "Guía metodológica sobre barreras de entrada y rentabilidad del sector"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/90206641-21f3-4e06-9163-9bb90b16cbc9?embed=1",
    "guideUrl": "/es/posts/5-fuerzas-porter-cuantitativas/",
    "previewImg": "/images/recursos/porter-preview-es.png"
  },
  {
    "id": "pack-pestel",
    "title": "Matriz PESTEL con Severidad & Volatilidad",
    "topic": "estrategia",
    "topicLabel": "Estrategia MBA",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Riesgo Macro",
    "price": "5€",
    "origPrice": "19€",
    "icon": "🌐",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Evaluación de 6 factores macro con índice de impacto compuesto y mapa térmico de riesgos regulatorios y macroeconómicos.",
    "features": [
      "Evaluación ponderada de factores Políticos, Económicos, Sociales, Tecnológicos, Ecológicos y Legales",
      "Mapa de calor automático con semáforo de alerta temprana",
      "Slide PPTX con matriz de incertidumbre para comités directivos",
      "Guía PDF de anticipación estratégica y escenarios"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/17a0781c-8001-47df-9cdd-25923041e1de?embed=1",
    "guideUrl": "/es/posts/matriz-pestel-cuantitativa/",
    "previewImg": "/images/recursos/pestel-preview-es.png"
  },
  {
    "id": "pack-bcg",
    "title": "Matriz BCG Dinámica de Cartera",
    "topic": "estrategia",
    "topicLabel": "Estrategia MBA",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Gestión de Cartera",
    "price": "6€",
    "origPrice": "19€",
    "icon": "⭐",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Cálculo automático de Cuota de Mercado Relativa, tasa de crecimiento y gráfico dinámico de burbujas según facturación.",
    "features": [
      "Clasificación cuantitativa en Estrellas, Vacas, Interrogantes y Perros",
      "Gráfico de burbujas con escala automática según volumen de ventas",
      "Slide PPTX con directrices de asignación y desinversión de capital",
      "Guía PDF de gestión de ciclo de vida de producto y flujo de caja"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/52cf8aa6-a595-49fe-b470-421140317013?embed=1",
    "guideUrl": "/es/posts/matriz-bcg-dinamica/",
    "previewImg": "/images/recursos/bcg-preview-es.png"
  },
  {
    "id": "pack-mckinsey",
    "title": "Matriz McKinsey / GE (3x3 Multicriterio)",
    "topic": "estrategia",
    "topicLabel": "Estrategia MBA",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Asignación de Capital",
    "price": "6€",
    "origPrice": "19€",
    "icon": "💎",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Ponderación multicriterio de Atractivo de Mercado y Posición Competitiva con matriz 3x3 y prescripción estratégica.",
    "features": [
      "Scoring multicriterio con normalización matemática rigurosa",
      "Mapeo automático en 9 celdas estratégicas (Invertir, Proteger, Cosechar)",
      "Slide PPTX ejecutiva para comités de asignación de capital",
      "Guía PDF sobre priorización de Unidades Estratégicas de Negocio (UEN)"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/ae0c6cd8-bb86-4a56-ad87-9625301afda9?embed=1",
    "guideUrl": "/es/posts/matriz-mckinsey-ge/",
    "previewImg": "/images/recursos/mckinsey-ge-preview-es.png"
  },
  {
    "id": "pack-dar",
    "title": "Matriz de Decisión DAR con Criterios Veto",
    "topic": "decisiones",
    "topicLabel": "Decisiones",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Gobernanza C-Level",
    "price": "6€",
    "origPrice": "19€",
    "icon": "⚖️",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Decide, Act, Review con cláusulas de veto inmediato (Knockout Criteria) y ponderación de alternativas técnicas y de negocio.",
    "features": [
      "Reglas lógicas de Veto automático (descarte instantáneo de opciones inviables)",
      "Matriz de scoring ponderado para alternativas finalistas",
      "Slide PPTX con formato Board Resolution y firmas de aprobación",
      "Guía PDF sobre reducción del sesgo cognitivo en decisiones críticas"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/17db9367-dd18-4bb6-8f47-722d738c43c3?embed=1",
    "guideUrl": "/es/posts/matriz-dar-cuantitativa/",
    "previewImg": "/images/recursos/dar-preview-es.png"
  },
  {
    "id": "pack-rice",
    "title": "Priorización RICE & ICE Ágil",
    "topic": "decisiones",
    "topicLabel": "Decisiones",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Product & Engineering",
    "price": "5€",
    "origPrice": "19€",
    "icon": "⚡",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Reach, Impact, Confidence y Effort normalizados para priorizar backlogs de ingeniería y hojas de ruta de producto.",
    "features": [
      "Cálculo simultáneo de Score RICE e índice de agilidad ICE",
      "Escala de confianza basada en evidencia para eliminar opiniones subjetivas",
      "Slide PPTX de Roadmap de Releases ordenado por ROI técnico",
      "Guía PDF sobre priorización de deuda técnica vs nuevas features"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/4d360fcd-60d5-402a-9e58-3833e467fd3a?embed=1",
    "guideUrl": "/es/posts/matriz-rice-ice-priorizacion/",
    "previewImg": "/images/recursos/rice-ice-preview-es.png"
  },
  {
    "id": "pack-business-case",
    "title": "Business Case Financiero (VAN, TIR & Payback)",
    "topic": "decisiones",
    "topicLabel": "Decisiones",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Comité de Inversión",
    "price": "9€",
    "origPrice": "29€",
    "icon": "💰",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Modelo de flujos de caja descontados (DCF), cálculo de VAN/NPV, TIR/IRR, Payback dinámico y análisis de sensibilidad Tornado.",
    "features": [
      "Modelo DCF completo a 5 años con tasa WACC configurable",
      "Sensibilidad bidimensional y gráfico Tornado automatizado",
      "Slide PPTX ejecutiva de Solicitud de Capex para aprobación de CFO",
      "Guía PDF de finanzas corporativas aplicadas a proyectos de tecnología"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/c2ff153f-2f95-4671-ab14-1b8e02301079?embed=1",
    "guideUrl": "/es/posts/business-case-financiero-van-tir/",
    "previewImg": "/images/recursos/business-case-preview-es.png"
  },
  {
    "id": "pack-raci",
    "title": "Matriz RACI con Balance de Carga",
    "topic": "operaciones",
    "topicLabel": "Control Operativo",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • PMBOK & Operaciones",
    "price": "5€",
    "origPrice": "19€",
    "icon": "👥",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Gobernanza operativa, validación de Accountable único por entregable y balance de carga por rol para evitar cuellos de botella.",
    "features": [
      "Auditoría automática de Accountable Único (alerta de cero o múltiples A)",
      "Histograma de carga por rol para evitar sobrecarga operativa",
      "Slide PPTX de Carta de Gobernanza y Responsabilidades del Proyecto",
      "Guía PDF de gestión de stakeholders y clarificación de roles"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/97eec34f-011e-410c-a623-714218871b1a?embed=1",
    "guideUrl": "/es/posts/matriz-raci-balance-carga/",
    "previewImg": "/images/recursos/raci-preview-es.png"
  },
  {
    "id": "pack-amfe",
    "title": "Matriz de Riesgos & AMFE / FMEA (NPR)",
    "topic": "operaciones",
    "topicLabel": "Control Operativo",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Calidad & Riesgos",
    "price": "7€",
    "origPrice": "22€",
    "icon": "⚠️",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Análisis Modal de Fallos y Efectos con Número de Prioridad de Riesgo (NPR = Severidad x Ocurrencia x Detección) y plan de contingencia.",
    "features": [
      "Cálculo estandarizado de NPR/RPN conforme a directrices ISO/PMBOK",
      "Semáforo dinámico de mitigación y seguimiento de NPR residual",
      "Slide PPTX con Mapa de Riesgos Críticos para comités de crisis",
      "Guía PDF metodológica de fiabilidad y mitigación de defectos"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/6eea6aa0-fe9f-440b-8bb9-6f29b303e57a?embed=1",
    "guideUrl": "/es/posts/matriz-riesgos-amfe-fmea/",
    "previewImg": "/images/recursos/amfe-preview-es.png"
  },
  {
    "id": "pack-pert",
    "title": "Estimación PERT Estocástica (3 Puntos)",
    "topic": "operaciones",
    "topicLabel": "Control Operativo",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Planificación",
    "price": "5€",
    "origPrice": "19€",
    "icon": "📅",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Distribución Beta y Normal para calcular duración esperada, desviación estándar y probabilidad de cumplimiento de hitos críticos.",
    "features": [
      "Cálculo de tiempo esperado Te = (O + 4M + P) / 6 y varianza sigma",
      "Calculadora de probabilidad z-score de entrega antes de fecha límite",
      "Slide PPTX de Cronograma con Intervalo de Confianza (95%)",
      "Guía PDF sobre gestión de plazos y contingencia de cronograma"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/47843201-4db9-4d80-bb88-e59364fb6117?embed=1",
    "guideUrl": "/es/posts/estimacion-pert-3-puntos/",
    "previewImg": "/images/recursos/pert-preview-es.png"
  },
  {
    "id": "pack-evm",
    "title": "Cuadro de Mando EVM (Valor Ganado)",
    "topic": "operaciones",
    "topicLabel": "Control Operativo",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Control de Costes",
    "price": "7€",
    "origPrice": "24€",
    "icon": "📈",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Curva S, variaciones CPI y SPI, previsión a la conclusión (EAC/ETC) y diagnóstico predictivo de sobrecostes y retrasos.",
    "features": [
      "Monitorización de PV, EV y AC con cálculo automático de CV y SV",
      "Índices de eficiencia CPI y SPI con Curva S acumulada interactiva",
      "Slide PPTX ejecutiva con semáforo de salud presupuestaria mensual",
      "Guía PDF sobre estándar EVM del Project Management Institute (PMI)"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/188950c2-0fd9-4331-919f-237880e2c78b?embed=1",
    "guideUrl": "/es/posts/cuadro-mando-evm-valor-ganado/",
    "previewImg": "/images/recursos/evm-preview-es.png"
  },
  {
    "id": "pack-stock",
    "title": "Calculadora de Stock de Seguridad & ROP",
    "topic": "operaciones",
    "topicLabel": "Control Operativo",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Supply Chain",
    "price": "6€",
    "origPrice": "19€",
    "icon": "📦",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "Guía PDF"
    ],
    "desc": "Modelado estocástico de demanda y lead time de proveedores con nivel de servicio (Ciclo de Servicio Z) y Punto de Pedido óptimo.",
    "features": [
      "Modelos combinados de variabilidad de demanda y variabilidad de plazo",
      "Gráfico dinámico de evolución de inventario con stock de seguridad",
      "Slide PPTX de Política de Inventarios para Comité de Supply Chain",
      "Guía PDF sobre optimización de capital circulante y prevención de roturas"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/513e5cad-9f9f-4b53-a435-b511a846d79e?embed=1",
    "guideUrl": "/es/posts/calculadora-stock-seguridad-rop/",
    "previewImg": "/images/recursos/stock-preview-es.png"
  },
    {
    "id": "pack-pulse",
    "title": "Datalaria Pulse: Content Ops & Notion Migration Kit",
    "topic": "software",
    "topicLabel": "Software, IA & SDD",
    "status": "available",
    "statusLabel": "🟢 DISPONIBLE • Content Ops",
    "price": "19€",
    "origPrice": "39€",
    "icon": "📊",
    "delivs": [
      "Plantilla Excel Dual Automatizada (ES & EN)",
      "Doble Conector Power Query M (Notion & Git)",
      "Migrador CLI + Guías Ejecutivas PDF (5 págs)"
    ],
    "desc": "Toolkit comercial Dual (ES/EN) para equipos editoriales: Plantillas maestras Excel automatizadas con 6 hojas, tablas nativas y filtros, conectores Power Query M duales (Notion CSV & Git public.json), script CLI de migración y Guía ejecutiva PDF de 5 páginas.",
    "features": [
      "Edición Dual completa (ES/EN) con estructura independiente en carpetas ES/ y EN/ para descarga y uso inmediato",
      "Plantillas Maestras Excel (.xlsx) con 6 hojas automatizadas, tablas nativas con filtros por columna, paneles congelados, Kanban dinámico y Dashboard ejecutivo sin macros VBA",
      "Doble conector Power Query M bilingüe: sincronización en 1 clic desde Notion CSV y desde public.json de repositorios Git",
      "Script de migración determinista en Python (migrate_notion.py) con soporte multi-idioma (--lang es/en), exportación directa a .xlsx, .yaml o .json y dataset de prueba",
      "Escáner universal de repositorios (pulse_repo_scanner.py) con cero dependencias externas para auditorías editoriales y CI/CD",
      "Guía ejecutiva maquetada en PDF de 5 páginas A4 y especificaciones técnicas de campos canónicos (ESPECIFICACION_CAMPOS_ES.md y FIELD_SPECIFICATION_EN.md)"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/3aac3253-2081-44b5-af4d-c0ecfc257be0?embed=1",
    "guideUrl": "/es/posts/pulse-parte1-adios-notion-content-ops/",
    "previewImg": "/images/recursos/pulse-preview-es.png"
  },
{
    "id": "pack-sdd",
    "title": "Datalaria Helix: Kit SDD & Escuadrón 12 Agentes",
    "topic": "software",
    "topicLabel": "Software, IA & SDD",
    "status": "coming",
    "statusLabel": "🔒 LANZAMIENTO ENERO 2027 • Early-Bird",
    "price": "19€",
    "origPrice": "39€",
    "icon": "🧬",
    "delivs": [
      "12 AI Agents Squad",
      "CLI Verify & Rollback",
      "Spec & UX Blueprints"
    ],
    "desc": "Sistema operativo Spec-Driven Development con 12 agentes especializados, triaje determinista XS–XL, contrato UX/UI y CLI de verificación con rollback.",
    "features": [
      "Escuadrón coordinado de 12 Agentes IA (Orquestador XS–XL, Product Analyst, Arquitecto, UX/UI, Frontend, Backend, APIs/MCP, Media/i18n, Monetización, Seguridad, QA con veto y Release)",
      "Adaptadores listos para Google Antigravity, Claude Code, Cursor y Codex con memoria persistente (ROADMAP.md y DECISIONS.md)",
      "Plantillas ejecutables SPEC.md, AGENT_SPEC.md y contrato visual design.md anti-plantilla genérica",
      "CLI determinista en Python (init, triage, new-spec, checkpoint, verify, rollback) y Guía Ejecutiva PDF"
    ],
    "checkoutUrl": "#",
    "guideUrl": "/es/posts/sdd_vs_vibe_coding/",
    "previewImg": "/images/recursos/helix-preview-es.png"
  }
];


  let currentTopic = 'all';
  let currentStatus = 'all';
  let searchQuery = '';
  let currentView = 'grid';

  function setTopic(topic) {
    currentTopic = topic;
    trackKitEvent('filter_catalog', { category: topic, type: 'topic', language: 'es' });
    document.querySelectorAll('.topic-pill').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.topic === topic);
    });

    const banner = document.getElementById('suite-contextual-banner');
    const showcase = document.getElementById('bundles-showcase');
    const megaBanner = document.getElementById('mega-bundle');
    const quickGrid = document.getElementById('suites-quick-grid');

    if (topic === 'all') {
      if (showcase) showcase.style.display = 'flex';
      if (megaBanner) megaBanner.style.display = 'flex';
      if (quickGrid) quickGrid.style.display = 'grid';
      if (banner) banner.style.display = 'none';
    } else {
      // Ocultar la cuadrícula de las 3 suites en vistas filtradas
      if (quickGrid) quickGrid.style.display = 'none';

      // Mostrar el Mega Bundle en todas las Suites excepto en SDD (software)
      if (megaBanner) {
        megaBanner.style.display = (topic === 'software') ? 'none' : 'flex';
      }

      const suite = SUITES_CONFIG[topic];
      if (suite && banner) {
        document.getElementById('suite-ctx-icon').textContent = suite.icon;
        document.getElementById('suite-ctx-title').textContent = suite.title;
        document.getElementById('suite-ctx-tag').textContent = suite.tag;
        document.getElementById('suite-ctx-desc').textContent = suite.desc;
        document.getElementById('suite-ctx-price').textContent = suite.price;
        document.getElementById('suite-ctx-orig').textContent = suite.origPrice ? suite.origPrice + ' por separado' : '';

        const btnBox = document.getElementById('suite-ctx-btn-box');
        const isAvailable = (suite.status === 'available' || suite.available === true);
        if (isAvailable) {
          btnBox.innerHTML = `
            <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
              <button type="button" class="btn-kit-info" onclick="openModal('${suite.id}')">
                Detalles ℹ️
              </button>
              ${suite.guideUrl 
                ? `<a href="${suite.guideUrl}" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>` 
                : `<span class="btn-kit-info btn-disabled" title="Artículo técnico próximamente">Artículo próximamente</span>`
              }
              <a href="${suite.checkoutUrl}" class="btn-kit-buy lemonsqueezy-button" title="Descargar Suite Completa (.ZIP)">Descargar →</a>
            </div>
          `;
        } else {
          btnBox.innerHTML = `
            <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
              <button type="button" class="btn-kit-info" onclick="openModal('${suite.id}')">Detalles ℹ️</button>
              ${suite.guideUrl ? `<a href="${suite.guideUrl}" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>` : ''}
              <button type="button" class="btn-kit-waitlist" onclick="openWaitlistModal('${suite.id}')">Avisarme 🧬</button>
            </div>
          `;
        }
        banner.style.display = 'block';
        if (window.createLemonSqueezy) window.createLemonSqueezy();
      } else if (banner) {
        banner.style.display = 'none';
      }

      if (showcase) {
        const hasVisibleChild = (topic !== 'software') || (suite && banner);
        showcase.style.display = hasVisibleChild ? 'flex' : 'none';
      }
    }
    render();
  }

  function setStatus(status) {
    currentStatus = status;
    document.querySelectorAll('.btn-segment').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.status === status);
    });
    render();
  }

  function setView(view) {
    currentView = view;
    document.getElementById('btn-view-grid').classList.toggle('active', view === 'grid');
    document.getElementById('btn-view-table').classList.toggle('active', view === 'table');
    render();
  }

  let searchTimer;
  function handleSearch() {
    searchQuery = document.getElementById('search-input').value.toLowerCase().trim();
    render();
    clearTimeout(searchTimer);
    if (searchQuery.length >= 2) {
      searchTimer = setTimeout(() => {
        trackKitEvent('filter_catalog', { category: searchQuery, type: 'search', language: 'es' });
      }, 500);
    }
  }

  function render() {
    const filtered = KITS_DATA.filter(kit => {
      const matchTopic = (currentTopic === 'all') || (kit.topic === currentTopic);
      const matchStatus = (currentStatus === 'all') || (kit.status === currentStatus);
      const matchSearch = !searchQuery ||
        kit.title.toLowerCase().includes(searchQuery) ||
        kit.desc.toLowerCase().includes(searchQuery) ||
        kit.topicLabel.toLowerCase().includes(searchQuery) ||
        kit.delivs.some(d => d.toLowerCase().includes(searchQuery));
      return matchTopic && matchStatus && matchSearch;
    });

    const gridEl = document.getElementById('kits-grid');
    const tableBodyEl = document.getElementById('kits-table-body');
    const emptyEl = document.getElementById('kits-empty');
    const counterEl = document.getElementById('catalog-counter');

    const availCount = filtered.filter(k => k.status === 'available').length;
    if (counterEl) {
      counterEl.textContent = `Mostrando ${filtered.length} Kits (${availCount} Disponibles)`;
    }

    if (filtered.length === 0) {
      gridEl.style.display = 'none';
      document.getElementById('kits-table-wrap').style.display = 'none';
      emptyEl.style.display = 'block';
      return;
    }

    emptyEl.style.display = 'none';

    if (currentView === 'grid') {
      gridEl.style.display = 'grid';
      document.getElementById('kits-table-wrap').style.display = 'none';

      gridEl.innerHTML = filtered.map(kit => `
        <div class="kit-card ${kit.status === 'coming' ? 'is-locked' : ''}" id="${kit.id}">
          <div>
            <div class="kit-card-head">
              <div class="kit-card-icon">${kit.icon}</div>
              <div class="kit-card-title-wrap">
                <div class="kit-card-meta">
                  <span class="kit-card-cat">${kit.topicLabel}</span>
                  <span class="kit-status-badge ${kit.status === 'available' ? 'avail' : 'soon'}">
                    ${kit.status === 'available' ? '🟢 Disponible' : '🔒 Próximamente'}
                  </span>
                </div>
                <h3 class="kit-card-title">${kit.title}</h3>
              </div>
            </div>

            <p class="kit-card-desc">${kit.desc}</p>

            <div class="kit-deliverables-row">
              ${kit.delivs.map(d => `<span class="deliv-chip">${d}</span>`).join('')}
            </div>
          </div>

          <div class="kit-card-foot">
            <div class="kit-pricing-box">
              <span class="kit-price-curr">${kit.price}</span>
              <span class="kit-price-orig">${kit.origPrice}</span>
            </div>
            <div class="kit-btns-group">
              <button type="button" class="btn-kit-info" onclick="openModal('${kit.id}')">
                Detalles ℹ️
              </button>
              ${kit.guideUrl 
                ? `<a href="${kit.guideUrl}" class="btn-kit-info" title="Leer artículo técnico">Artículo técnico 📖</a>` 
                : `<span class="btn-kit-info btn-disabled" title="Artículo técnico próximamente">Artículo próximamente</span>`
              }
              ${kit.status === 'available' 
                ? `<a href="${kit.checkoutUrl}" class="btn-kit-buy lemonsqueezy-button">Descargar →</a>`
                : `<button type="button" class="btn-kit-waitlist" onclick="openWaitlistModal('${kit.id}')" title="Avisarme del lanzamiento">Avisarme 🧬</button>`
              }
            </div>
          </div>
        </div>
      `).join('');

    } else {
      gridEl.style.display = 'none';
      document.getElementById('kits-table-wrap').style.display = 'block';

      tableBodyEl.innerHTML = filtered.map(kit => `
        <tr id="row-${kit.id}">
          <td>
            <div style="display: flex; align-items: center; gap: 10px; font-weight: 600;">
              <span style="font-size: 18px;">${kit.icon}</span>
              <div>
                <div>${kit.title}</div>
                <small style="color: var(--text-muted); font-size: 11px;">${kit.desc.substring(0, 65)}...</small>
              </div>
            </div>
          </td>
          <td>
            <span class="deliv-chip" style="font-family: inherit;">${kit.topicLabel}</span>
          </td>
          <td>
            <div style="display: flex; gap: 4px; flex-wrap: wrap;">
              ${kit.delivs.slice(0, 2).map(d => `<span class="deliv-chip">${d}</span>`).join('')}
              ${kit.delivs.length > 2 ? `<span class="deliv-chip">+${kit.delivs.length - 2}</span>` : ''}
            </div>
          </td>
          <td>
            <strong style="color: var(--text-main); font-family: var(--font-mono);">${kit.price}</strong>
            <small style="color: var(--text-muted); text-decoration: line-through; display: block; font-size: 10px;">${kit.origPrice}</small>
          </td>
          <td>
            <span class="kit-status-badge ${kit.status === 'available' ? 'avail' : 'soon'}">
              ${kit.status === 'available' ? '🟢 Disponible' : '🔒 Próximamente'}
            </span>
          </td>
          <td style="text-align: right;">
            <div style="display: inline-flex; gap: 6px; align-items: center;">
              <button type="button" class="btn-kit-info" onclick="openModal('${kit.id}')" style="padding: 4px 8px; font-size: 11px;">
                Info
              </button>
              ${kit.guideUrl
                ? `<a href="${kit.guideUrl}" class="btn-kit-info" style="padding: 4px 8px; font-size: 11px;" title="Leer artículo técnico">Artículo</a>`
                : `<span class="btn-kit-info btn-disabled" style="padding: 4px 8px; font-size: 11px;" title="Artículo técnico próximamente">Próximamente</span>`
              }
              ${kit.status === 'available'
                ? `<a href="${kit.checkoutUrl}" class="btn-kit-buy lemonsqueezy-button" style="padding: 4px 10px; font-size: 11px;">Comprar</a>`
                : `<button type="button" class="btn-kit-waitlist" onclick="openWaitlistModal('${kit.id}')" style="padding: 4px 8px; font-size: 11px; cursor: pointer;">Waitlist 🧬</button>`
              }
            </div>
          </td>
        </tr>
      `).join('');
    }
    if (window.createLemonSqueezy) window.createLemonSqueezy();
  }

  function openModal(kitId) {
    const kit = KITS_DATA.find(k => k.id === kitId) || Object.values(SUITES_CONFIG).find(s => s.id === kitId);
    if (!kit) return;

    document.getElementById('modal-icon').textContent = kit.icon;
    document.getElementById('modal-title').textContent = kit.title;
    document.getElementById('modal-title').dataset.kitId = kit.id;
    document.getElementById('modal-cat').textContent = kit.topicLabel;
    document.getElementById('modal-desc').textContent = kit.desc;
    document.getElementById('modal-price').textContent = kit.origPrice ? `${kit.price} (antes ${kit.origPrice})` : kit.price;

    renderModalPreview(kit, true);

    const delivsEl = document.getElementById('modal-delivs');
    delivsEl.innerHTML = kit.delivs.map(d => `<span class="deliv-chip" style="font-size: 12px; padding: 4px 8px;">${d}</span>`).join('');

    const featuresEl = document.getElementById('modal-features');
    featuresEl.innerHTML = kit.features.map(f => `
      <li>
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>
        <span>${f}</span>
      </li>
    `).join('');

    const buyBtn = document.getElementById('modal-buy-link');
    if (kit.status === 'available') {
      buyBtn.href = kit.checkoutUrl;
      buyBtn.className = 'btn-kit-buy lemonsqueezy-button';
      buyBtn.textContent = kit.id === 'mega-bundle' ? `Descargar Mega Bundle • ${kit.price}` : (kit.id.startsWith('suite') ? `Descargar Suite • ${kit.price}` : `Descargar Kit • ${kit.price}`);
      buyBtn.style.display = 'inline-flex';
      buyBtn.onclick = null;
    } else {
      buyBtn.href = '#';
      buyBtn.className = 'btn-kit-waitlist';
      buyBtn.textContent = 'Unirme a la Waitlist (19€ Early-Bird) 🧬';
      buyBtn.style.display = 'inline-flex';
      buyBtn.onclick = function(e) { e.preventDefault(); closeModal(); openWaitlistModal(kit.id); };
    }

    const guideBtn = document.getElementById('modal-guide-link');
    if (kit.guideUrl) {
      guideBtn.href = kit.guideUrl;
      guideBtn.innerHTML = 'Artículo técnico 📖';
      guideBtn.style.display = 'inline-flex';
      guideBtn.style.opacity = '1';
      guideBtn.style.cursor = 'pointer';
      guideBtn.style.borderStyle = 'solid';
      guideBtn.onclick = null;
    } else {
      guideBtn.href = '#';
      guideBtn.innerHTML = 'Artículo técnico próximamente';
      guideBtn.style.display = 'inline-flex';
      guideBtn.style.opacity = '0.65';
      guideBtn.style.cursor = 'not-allowed';
      guideBtn.style.borderStyle = 'dashed';
      guideBtn.onclick = (e) => e.preventDefault();
    }

    document.getElementById('modal-backdrop').style.display = 'flex';
    document.body.style.overflow = 'hidden';

    trackKitEvent('view_kit_details', {
      item_id: kitId,
      item_name: kit.title,
      language: 'es'
    });

    if (window.createLemonSqueezy) window.createLemonSqueezy();
  }

  function closeModal() {
    document.getElementById('modal-backdrop').style.display = 'none';
    document.body.style.overflow = 'auto';
  }

  function closeModalOnBackdrop(e) {
    if (e.target.id === 'modal-backdrop') closeModal();
  }

  function openWaitlistModal(kitId) {
    const isES = document.documentElement.lang !== 'en';
    const backdrop = document.getElementById('waitlist-modal-backdrop');
    if (!backdrop) return;
    const feedback = document.getElementById('wl-feedback');
    if (feedback) feedback.style.display = 'none';
    const form = document.getElementById('waitlist-form-catalog');
    if (form) form.reset();
    backdrop.dataset.kitId = kitId || 'pack-sdd';
    backdrop.style.display = 'flex';
    document.body.style.overflow = 'hidden';
  }

  function closeWaitlistModal() {
    const backdrop = document.getElementById('waitlist-modal-backdrop');
    if (backdrop) backdrop.style.display = 'none';
    document.body.style.overflow = 'auto';
  }

  function closeWaitlistModalOnBackdrop(e) {
    if (e.target.id === 'waitlist-modal-backdrop') closeWaitlistModal();
  }

  async function submitCatalogWaitlist(e) {
    e.preventDefault();
    const isES = document.documentElement.lang !== 'en';
    const lang = isES ? 'es' : 'en';
    const name = document.getElementById('wl-name').value.trim();
    const email = document.getElementById('wl-email').value.trim();
    const btn = document.getElementById('wl-submit-btn');
    const feedback = document.getElementById('wl-feedback');
    const origText = btn.textContent;
    const kitId = document.getElementById('waitlist-modal-backdrop')?.dataset.kitId || 'pack-sdd';
    const isLocalhost = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1';

    btn.disabled = true;
    btn.textContent = isES ? 'Registrando...' : 'Registering...';
    feedback.style.display = 'none';

    function handleSuccess(devMsg) {
      feedback.style.display = 'block';
      feedback.style.color = '#34d399';
      feedback.textContent = devMsg || (isES
        ? '✅ ¡Plaza reservada con éxito! Te avisaremos con acceso prioritario y precio Early-Bird de 19€.'
        : '✅ Spot reserved successfully! We will notify you with priority access and 19€ Early-Bird pricing.');
      document.getElementById('waitlist-form-catalog').reset();

      trackKitEvent('join_waitlist_helix', {
        item_id: kitId,
        item_name: 'Datalaria Helix',
        language: lang,
        source: 'catalog_modal'
      });

      setTimeout(() => {
        closeWaitlistModal();
      }, 2500);
    }

    try {
      const res = await fetch('/.netlify/functions/subscribe', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, email, language: lang, list: 'helix' })
      });

      if (isLocalhost && (!res.ok && res.status === 404)) {
        console.info('[Catalog Waitlist Dev] Registro simulado en localhost (Hugo Server):', {
          name, email, language: lang, list: 'helix', brevoListId: isES ? 5 : 6
        });
        handleSuccess(isES
          ? '✅ ¡Plaza reservada! [Modo Localhost: En producción Netlify registrará el contacto en Brevo (Lista #' + (isES ? '5' : '6') + ')].'
          : '✅ Spot reserved! [Localhost Mode: In Netlify production contact is registered in Brevo (List #' + (isES ? '5' : '6') + ')].');
        return;
      }

      if (!res.ok) throw new Error('HTTP ' + res.status);

      handleSuccess();
    } catch (err) {
      if (isLocalhost) {
        console.info('[Catalog Waitlist Dev] Fallback localhost activado:', err);
        handleSuccess(isES
          ? '✅ ¡Plaza reservada! [Modo Localhost: En producción Netlify registrará el contacto en Brevo (Lista #' + (isES ? '5' : '6') + ')].'
          : '✅ Spot reserved! [Localhost Mode: In Netlify production contact is registered in Brevo (List #' + (isES ? '5' : '6') + ')].');
      } else {
        feedback.style.display = 'block';
        feedback.style.color = '#f87171';
        feedback.textContent = isES
          ? '⚠️ Ocurrió un error al registrarte. Inténtalo de nuevo en unos segundos.'
          : '⚠️ An error occurred. Please try again in a few seconds.';
      }
    } finally {
      btn.disabled = false;
      btn.textContent = origText;
    }
  }


  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeModal();
      closeWaitlistModal();
    }
  });

  // Scroll suave automático y selección temática por ancla (#suite-01, #pack-dafo, etc.)
  if (window.location.hash) {
    const h = window.location.hash.toLowerCase();
    if (h === '#suite-01' || h === '#suite-1' || h === '#estrategia') setTopic('estrategia');
    else if (h === '#suite-02' || h === '#suite-2' || h === '#decisiones') setTopic('decisiones');
    else if (h === '#suite-03' || h === '#suite-3' || h === '#operaciones') setTopic('operaciones');
    else if (h === '#suite-sdd' || h === '#software') setTopic('software');

    setTimeout(() => {
      const target = document.querySelector(window.location.hash);
      if (target) {
        target.scrollIntoView({ behavior: 'smooth', block: 'center' });
        target.classList.add('highlight-pulse');
        setTimeout(() => target.classList.remove('highlight-pulse'), 2500);
      }
    }, 350);
  }
</script>
