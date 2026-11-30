---
title: "Executive Decision Packs"
description: "Quantitative Excel models, 16:9 C-Level PowerPoint presentations and methodological guides to defend strategic decisions in executive committees."
draft: false
hidemeta: true
translationKey: resources
---

<div class="catalog-wrapper">

  <!-- Navegación superior -->
  <div class="catalog-nav">
    <a href="/en/" class="catalog-back">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
      Back to Home
    </a>
    <span style="font-size: 12px; color: var(--text-muted);" id="catalog-counter">Showing 15 Kits (14 Available)</span>
  </div>

  <!-- HERO COMPACTO -->
  <div class="catalog-hero">
    <div class="catalog-hero-top">
      <div class="catalog-hero-text">
        <span class="hero-pill">⚡ Decision Ecosystem & Software Engineering</span>
        <h1 class="hero-title">Decision Kits, Templates & Professional Resources</h1>
        <p class="hero-desc">
          Protected quantitative models, C-Level slide decks and formal specifications ready to defend board decisions or accelerate AI-assisted software development.
        </p>
      </div>
    </div>
    <div class="hero-badges">
      <div class="hero-badge-item">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
        Instant Direct Download (.ZIP)
      </div>
      <div class="hero-badge-item">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
        B2B Invoice with VAT / VIES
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
            <h3>MEGA BUNDLE: Complete Collection <span class="mega-tag">>52% Off</span></h3>
            <span class="launch-badge">⚡ Launch Pricing • Increasing to €59 soon</span>
          </div>
          <p class="mega-desc">The complete arsenal of 13 strategic and operational decision packs for executives and consultants.</p>
        </div>
      </div>
      <div class="mega-action-box">
        <div class="mega-pricing">
          <div class="mega-price-now">39€</div>
          <div class="mega-price-old">82€ individual</div>
        </div>
        <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
          <button type="button" class="btn-kit-info" onclick="openModal('mega-bundle')">
            Details ℹ️
          </button>
          {{- if $megaBundlePost }}
          <a href="{{ $megaBundlePost.RelPermalink }}" class="btn-kit-info" title="Read technical article">
            Technical article 📖
          </a>
          {{- else }}
          <span class="btn-kit-info btn-disabled" title="Technical article coming soon">
            Article coming soon
          </span>
          {{- end }}
          <a href="https://datalaria.lemonsqueezy.com/checkout/buy/88a976a2-f0e5-4e8e-a954-516767c7fed5?embed=1" class="btn-mega-buy lemonsqueezy-button">
            Download Mega Bundle • 39€ →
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
            <div class="suite-mini-title">Suite 1: MBA Strategy Pack</div>
            <div class="suite-mini-desc">5 packs (SWOT, Porter, PESTEL, BCG, McKinsey)</div>
          </div>
        </div>
        <div class="suite-mini-action">
          <div class="kit-pricing-box">
            <span class="suite-mini-price">19€</span>
            <span class="kit-price-orig">28€</span>
          </div>
          <div class="kit-btns-group">
            <button type="button" class="btn-kit-info" onclick="event.stopPropagation(); openModal('suite-01')">
              Details ℹ️
            </button>
            <a href="/en/posts/corporate-strategy-mba-quantitative-framework/" class="btn-kit-info" onclick="event.stopPropagation()" title="Read technical article">
              Technical Article 📖
            </a>
            <a href="https://datalaria.lemonsqueezy.com/checkout/buy/6afa0df4-fec1-4227-a183-9e5bcc738bdd?embed=1" class="btn-suite-buy-mini lemonsqueezy-button" onclick="event.stopPropagation()">
              Buy Suite →
            </a>
          </div>
        </div>
      </div>

      <!-- Suite 02 -->
      <div class="suite-mini-card" id="suite-02" onclick="setTopic('decisiones')">
        <div class="suite-mini-info">
          <div class="suite-mini-icon">⚖️</div>
          <div>
            <div class="suite-mini-title">Suite 2: Decisions Pack</div>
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
              Details ℹ️
            </button>
            <a href="/en/posts/decision-making-prioritization-quantitative-framework/" class="btn-kit-info" onclick="event.stopPropagation()" title="Read technical article">
              Technical article 📖
            </a>
            <a href="https://datalaria.lemonsqueezy.com/checkout/buy/4e2ca8b1-a6f9-43b7-851a-72c44d9bc13d?embed=1" class="btn-suite-buy-mini lemonsqueezy-button" onclick="event.stopPropagation()">
              Buy Suite →
            </a>
          </div>
        </div>
      </div>

      <!-- Suite 03 -->
      <div class="suite-mini-card" id="suite-03" onclick="setTopic('operaciones')">
        <div class="suite-mini-info">
          <div class="suite-mini-icon">⚙️</div>
          <div>
            <div class="suite-mini-title">Suite 3: Operations Control</div>
            <div class="suite-mini-desc">5 packs PMBOK (RACI, FMEA, PERT, EVM, Safety Stock)</div>
          </div>
        </div>
        <div class="suite-mini-action">
          <div class="kit-pricing-box">
            <span class="suite-mini-price">22€</span>
            <span class="kit-price-orig">34€</span>
          </div>
          <div class="kit-btns-group">
            <button type="button" class="btn-kit-info" onclick="event.stopPropagation(); openModal('suite-03')">
              Details ℹ️
            </button>
            {{- if $suite3Post }}
            <a href="{{ $suite3Post.RelPermalink }}" class="btn-kit-info" onclick="event.stopPropagation()">
              Technical Article 📖
            </a>
            {{- else }}
            <span class="btn-kit-info btn-disabled" onclick="event.stopPropagation()" title="Technical article coming soon">
              Article coming soon
            </span>
            {{- end }}
            <a href="https://datalaria.lemonsqueezy.com/checkout/buy/ee578b8e-29d6-4361-ba19-4b0b5abfd89a?embed=1" class="btn-suite-buy-mini lemonsqueezy-button" onclick="event.stopPropagation()">
              Buy Suite →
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
              <span id="suite-ctx-title">Suite 1: MBA Corporate Strategy</span>
              <span class="suite-context-tag" id="suite-ctx-tag">32% Off</span>
            </div>
            <div class="suite-context-desc" id="suite-ctx-desc">
              Download all packs in this topic bundled together with bundle savings.
            </div>
          </div>
        </div>
        <div class="suite-context-actions">
          <div class="suite-context-pricing">
            <div class="suite-context-curr" id="suite-ctx-price">19€</div>
            <div class="suite-context-orig" id="suite-ctx-orig">28€ individually</div>
          </div>
          <div id="suite-ctx-btn-box">
            <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
              <button type="button" class="btn-kit-info" onclick="openModal('suite-01')">
                Details ℹ️
              </button>
              <a href="/en/posts/corporate-strategy-mba-quantitative-framework/" class="btn-kit-info" title="Read technical article">
                Technical article 📖
              </a>
              <a href="https://datalaria.lemonsqueezy.com/checkout/buy/6afa0df4-fec1-4227-a183-9e5bcc738bdd?embed=1" class="btn-kit-buy lemonsqueezy-button" title="Download Complete Suite (.ZIP)">
                Download →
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
          ✨ All Kits <span class="pill-count">15</span>
        </button>
        <button class="topic-pill" data-topic="estrategia" onclick="setTopic('estrategia')">
          🏛️ MBA Strategy <span class="pill-count">5</span>
        </button>
        <button class="topic-pill" data-topic="decisiones" onclick="setTopic('decisiones')">
          ⚖️ Decisions <span class="pill-count">3</span>
        </button>
        <button class="topic-pill" data-topic="operaciones" onclick="setTopic('operaciones')">
          ⚙️ Operations <span class="pill-count">5</span>
        </button>
        <button class="topic-pill" data-topic="software" onclick="setTopic('software')">
          💻 Software, AI & SDD <span class="pill-count">2</span>
        </button>
      </div>
    </div>

    <!-- Barra secundaria: Búsqueda, Filtro Estado y Switch de Vista -->
    <div class="filter-controls-row">
      <div class="search-box">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>
        <input type="text" class="search-input" id="search-input" placeholder="Search kit (e.g. SWOT, Porter, RACI, NPV)..." oninput="handleSearch()">
      </div>

      <div class="filter-right-tools">
        <div class="status-segment">
          <button class="btn-segment active" data-status="all" onclick="setStatus('all')">All (15)</button>
          <button class="btn-segment" data-status="available" onclick="setStatus('available')">🟢 Available (14)</button>
          <button class="btn-segment" data-status="coming" onclick="setStatus('coming')">🔒 Coming Soon (1)</button>
        </div>

        <div class="view-switcher">
          <button class="btn-view active" id="btn-view-grid" onclick="setView('grid')" title="Compact Cards View">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>
            <span>Cards</span>
          </button>
          <button class="btn-view" id="btn-view-table" onclick="setView('table')" title="Directory / Table View">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>
            <span>Table</span>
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
<span class="kit-card-cat">MBA Strategy</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Quantitative SWOT & TOWS Matrix</h3>
</div>
</div>
<p class="kit-card-desc">Numerical weighting of Strengths and Weaknesses, automatic TOWS action formulation and executive board slide.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-dafo')">
Details ℹ️
</button>
<a href="/en/posts/quantitative-swot-tows-matrix/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/b7f8cf34-a569-426d-b41c-5fde52640e61?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-porter">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">🛡️</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">MBA Strategy</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Weighted Porter's 5 Forces</h3>
</div>
</div>
<p class="kit-card-desc">Quantitative scoring per competitive force, auto-generated dynamic Radar chart and economic moat diagnostic.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-porter')">
Details ℹ️
</button>
<a href="/en/posts/quantitative-porter-5-forces/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/90206641-21f3-4e06-9163-9bb90b16cbc9?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-pestel">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">🌐</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">MBA Strategy</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">PESTEL Matrix: Severity & Volatility</h3>
</div>
</div>
<p class="kit-card-desc">Evaluation of 6 macro factors with composite impact index and regulatory/macroeconomic heat map.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-pestel')">
Details ℹ️
</button>
<a href="/en/posts/quantitative-pestel-matrix/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/17a0781c-8001-47df-9cdd-25923041e1de?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-bcg">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⭐</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">MBA Strategy</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Dynamic BCG Portfolio Matrix</h3>
</div>
</div>
<p class="kit-card-desc">Automatic calculation of Relative Market Share, growth rate and dynamic bubble chart sized by revenue.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-bcg')">
Details ℹ️
</button>
<a href="/en/posts/dynamic-bcg-matrix/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/52cf8aa6-a595-49fe-b470-421140317013?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-mckinsey">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">💎</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">MBA Strategy</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">McKinsey / GE 3x3 Matrix</h3>
</div>
</div>
<p class="kit-card-desc">Multi-criteria weighting of Market Attractiveness and Competitive Strength with 3x3 matrix and strategic prescription.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-mckinsey')">
Details ℹ️
</button>
<a href="/en/posts/mckinsey-ge-matrix/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/ae0c6cd8-bb86-4a56-ad87-9625301afda9?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-dar">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⚖️</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Decisions</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">DAR Decision Matrix with Veto Criteria</h3>
</div>
</div>
<p class="kit-card-desc">Decide, Act, Review framework with Knockout / Veto criteria and weighted scoring for tech and business alternatives.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-dar')">
Details ℹ️
</button>
<a href="/en/posts/quantitative-dar-matrix/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/17db9367-dd18-4bb6-8f47-722d738c43c3?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-rice">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⚡</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Decisions</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Agile RICE & ICE Prioritization</h3>
</div>
</div>
<p class="kit-card-desc">Normalized Reach, Impact, Confidence and Effort to prioritize engineering backlogs and product roadmaps.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-rice')">
Details ℹ️
</button>
<a href="/en/posts/rice-ice-prioritization-matrix/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/4d360fcd-60d5-402a-9e58-3833e467fd3a?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-business-case">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">💰</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Decisions</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Financial Business Case (NPV, IRR & Payback)</h3>
</div>
</div>
<p class="kit-card-desc">Discounted Cash Flow (DCF) model, NPV, IRR, dynamic Payback period, and Tornado sensitivity analysis.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">9€</span>
<span class="kit-price-orig">29€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-business-case')">
Details ℹ️
</button>
<a href="/en/posts/financial-business-case-npv-irr/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/c2ff153f-2f95-4671-ab14-1b8e02301079?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-raci">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">👥</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Operations</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">RACI Matrix with Workload Balancing</h3>
</div>
</div>
<p class="kit-card-desc">Operational governance, single Accountable validation per deliverable, and role workload balance to avoid bottlenecks.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-raci')">
Details ℹ️
</button>
<a href="/en/posts/quantitative-raci-workload-matrix/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/97eec34f-011e-410c-a623-714218871b1a?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-amfe">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">⚠️</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Operations</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Risk Matrix & FMEA / AMFE (RPN)</h3>
</div>
</div>
<p class="kit-card-desc">Failure Mode and Effects Analysis with Risk Priority Number (RPN = Severity x Occurrence x Detection) and mitigation plan.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">7€</span>
<span class="kit-price-orig">22€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-amfe')">
Details ℹ️
</button>
<a href="/en/posts/quantitative-risk-matrix-fmea/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/6eea6aa0-fe9f-440b-8bb9-6f29b303e57a?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-pert">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📅</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Operations</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Stochastic PERT Estimation (3-Point)</h3>
</div>
</div>
<p class="kit-card-desc">Beta & Normal distribution to compute expected duration, variance and milestone delivery probability.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">5€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-pert')">
Details ℹ️
</button>
<a href="/en/posts/stochastic-3-point-pert-estimation/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/47843201-4db9-4d80-bb88-e59364fb6117?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-evm">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📈</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Operations</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Earned Value Management (EVM) Dashboard</h3>
</div>
</div>
<p class="kit-card-desc">S-Curve, CPI and SPI indices, Estimate at Completion (EAC/ETC), and predictive cost/schedule overrun diagnostics.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">7€</span>
<span class="kit-price-orig">24€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-evm')">
Details ℹ️
</button>
<a href="/en/posts/earned-value-management-evm-dashboard/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/188950c2-0fd9-4331-919f-237880e2c78b?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-stock">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📦</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Operations</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Safety Stock & Reorder Point Calculator</h3>
</div>
</div>
<p class="kit-card-desc">Stochastic modeling of demand and supplier lead time with Service Level (Z-score) and optimal Reorder Point.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Excel .xlsx + Sheets</span>
<span class="deliv-chip">PowerPoint 16:9</span>
<span class="deliv-chip">PDF Guide</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">6€</span>
<span class="kit-price-orig">19€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-stock')">
Details ℹ️
</button>
<a href="/en/posts/safety-stock-reorder-point-calculator/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/513e5cad-9f9f-4b53-a435-b511a846d79e?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card" id="pack-pulse">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">📊</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Software, AI & SDD</span>
<span class="kit-status-badge avail">🟢 Available</span>
</div>
<h3 class="kit-card-title">Datalaria Pulse: Content Ops & Notion Migration Kit</h3>
</div>
</div>
<p class="kit-card-desc">Commercial Dual Toolkit (ES/EN) for editorial teams: Automated master Excel workbooks with 6 sheets, native Tables and AutoFilters, dual Power Query M connectors (Notion CSV & Git public.json), Python migration CLI, and 5-page Executive PDF Guide.</p>
<div class="kit-deliverables-row">
<span class="deliv-chip">Dual ES/EN Excel</span>
<span class="deliv-chip">Power Query M</span>
<span class="deliv-chip">5p PDF + CLI</span>
</div>
</div>
<div class="kit-card-foot">
<div class="kit-pricing-box">
<span class="kit-price-curr">19€</span>
<span class="kit-price-orig">39€</span>
</div>
<div class="kit-btns-group">
<button type="button" class="btn-kit-info" onclick="openModal('pack-pulse')">
Details ℹ️
</button>
<a href="/en/posts/pulse-part1-goodbye-notion-content-ops/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<a href="https://datalaria.lemonsqueezy.com/checkout/buy/3aac3253-2081-44b5-af4d-c0ecfc257be0?embed=1" class="btn-kit-buy lemonsqueezy-button">Download →</a>
</div>
</div>
</div>

<div class="kit-card is-locked" id="pack-sdd">
<div>
<div class="kit-card-head">
<div class="kit-card-icon">🧬</div>
<div class="kit-card-title-wrap">
<div class="kit-card-meta">
<span class="kit-card-cat">Software, AI & SDD</span>
<span class="kit-status-badge soon">🔒 Jan 2027</span>
</div>
<h3 class="kit-card-title">Datalaria Helix: SDD Kit & 12-Agent Squad</h3>
</div>
</div>
<p class="kit-card-desc">Spec-Driven Development operating system with 12 specialized AI agents, deterministic XS–XL triage, UX/UI contracts, and verification & rollback CLI.</p>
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
Details ℹ️
</button>
<a href="/en/posts/sdd_vs_vibe_coding/" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>
<button type="button" class="btn-kit-waitlist" onclick="openWaitlistModal('pack-sdd')" title="Join Priority Early-Bird Waitlist">Notify Me 🧬</button>
</div>
</div>
</div>
  </div>

  <!-- VISTA 2: TABLA / DIRECTORIO EJECUTIVO -->
  <div class="kits-table-wrap" id="kits-table-wrap">
    <table class="kits-table">
      <thead>
        <tr>
          <th>Tool / Pack</th>
          <th>Topic</th>
          <th>Deliverables</th>
          <th>Price</th>
          <th>Status</th>
          <th style="text-align: right;">Actions</th>
        </tr>
      </thead>
      <tbody id="kits-table-body"></tbody>
    </table>
  </div>

  <!-- Estado vacío -->
  <div class="kits-empty" id="kits-empty">
    <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>
    <h3>No matching packs found</h3>
    <p style="font-size: 13px; margin-top: 4px;">Try changing the filter or search keyword.</p>
  </div>

  <!-- REAL SAVINGS COMPARISON BLOCK (M02 CRO · Hito 9.3) -->
  <section class="savings-compare-section" id="pricing-comparison" aria-labelledby="pricing-compare-heading">
    <div class="savings-compare-head">
      <span class="savings-kicker">💎 Real Savings Comparison</span>
      <h2 id="pricing-compare-heading" class="savings-title">Choose the right tier: Individual Kit, Suite, Mega Bundle or Team License</h2>
      <p class="savings-subtitle">All packs are one-time purchases with instant .ZIP download, B2B VAT/VIES invoice, and zero VBA macros.</p>
    </div>
    <div class="savings-compare-grid">
      <article class="savings-tier-card">
        <div class="savings-tier-badge">Fast Entry</div>
        <h3 class="savings-tier-name">Individual Kit</h3>
        <div class="savings-tier-price">5€ – 9€ <span>/ one-time</span></div>
        <ul class="savings-tier-list">
          <li>1 quantitative model (.xlsx + Sheets)</li>
          <li>16:9 PowerPoint deck + PDF Guide</li>
          <li>Ideal for a single executive decision</li>
        </ul>
        <a href="#kits-grid" class="btn-kit-info savings-tier-btn">Browse 14 kits →</a>
      </article>

      <article class="savings-tier-card">
        <div class="savings-tier-badge savings-badge-accent">Save 25% – 35%</div>
        <h3 class="savings-tier-name">Topic Suite</h3>
        <div class="savings-tier-price">15€ – 22€ <span>vs. 20€–34€</span></div>
        <ul class="savings-tier-list">
          <li>3 to 5 models in one core discipline</li>
          <li>MBA Strategy, Decisions, or Operations</li>
          <li>Instant savings up to 12€ per suite</li>
        </ul>
        <a href="#suites-quick-grid" class="btn-kit-info savings-tier-btn">Explore 3 Suites →</a>
      </article>

      <article class="savings-tier-card is-featured">
        <div class="savings-tier-badge savings-badge-gold">Best Value · Save &gt;52%</div>
        <h3 class="savings-tier-name">Total Mega Bundle</h3>
        <div class="savings-tier-price">39€ <span>vs. 82€ individually</span></div>
        <ul class="savings-tier-list">
          <li>All 13 strategy &amp; operations decision packs</li>
          <li>Direct savings of 43€ (launch pricing)</li>
          <li>Unlimited individual professional use</li>
        </ul>
        <a href="https://datalaria.lemonsqueezy.com/checkout/buy/88a976a2-f0e5-4e8e-a954-516767c7fed5?embed=1" class="btn-mega-buy lemonsqueezy-button savings-tier-btn">Download Mega Bundle • 39€ →</a>
      </article>

      <article class="savings-tier-card">
        <div class="savings-tier-badge savings-badge-b2b">Teams &amp; PMOs</div>
        <h3 class="savings-tier-name">Team License · Mega Bundle</h3>
        <div class="savings-tier-price">99€ – 149€ <span>/ 5 to 20 users</span></div>
        <ul class="savings-tier-list">
          <li>Full Mega Bundle (13 kits) in 1 single .ZIP</li>
          <li>PDF License Certificate + VAT/VIES &amp; PO invoice</li>
          <li>No installation or macros · 12 months updates</li>
        </ul>
        <a href="#b2b-team-license" class="btn-kit-info savings-tier-btn">View Team Licenses ↓</a>
      </article>
    </div>
  </section>

  <!-- B2B TEAM / CORPORATE LICENSE TIER (99€ - 149€ · Direct form) -->
  <section class="b2b-license-banner" id="b2b-team-license" aria-labelledby="b2b-license-heading">
    <div class="b2b-license-content">
      <span class="b2b-license-pill">🏢 Multi-User B2B Licenses · One-Time Payment · Zero Setup</span>
      <h2 id="b2b-license-heading">Using Datalaria kits across your team, PMO, or consultancy?</h2>
      <p>
        Share the <strong>full Mega Bundle (13 kits)</strong> or our Software/AI Kits across your company's SharePoint, Teams, or Drive with zero IT friction (0 VBA macros). We deliver <strong>1 single .ZIP archive</strong> together with a <strong>B2B PDF License Certificate</strong>, EU VAT/VIES or PO invoicing, and 12 months of updates: <strong>Team License (up to 5 users · 99 €)</strong> or <strong>Corporate License (up to 20 users · 149 €)</strong> as a one-time payment (no subscriptions, no server installation). Already bought a single pack? Your post-purchase email unlocks an exclusive <strong>20% upgrade credit</strong>.
      </p>
      <div class="b2b-license-tiers-inline">
        <div class="b2b-tier-chip"><strong>Team · Mega Bundle (5 users):</strong> 99 € one-time</div>
        <div class="b2b-tier-chip"><strong>Corporate / PMO (20 users):</strong> 149 € one-time</div>
        <div class="b2b-tier-chip"><strong>Digital delivery:</strong> 1 .ZIP + PDF License + VAT/VIES &amp; PO</div>
      </div>
    </div>
    <div class="b2b-license-actions">
      <a href="/en/contact/?topic=b2b-license" class="btn-mega-buy b2b-license-cta" data-tier="b2b-team-99-149">
        Request Team License (99€–149€) →
      </a>
      <span class="b2b-license-note">Reply within 24 business hours · Direct B2B form</span>
    </div>
  </section>

  <!-- COMPACT NATIVE <details> FAQ (Modern Web Guidance accordion) -->
  <section class="catalog-faq" id="catalog-faq" aria-labelledby="catalog-faq-heading">
    <div class="catalog-faq-head">
      <h2 id="catalog-faq-heading">Frequently Asked Questions: Licenses, Formats &amp; Guarantee</h2>
      <p>Direct answers for individual buyers, procurement teams, and corporate IT reviews.</p>
    </div>
    <div class="catalog-faq-list">
      <details class="catalog-faq-item">
        <summary>What license comes with an individual purchase and how does the Team License (99 €–149 €) work?</summary>
        <div class="catalog-faq-body">
          <p>Each individual purchase (Kit, Suite, or 39 € Mega Bundle) grants a perpetual license for <strong>1 professional</strong> (you may present outputs to clients and executive boards). If you want to share editable source files of the <strong>full Mega Bundle</strong> internally with 2–5 colleagues on your company SharePoint/Drive, choose the <strong>Team License (99 €)</strong>; for PMOs, departments, or consultancies up to 20 users, choose the <strong>Corporate License (149 €)</strong>. You receive <strong>1 single .ZIP package</strong>, a <strong>commercial PDF License Certificate</strong> issued to your company, and a deductible VAT/VIES invoice (no technical deployment or 1-on-1 setup required).</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>Do the Excel models use VBA macros or trigger corporate IT security blocks?</summary>
        <div class="catalog-faq-body">
          <p><strong>Zero VBA macros.</strong> Every workbook relies strictly on native audited formulas in standard <code>.xlsx</code> format compatible with Microsoft 365, Excel 2016+, and Google Sheets, paired with 16:9 PowerPoint slides and vector PDF guides—clearing corporate IT firewalls with zero friction.</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>How do instant downloads and deductible VAT / VIES invoices work?</summary>
        <div class="catalog-faq-body">
          <p>Checkout is processed by <strong>Lemon Squeezy</strong> (Merchant of Record). Immediately after payment you receive the <code>.ZIP</code> download link plus an automatic official B2B invoice where you can enter your company name and EU VAT / Tax ID (VIES).</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>Are updates included, and can I upgrade from a single Kit to a Suite or Mega Bundle?</summary>
        <div class="catalog-faq-body">
          <p>Yes. Minor improvements and bug fixes for your purchased kit are delivered free via your Lemon Squeezy download link. In addition, after purchasing any standalone kit you receive an exclusive <strong>20% upgrade credit</strong> toward any Suite or the Total Mega Bundle.</p>
        </div>
      </details>
      <details class="catalog-faq-item">
        <summary>When will scheduled upcoming kits (pack-obs and Datalaria Helix) unlock?</summary>
        <div class="catalog-faq-body">
          <p>We enforce strict QA-gated launch dates: <strong>IEC 62402 Obsolescence &amp; LTB Kit (pack-obs)</strong> launches on <strong>December 9, 2026</strong> (you can test the free Agentic Radar v2.0 Sandbox today), and <strong>Datalaria Helix (12-Agent SDD OS)</strong> launches on <strong>January 19, 2027</strong> with Early-Bird waitlist pricing at 19 € (List 39 €).</p>
        </div>
      </details>
    </div>
  </section>

  <!-- PIE DE GARANTÍA Y CONFIANZA B2B COMPACTO -->
  <div class="b2b-trust-row">
    <div class="trust-col">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
      <div>
        <strong>Official B2B Invoice with VAT</strong>
        <p>Automatic deductible invoice generation with NIF/CIF or EU VAT (VIES) for companies and self-employed.</p>
      </div>
    </div>
    <div class="trust-col">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
      <div>
        <strong>Instant & Secure Download</strong>
        <p>Immediate access to the .ZIP archive after encrypted checkout via Lemon Squeezy (Merchant of Record).</p>
      </div>
    </div>
    <div class="trust-col">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
      <div>
        <strong>Guaranteed Compatibility</strong>
        <p>Models validated across Microsoft 365, Excel 2016+, Google Sheets, 16:9 PowerPoint and zero vulnerable VBA macros.</p>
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
        Detailed pack description.
      </p>

      <div class="modal-preview-box" id="modal-preview"></div>

      <div class="modal-section-title">Deliverables included in download:</div>
      <div class="modal-deliv-tags" id="modal-delivs"></div>

      <div class="modal-section-title">Technical & executive features:</div>
      <ul class="modal-features-list" id="modal-features"></ul>
    </div>

    <div class="modal-foot">
      <div>
        <span style="font-size: 12px; color: var(--text-muted);">Price:</span>
        <span id="modal-price" style="font-size: 18px; font-weight: 700; color: var(--text-main); font-family: var(--font-mono); margin-left: 4px;">5€</span>
      </div>
      <div style="display: flex; gap: 8px;">
        <a href="#" id="modal-guide-link" class="btn-kit-info" style="text-decoration: none;">Read free guide →</a>
        <a href="#" id="modal-buy-link" class="btn-kit-buy lemonsqueezy-button">Download Pack →</a>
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
          <div style="font-size: 18px; font-weight: 700; color: #f8fafc;">Datalaria Helix Priority Waitlist</div>
          <div style="font-size: 12px; color: #38bdf8; font-weight: 600;">January 2027 Launch · Early-Bird 19€ (List 39€)</div>
        </div>
      </div>
      <button class="btn-modal-close" onclick="closeWaitlistModal()" title="Close" style="background: none; border: none; color: #94a3b8; cursor: pointer; padding: 4px;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
    </div>
    <div style="margin-bottom: 16px; font-size: 13px; line-height: 1.5; color: #cbd5e1;">
      Sign up to receive the free Starter Kit at launch and lock in your <strong>19€ Early-Bird discount</strong> for the full 12-agent SDD engineering squad.
    </div>
    <form id="waitlist-form-catalog" onsubmit="submitCatalogWaitlist(event)" style="display: flex; flex-direction: column; gap: 12px;">
      <input type="text" id="wl-name" name="name" autocomplete="name" required placeholder="Your name" style="padding: 10px 14px; border-radius: 8px; border: 1px solid #334155; background: #020617; color: #f8fafc; font-size: 14px;" />
      <input type="email" id="wl-email" name="email" autocomplete="email" required placeholder="Your work email" style="padding: 10px 14px; border-radius: 8px; border: 1px solid #334155; background: #020617; color: #f8fafc; font-size: 14px;" />
      <button type="submit" id="wl-submit-btn" style="padding: 12px; border-radius: 8px; border: none; background: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%); color: #ffffff; font-weight: 700; font-size: 14px; cursor: pointer; margin-top: 4px;">
        Reserve Early-Bird Spot (19€) →
      </button>
    </form>
    <div id="wl-feedback" style="display: none; margin-top: 12px; font-size: 13px; font-weight: 600; text-align: center;"></div>
    <div style="margin-top: 14px; font-size: 11px; color: #94a3b8; text-align: center;">
      🔒 Zero spam. We will only email you priority access to the Kit.
    </div>
  </div>
</div>


<script src="https://assets.lemonsqueezy.com/lemon.js" defer></script>

<script>

  // GA4 B2B Telemetry (non-blocking beacon transport)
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

  // GA4 Telemetry for B2B Team License CTA & native <details> FAQ
  document.addEventListener('click', function(e) {
    const b2bBtn = e.target.closest('.b2b-license-cta');
    if (b2bBtn) {
      trackKitEvent('b2b_license_inquiry', {
        tier: b2bBtn.dataset.tier || 'b2b-team',
        language: 'en',
        source: 'resources_catalog'
      });
    }
  });
  document.addEventListener('toggle', function(e) {
    if (e.target && e.target.matches('.catalog-faq-item') && e.target.open) {
      const q = e.target.querySelector('summary')?.textContent.trim().slice(0, 80) || 'faq';
      trackKitEvent('faq_expand', { question: q, language: 'en' });
    }
  }, true);

  // Delegated click listener on Lemon Squeezy checkout buttons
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
      language: 'en'
    });
  });

  // Modal visual preview renderer (WebP capture or fallback SVG/CSS mock)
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
                    <th>Cell / Agent</th>
                    <th>Size</th>
                    <th>Gate Status</th>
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
                <div class="mock-pptx-header">SDD SQUAD</div>
                <div style="font-size: 11px; font-weight: 700; color: #f8fafc; margin-bottom: 4px;">0 Vibe Debt · Atomic Rollback</div>
                <div class="mock-pptx-kpi-row">
                  <div class="mock-pptx-kpi">
                    <div class="mock-pptx-kpi-val">12</div>
                    <div class="mock-pptx-kpi-lbl">AI Agents</div>
                  </div>
                </div>
              </div>
              <div class="mock-pptx-footer">
                <span>🟢 Verified</span>
                <span>Datalaria Helix</span>
              </div>
            </div>
          </div>
        </div>
      `;
    }
    const formulaText = 'fx =SUMPRODUCT(Weights, Scores)';
    const colHeader = 'Strategic Factor';
    const weightHeader = 'Weight';
    const scoreHeader = 'Score';
    const deckHeader = '16:9 EXECUTIVE SLIDE';
    const committeeLabel = 'Executive Board Review';
    const decisionLabel = 'Quantitative Verdict';
    const moatStatus = '🟢 Approved Decision';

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
                  <td>Strategic Criterion A</td>
                  <td>35%</td>
                  <td><strong style="color: #34d399;">8.8 / 10</strong></td>
                </tr>
                <tr>
                  <td>Competitive Barrier B</td>
                  <td>40%</td>
                  <td><strong style="color: #38bdf8;">9.2 / 10</strong></td>
                </tr>
                <tr>
                  <td>Operational Feasibility C</td>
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
    "topicLabel": "Complete C-Level Collection",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • 13 Packs (EN + ES)",
    "price": "39€",
    "origPrice": "82€",
    "icon": "👑",
    "tag": "👑 Save >52% • 78 Executive Files",
    "delivs": [
      "26 Excel + Sheets Models (EN+ES)",
      "26 PowerPoint 16:9 Decks",
      "26 Methodology PDF Guides"
    ],
    "desc": "The complete arsenal across all 3 Suites (13 quantitative tools) in dual English & Spanish editions: Suite 01 MBA Strategy, Suite 02 Decision Making, and Suite 03 PMBOK Operational Control.",
    "features": [
      "Suite 01 MBA Strategy (5 packs): Quantitative PESTEL, Porter's 5 Forces, SWOT-TOWS, Dynamic BCG, and McKinsey/GE 3×3",
      "Suite 02 Decision Making (3 packs): CMMI DAR Matrix with Veto Criteria, Agile RICE/ICE, and DCF Financial Business Case (NPV/IRR/Tornado)",
      "Suite 03 PMBOK Operational Control (5 packs): Quantitative RACI FTE Matrix, FMEA Risk Matrix, 3-Point PERT, EVM S-Curve, and Safety Stock ROP",
      "Zero blocked VBA macros: protected Excel/Sheets formulas, Minto Pyramid 16:9 PPTX decks, and PDF defense playbooks"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/88a976a2-f0e5-4e8e-a954-516767c7fed5?embed=1",
    "guideUrl": "",
    "previewImg": "/images/recursos/mega-bundle-preview-en.png"
  },
  "estrategia": {
    "id": "suite-01",
    "title": "Suite 1: MBA Corporate Strategy",
    "topic": "estrategia",
    "topicLabel": "MBA Strategy",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Complete Suite (5 Packs)",
    "price": "19€",
    "origPrice": "28€",
    "icon": "🏛️",
    "tag": "👑 Complete Suite 01 • 32% Off",
    "delivs": [
      "10 Excel + Sheets Models",
      "10 PowerPoint 16:9 Decks",
      "5 Methodology PDF Guides"
    ],
    "desc": "Includes all 5 Executive Decision Packs: SWOT TOWS, Porter, PESTEL, BCG and McKinsey with all matrix models, executive slide decks, and methodology guides.",
    "features": [
      "Complete 5-framework collection: PESTEL, Porter, SWOT-TOWS, BCG and McKinsey/GE",
      "10 automated templates in Excel & Google Sheets with dynamic charting and error checks",
      "10 executive slide decks in PowerPoint 16:9 with boardroom-ready Action Titles",
      "Full PDF methodology guides with mathematical formulations and real enterprise case studies"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/6afa0df4-fec1-4227-a183-9e5bcc738bdd?embed=1",
    "guideUrl": "/en/posts/corporate-strategy-mba-quantitative-framework/",
    "previewImg": "/images/recursos/suite-01-preview-en.png"
  },
  "decisiones": {
    "id": "suite-02",
    "title": "Suite 2: Decision Making & Prioritization",
    "topic": "decisiones",
    "topicLabel": "Decision Making",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Complete Suite (3 Packs)",
    "price": "15€",
    "origPrice": "20€",
    "icon": "⚖️",
    "tag": "👑 Complete Suite 02 • 25% Off",
    "delivs": [
      "6 Excel + Sheets Models",
      "6 PowerPoint 16:9 Decks",
      "3 Methodology PDF Guides"
    ],
    "desc": "The 3 indispensable tools for Investment Committees & PMs: DAR Veto Matrix, Agile RICE & ICE, and Financial Business Case NPV/IRR.",
    "features": [
      "DAR Decision Matrix with Veto criteria to safeguard boardroom signoffs",
      "RICE & ICE prioritization framework with normalized scoring and roadmap view",
      "Financial Business Case with 5-year cash-flow forecasting, NPV, IRR, and Payback",
      "Executive 16:9 slide decks and step-by-step implementation playbooks"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/4e2ca8b1-a6f9-43b7-851a-72c44d9bc13d?embed=1",
    "guideUrl": "/en/posts/decision-making-prioritization-quantitative-framework/",
    "previewImg": "/images/recursos/suite-02-preview-en.png"
  },
  "operaciones": {
    "id": "suite-03",
    "title": "Suite 3: Operational Control & PMBOK",
    "topic": "operaciones",
    "topicLabel": "Operations Control",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Complete Suite (5 Packs)",
    "price": "22€",
    "origPrice": "34€",
    "icon": "⚙️",
    "tag": "👑 Complete Suite 03 • 35% Off",
    "delivs": [
      "10 Excel + Sheets Models",
      "10 PowerPoint 16:9 Decks",
      "5 Methodology PDF Guides"
    ],
    "desc": "The 5 Executive Packs for Operations Directors & Project Managers: RACI, FMEA, PERT, EVM S-Curve, and Safety Stock.",
    "features": [
      "RACI Matrix with single-accountable governance validation",
      "FMEA Risk Matrix with automated Risk Priority Number (RPN) calculation",
      "PERT Probabilistic Estimation with critical path and variance formulas",
      "EVM (Earned Value Management) with S-Curve, CPI, SPI, and EAC forecasting",
      "Safety Stock Model with customer service levels, stochastic demand and reorder points"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/ee578b8e-29d6-4361-ba19-4b0b5abfd89a?embed=1",
    "guideUrl": "/en/posts/operational-control-pmbok-quantitative-framework/",
    "previewImg": "/images/recursos/suite-03-preview-en.png"
  },
  "software": {
    "id": "suite-sdd",
    "title": "Datalaria Helix: SDD Suite & 12-Agent AI Engineering Squad",
    "topic": "software",
    "topicLabel": "Software Engineering & AI",
    "status": "coming",
    "statusLabel": "🔒 LAUNCHING JAN 2027 • Early-Bird",
    "price": "19€",
    "origPrice": "39€",
    "icon": "🧬",
    "tag": "🧬 Launching Jan 2027 • Early-Bird 19€",
    "delivs": [
      "12 AI Agents Squad",
      "CLI Verify & Rollback",
      "Spec & UX Blueprints"
    ],
    "desc": "SDD operating system with a coordinated 12-agent engineering squad, deterministic XS–XL triage, UX/UI design contracts, and verification & rollback CLI.",
    "features": [
      "Coordinated 12-Agent AI Squad with Orchestrator (XS–XL triage), UX/UI Designer, and independent QA Verifier with veto power",
      "Native adapters for Google Antigravity, Claude Code, Cursor, and Codex with persistent memory",
      "Executable SPEC.md, AGENT_SPEC.md, and design.md visual contracts",
      "Zero-dependency Python CLI (init, triage, checkpoint, verify, rollback) and Executive PDF Playbook"
    ],
    "checkoutUrl": "#",
    "guideUrl": "/en/posts/sdd_vs_vibe_coding/",
    "previewImg": "/images/recursos/helix-preview-en.png"
  }
};
  const KITS_DATA = [
  {
    "id": "pack-dafo",
    "title": "Quantitative SWOT & TOWS Matrix",
    "topic": "estrategia",
    "topicLabel": "MBA Strategy",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • C-Level Bestseller",
    "price": "5€",
    "origPrice": "19€",
    "icon": "🎯",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Numerical weighting of Strengths and Weaknesses, automatic TOWS action formulation and executive board slide.",
    "features": [
      "Normalized factor weighting with auditable objective evidence",
      "Automated TOWS matrix (Correct, Adapt, Maintain, Exploit)",
      "16:9 PowerPoint slide with Action Titles and Decision Required box",
      "PDF methodological guide with mathematical formulas and real case study"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/b7f8cf34-a569-426d-b41c-5fde52640e61?embed=1",
    "guideUrl": "/en/posts/quantitative-swot-tows-matrix/",
    "previewImg": "/images/recursos/dafo-preview-en.png"
  },
  {
    "id": "pack-porter",
    "title": "Weighted Porter's 5 Forces",
    "topic": "estrategia",
    "topicLabel": "MBA Strategy",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Industry Analysis",
    "price": "6€",
    "origPrice": "19€",
    "icon": "🛡️",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Quantitative scoring per competitive force, auto-generated dynamic Radar chart and economic moat diagnostic.",
    "features": [
      "Numerical scoring from 0 to 10 per market power dimension",
      "Dynamic Radar chart directly exportable to board presentation",
      "PPTX slide with tuned container for 1-click export",
      "Methodological guide on barriers to entry and industry profitability"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/90206641-21f3-4e06-9163-9bb90b16cbc9?embed=1",
    "guideUrl": "/en/posts/quantitative-porter-5-forces/",
    "previewImg": "/images/recursos/porter-preview-en.png"
  },
  {
    "id": "pack-pestel",
    "title": "PESTEL Matrix: Severity & Volatility",
    "topic": "estrategia",
    "topicLabel": "MBA Strategy",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Macro Risk",
    "price": "5€",
    "origPrice": "19€",
    "icon": "🌐",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Evaluation of 6 macro factors with composite impact index and regulatory/macroeconomic heat map.",
    "features": [
      "Weighted evaluation of Political, Economic, Social, Tech, Environmental & Legal factors",
      "Automated heat map with early warning traffic light indicators",
      "PPTX slide with uncertainty matrix for steering committees",
      "PDF guide on strategic foresight and scenario planning"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/17a0781c-8001-47df-9cdd-25923041e1de?embed=1",
    "guideUrl": "/en/posts/quantitative-pestel-matrix/",
    "previewImg": "/images/recursos/pestel-preview-en.png"
  },
  {
    "id": "pack-bcg",
    "title": "Dynamic BCG Portfolio Matrix",
    "topic": "estrategia",
    "topicLabel": "MBA Strategy",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Portfolio Management",
    "price": "6€",
    "origPrice": "19€",
    "icon": "⭐",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Automatic calculation of Relative Market Share, growth rate and dynamic bubble chart sized by revenue.",
    "features": [
      "Quantitative quadrant classification: Stars, Cash Cows, Question Marks, Dogs",
      "Bubble chart auto-scaled by sales volume",
      "PPTX slide with capital allocation and divestment guidelines",
      "PDF guide on product lifecycle and cash flow management"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/52cf8aa6-a595-49fe-b470-421140317013?embed=1",
    "guideUrl": "/en/posts/dynamic-bcg-matrix/",
    "previewImg": "/images/recursos/bcg-preview-en.png"
  },
  {
    "id": "pack-mckinsey",
    "title": "McKinsey / GE 3x3 Matrix",
    "topic": "estrategia",
    "topicLabel": "MBA Strategy",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Capital Allocation",
    "price": "6€",
    "origPrice": "19€",
    "icon": "💎",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Multi-criteria weighting of Market Attractiveness and Competitive Strength with 3x3 matrix and strategic prescription.",
    "features": [
      "Multi-criteria scoring with rigorous mathematical normalization",
      "Automatic 9-cell strategic mapping (Invest, Protect, Harvest)",
      "Executive PPTX slide for capital allocation committees",
      "PDF guide on Strategic Business Unit (SBU) prioritization"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/ae0c6cd8-bb86-4a56-ad87-9625301afda9?embed=1",
    "guideUrl": "/en/posts/mckinsey-ge-matrix/",
    "previewImg": "/images/recursos/mckinsey-ge-preview-en.png"
  },
  {
    "id": "pack-dar",
    "title": "DAR Decision Matrix with Veto Criteria",
    "topic": "decisiones",
    "topicLabel": "Decisions",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • C-Level Governance",
    "price": "6€",
    "origPrice": "19€",
    "icon": "⚖️",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Decide, Act, Review framework with Knockout / Veto criteria and weighted scoring for tech and business alternatives.",
    "features": [
      "Automated Knockout rules (instant rejection of non-viable options)",
      "Weighted scoring matrix for finalist vendor/tech options",
      "PPTX slide formatted as Board Resolution with approval sign-off",
      "PDF guide on mitigating cognitive bias in critical decisions"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/17db9367-dd18-4bb6-8f47-722d738c43c3?embed=1",
    "guideUrl": "/en/posts/quantitative-dar-matrix/",
    "previewImg": "/images/recursos/dar-preview-en.png"
  },
  {
    "id": "pack-rice",
    "title": "Agile RICE & ICE Prioritization",
    "topic": "decisiones",
    "topicLabel": "Decisions",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Product & Engineering",
    "price": "5€",
    "origPrice": "19€",
    "icon": "⚡",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Normalized Reach, Impact, Confidence and Effort to prioritize engineering backlogs and product roadmaps.",
    "features": [
      "Simultaneous calculation of RICE Score and ICE Agility Index",
      "Evidence-based confidence scale to eliminate subjective opinions",
      "PPTX Release Roadmap slide ranked by technical ROI",
      "PDF guide on technical debt vs new feature prioritization"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/4d360fcd-60d5-402a-9e58-3833e467fd3a?embed=1",
    "guideUrl": "/en/posts/rice-ice-prioritization-matrix/",
    "previewImg": "/images/recursos/rice-ice-preview-en.png"
  },
  {
    "id": "pack-business-case",
    "title": "Financial Business Case (NPV, IRR & Payback)",
    "topic": "decisiones",
    "topicLabel": "Decisions",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Investment Committee",
    "price": "9€",
    "origPrice": "29€",
    "icon": "💰",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Discounted Cash Flow (DCF) model, NPV, IRR, dynamic Payback period, and Tornado sensitivity analysis.",
    "features": [
      "Full 5-year DCF model with configurable WACC discount rate",
      "Two-dimensional sensitivity tables and automated Tornado chart",
      "Executive Capex Request slide ready for CFO approval",
      "PDF guide on corporate finance applied to tech projects"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/c2ff153f-2f95-4671-ab14-1b8e02301079?embed=1",
    "guideUrl": "/en/posts/financial-business-case-npv-irr/",
    "previewImg": "/images/recursos/business-case-preview-en.png"
  },
  {
    "id": "pack-raci",
    "title": "RACI Matrix with Workload Balancing",
    "topic": "operaciones",
    "topicLabel": "Operations",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • PMBOK & Operations",
    "price": "5€",
    "origPrice": "19€",
    "icon": "👥",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Operational governance, single Accountable validation per deliverable, and role workload balance to avoid bottlenecks.",
    "features": [
      "Single Accountable automated audit (zero or multiple 'A' warning)",
      "Workload histogram by role to prevent employee burnout",
      "PPTX Governance Charter & Project Responsibilities slide",
      "PDF guide on stakeholder management and role clarity"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/97eec34f-011e-410c-a623-714218871b1a?embed=1",
    "guideUrl": "/en/posts/quantitative-raci-workload-matrix/",
    "previewImg": "/images/recursos/raci-preview-en.png"
  },
  {
    "id": "pack-amfe",
    "title": "Risk Matrix & FMEA / AMFE (RPN)",
    "topic": "operaciones",
    "topicLabel": "Operations",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Quality & Risk",
    "price": "7€",
    "origPrice": "22€",
    "icon": "⚠️",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Failure Mode and Effects Analysis with Risk Priority Number (RPN = Severity x Occurrence x Detection) and mitigation plan.",
    "features": [
      "Standardized RPN calculation compliant with ISO/PMBOK standards",
      "Dynamic mitigation heat map tracking residual RPN",
      "PPTX Critical Risk Map slide for steering/crisis committees",
      "PDF methodological guide on reliability and defect mitigation"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/6eea6aa0-fe9f-440b-8bb9-6f29b303e57a?embed=1",
    "guideUrl": "/en/posts/quantitative-risk-matrix-fmea/",
    "previewImg": "/images/recursos/amfe-preview-en.png"
  },
  {
    "id": "pack-pert",
    "title": "Stochastic PERT Estimation (3-Point)",
    "topic": "operaciones",
    "topicLabel": "Operations",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Scheduling",
    "price": "5€",
    "origPrice": "19€",
    "icon": "📅",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Beta & Normal distribution to compute expected duration, variance and milestone delivery probability.",
    "features": [
      "Expected duration Te = (O + 4M + P) / 6 and variance calculation",
      "Z-score delivery probability calculator for hard deadlines",
      "PPTX Schedule slide with 95% Confidence Interval bands",
      "PDF guide on schedule buffer management and float analysis"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/47843201-4db9-4d80-bb88-e59364fb6117?embed=1",
    "guideUrl": "/en/posts/stochastic-3-point-pert-estimation/",
    "previewImg": "/images/recursos/pert-preview-en.png"
  },
  {
    "id": "pack-evm",
    "title": "Earned Value Management (EVM) Dashboard",
    "topic": "operaciones",
    "topicLabel": "Operations",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Cost Control",
    "price": "7€",
    "origPrice": "24€",
    "icon": "📈",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "S-Curve, CPI and SPI indices, Estimate at Completion (EAC/ETC), and predictive cost/schedule overrun diagnostics.",
    "features": [
      "PV, EV, and AC tracking with real-time CV and SV computation",
      "CPI & SPI efficiency indices with cumulative interactive S-Curve",
      "Executive PPTX slide with monthly budget health traffic lights",
      "PDF guide on PMI Earned Value Management standard"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/188950c2-0fd9-4331-919f-237880e2c78b?embed=1",
    "guideUrl": "/en/posts/earned-value-management-evm-dashboard/",
    "previewImg": "/images/recursos/evm-preview-en.png"
  },
  {
    "id": "pack-stock",
    "title": "Safety Stock & Reorder Point Calculator",
    "topic": "operaciones",
    "topicLabel": "Operations",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Supply Chain",
    "price": "6€",
    "origPrice": "19€",
    "icon": "📦",
    "delivs": [
      "Excel .xlsx + Sheets",
      "PowerPoint 16:9",
      "PDF Guide"
    ],
    "desc": "Stochastic modeling of demand and supplier lead time with Service Level (Z-score) and optimal Reorder Point.",
    "features": [
      "Combined variability models: demand uncertainty & lead time variance",
      "Dynamic inventory chart highlighting safety buffer stock",
      "PPTX Inventory Policy slide for Supply Chain steering committees",
      "PDF guide on working capital optimization and stockout prevention"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/513e5cad-9f9f-4b53-a435-b511a846d79e?embed=1",
    "guideUrl": "/en/posts/safety-stock-reorder-point-calculator/",
    "previewImg": "/images/recursos/stock-preview-en.png"
  },
    {
    "id": "pack-pulse",
    "title": "Datalaria Pulse: Content Ops & Notion Migration Kit",
    "topic": "software",
    "topicLabel": "Software, AI & SDD",
    "status": "available",
    "statusLabel": "🟢 AVAILABLE • Content Ops",
    "price": "19€",
    "origPrice": "39€",
    "icon": "📊",
    "delivs": [
      "Dual Automated Excel Workbook (ES & EN)",
      "Dual Power Query M Connectors (Notion & Git)",
      "CLI Migration Engine + Executive PDF Guides"
    ],
    "desc": "Commercial Dual Toolkit (ES/EN) for editorial teams: Automated master Excel workbooks with 6 sheets, native Tables and AutoFilters, dual Power Query M connectors (Notion CSV & Git public.json), Python migration CLI, and 5-page Executive PDF Guide.",
    "features": [
      "Complete Dual Edition (ES/EN) organized into standalone ES/ and EN/ directories for immediate deployment",
      "Automated Master Excel Workbooks (.xlsx) with 6 sheets, native tables with column filters, freeze panes, live Kanban, and executive Dashboard without VBA macros",
      "Bilingual Power Query M connectors: 1-click synchronization from Notion CSV exports and Git public.json manifests",
      "Deterministic Python migration engine (migrate_notion.py) with multi-language support (--lang es/en), direct export to .xlsx, .yaml or .json + test dataset",
      "Universal zero-dependency repository scanner (pulse_repo_scanner.py) for editorial audits and CI/CD pipelines",
      "Executive 5-page A4 PDF guide and canonical data dictionary specifications (ESPECIFICACION_CAMPOS_ES.md & FIELD_SPECIFICATION_EN.md)"
    ],
    "checkoutUrl": "https://datalaria.lemonsqueezy.com/checkout/buy/3aac3253-2081-44b5-af4d-c0ecfc257be0?embed=1",
    "guideUrl": "/en/posts/pulse-part1-goodbye-notion-content-ops/",
    "previewImg": "/images/recursos/pulse-preview-en.png"
  },
{
    "id": "pack-sdd",
    "title": "Datalaria Helix: SDD Kit & 12-Agent Squad",
    "topic": "software",
    "topicLabel": "Software, AI & SDD",
    "status": "coming",
    "statusLabel": "🔒 LAUNCHING JAN 2027 • Early-Bird",
    "price": "19€",
    "origPrice": "39€",
    "icon": "🧬",
    "delivs": [
      "12 AI Agents Squad",
      "CLI Verify & Rollback",
      "Spec & UX Blueprints"
    ],
    "desc": "Spec-Driven Development operating system with 12 specialized AI agents, deterministic XS–XL triage, UX/UI contracts, and verification & rollback CLI.",
    "features": [
      "Coordinated 12-Agent AI Squad (XS–XL Orchestrator, Product Analyst, Architect, UX/UI, Frontend, Backend, APIs/MCP, Media/i18n, Monetization, Security, Veto QA, and Release)",
      "Ready-to-use adapters for Google Antigravity, Claude Code, Cursor, and Codex with persistent state memory (ROADMAP.md & DECISIONS.md)",
      "Executable SPEC.md, AGENT_SPEC.md, and anti-cookie-cutter design.md visual contracts",
      "Zero-dependency Python CLI (init, triage, new-spec, checkpoint, verify, rollback) and Executive PDF Playbook"
    ],
    "checkoutUrl": "#",
    "guideUrl": "/en/posts/sdd_vs_vibe_coding/",
    "previewImg": "/images/recursos/helix-preview-en.png"
  }
];


  let currentTopic = 'all';
  let currentStatus = 'all';
  let searchQuery = '';
  let currentView = 'grid';

  function setTopic(topic) {
    currentTopic = topic;
    trackKitEvent('filter_catalog', { category: topic, type: 'topic', language: 'en' });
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
      // Hide quick 3 suites grid in filtered views
      if (quickGrid) quickGrid.style.display = 'none';

      // Show Mega Bundle in all suites except SDD (software)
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
        document.getElementById('suite-ctx-orig').textContent = suite.origPrice ? suite.origPrice + ' individually' : '';

        const btnBox = document.getElementById('suite-ctx-btn-box');
        const isAvailable = (suite.status === 'available' || suite.available === true);
        if (isAvailable) {
          btnBox.innerHTML = `
            <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
              <button type="button" class="btn-kit-info" onclick="openModal('${suite.id}')">
                Details ℹ️
              </button>
              ${suite.guideUrl 
                ? `<a href="${suite.guideUrl}" class="btn-kit-info" title="Read technical article">Technical article 📖</a>` 
                : `<span class="btn-kit-info btn-disabled" title="Technical article coming soon">Article coming soon</span>`
              }
              <a href="${suite.checkoutUrl}" class="btn-kit-buy lemonsqueezy-button" title="Download Complete Suite (.ZIP)">Download →</a>
            </div>
          `;
        } else {
          btnBox.innerHTML = `
            <div class="kit-btns-group" style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
              <button type="button" class="btn-kit-info" onclick="openModal('${suite.id}')">Details ℹ️</button>
              ${suite.guideUrl ? `<a href="${suite.guideUrl}" class="btn-kit-info" title="Read technical article">Technical article 📖</a>` : ''}
              <button type="button" class="btn-kit-waitlist" onclick="openWaitlistModal('${suite.id}')">Notify Me 🧬</button>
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
        trackKitEvent('filter_catalog', { category: searchQuery, type: 'search', language: 'en' });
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
      counterEl.textContent = `Showing ${filtered.length} Kits (${availCount} Available)`;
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
                    ${kit.status === 'available' ? '🟢 Available' : '🔒 Coming Soon'}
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
                Details ℹ️
              </button>
              ${kit.guideUrl 
                ? `<a href="${kit.guideUrl}" class="btn-kit-info" title="Read technical article">Technical Article 📖</a>` 
                : `<span class="btn-kit-info btn-disabled" title="Technical article coming soon">Article coming soon</span>`
              }
              ${kit.status === 'available' 
                ? `<a href="${kit.checkoutUrl}" class="btn-kit-buy lemonsqueezy-button">Download →</a>`
                : `<button type="button" class="btn-kit-waitlist" onclick="openWaitlistModal('${kit.id}')" title="Notify me at launch">Notify Me 🧬</button>`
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
              ${kit.status === 'available' ? '🟢 Available' : '🔒 Coming Soon'}
            </span>
          </td>
          <td style="text-align: right;">
            <div style="display: inline-flex; gap: 6px; align-items: center;">
              <button type="button" class="btn-kit-info" onclick="openModal('${kit.id}')" style="padding: 4px 8px; font-size: 11px;">
                Info
              </button>
              ${kit.guideUrl
                ? `<a href="${kit.guideUrl}" class="btn-kit-info" style="padding: 4px 8px; font-size: 11px;" title="Read technical article">Article</a>`
                : `<span class="btn-kit-info btn-disabled" style="padding: 4px 8px; font-size: 11px;" title="Technical article coming soon">Coming soon</span>`
              }
              ${kit.status === 'available'
                ? `<a href="${kit.checkoutUrl}" class="btn-kit-buy lemonsqueezy-button" style="padding: 4px 10px; font-size: 11px;">Buy</a>`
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
    document.getElementById('modal-cat').textContent = kit.topicLabel;
    document.getElementById('modal-desc').textContent = kit.desc;
    document.getElementById('modal-price').textContent = kit.origPrice ? `${kit.price} (was ${kit.origPrice})` : kit.price;

    renderModalPreview(kit, false);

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
      buyBtn.textContent = kit.id === 'mega-bundle' ? `Download Mega Bundle • ${kit.price}` : (kit.id.startsWith('suite') ? `Download Suite • ${kit.price}` : `Download Pack • ${kit.price}`);
      buyBtn.style.display = 'inline-flex';
      buyBtn.onclick = null;
    } else {
      buyBtn.href = '#';
      buyBtn.className = 'btn-kit-waitlist';
      buyBtn.textContent = 'Join Waitlist (19€ Early-Bird) 🧬';
      buyBtn.style.display = 'inline-flex';
      buyBtn.onclick = function(e) { e.preventDefault(); closeModal(); openWaitlistModal(kit.id); };
    }

    const guideBtn = document.getElementById('modal-guide-link');
    if (kit.guideUrl) {
      guideBtn.href = kit.guideUrl;
      guideBtn.innerHTML = 'Technical Article 📖';
      guideBtn.style.display = 'inline-flex';
      guideBtn.style.opacity = '1';
      guideBtn.style.cursor = 'pointer';
      guideBtn.style.borderStyle = 'solid';
      guideBtn.onclick = null;
    } else {
      guideBtn.href = '#';
      guideBtn.innerHTML = 'Technical article coming soon';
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
      language: 'en'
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
