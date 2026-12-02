/**
 * Lector Arcade — Catálogo de Ilustraciones Vectoriales SVG Inline (apps/reading/illustrations.js)
 * Provee gráficos SVG vectoriales nítidos y optimizados para conceptos léxicos que sufren
 * de semantic mismatches (ej. MESA con silla 🪑) o emojis Unicode >= 12.0 con riesgo de glifos vacíos (tofu □).
 * Invariante: INV-READ-13 (Compatibilidad Visual Universal e Ilustraciones SVG Inline).
 */
(function (root, factory) {
  var instance = factory();
  if (typeof module === 'object' && module.exports) {
    module.exports = instance;
  }
  if (typeof window !== 'undefined') {
    window.ReadingIllustrations = instance;
  }
  if (typeof globalThis !== 'undefined') {
    globalThis.ReadingIllustrations = instance;
  }
  if (root) {
    root.ReadingIllustrations = instance;
  }
})(typeof self !== 'undefined' ? self : (typeof window !== 'undefined' ? window : this), function () {
  'use strict';

  var SVGS = {
    // 1. MESA: Mesa de madera de 4 patas vista en perspectiva isométrica frontal
    MESA: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Mesa">' +
      '<defs>' +
        '<linearGradient id="tbl-top" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#F59E0B"/>' +
          '<stop offset="100%" stop-color="#D97706"/>' +
        '</linearGradient>' +
        '<linearGradient id="tbl-side" x1="0%" y1="0%" x2="0%" y2="100%">' +
          '<stop offset="0%" stop-color="#B45309"/>' +
          '<stop offset="100%" stop-color="#78350F"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra proyectada en el suelo
      '<ellipse cx="60" cy="104" rx="46" ry="8" fill="#000000" opacity="0.18"/>' +
      // Patas traseras
      '<rect x="26" y="58" width="10" height="38" rx="3" fill="#92400E"/>' +
      '<rect x="84" y="58" width="10" height="38" rx="3" fill="#92400E"/>' +
      // Patas delanteras
      '<rect x="18" y="66" width="11" height="36" rx="3" fill="url(#tbl-side)"/>' +
      '<rect x="91" y="66" width="11" height="36" rx="3" fill="url(#tbl-side)"/>' +
      // Faldón de la mesa
      '<polygon points="18,62 102,62 98,68 22,68" fill="#78350F"/>' +
      // Tablero superior
      '<polygon points="12,58 108,58 98,42 22,42" fill="url(#tbl-top)"/>' +
      // Borde frontal biselado
      '<polygon points="12,58 108,58 108,63 12,63" fill="url(#tbl-side)"/>' +
      // Vetas de madera sutiles
      '<path d="M30 48 Q 60 45 90 48" stroke="#FDE68A" stroke-width="1.5" stroke-linecap="round" fill="none" opacity="0.4"/>' +
      '<path d="M26 53 Q 60 50 94 53" stroke="#FDE68A" stroke-width="1.5" stroke-linecap="round" fill="none" opacity="0.3"/>' +
    '</svg>',

    // 2. NIDO: Nido de ramitas tejidas con 3 huevecillos celestes
    NIDO: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Nido">' +
      '<defs>' +
        '<linearGradient id="egg-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#BAE6FD"/>' +
          '<stop offset="100%" stop-color="#38BDF8"/>' +
        '</linearGradient>' +
        '<linearGradient id="nest-grad" x1="0%" y1="0%" x2="0%" y2="100%">' +
          '<stop offset="0%" stop-color="#92400E"/>' +
          '<stop offset="100%" stop-color="#451A03"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="100" rx="44" ry="10" fill="#000000" opacity="0.2"/>' +
      // Huevos celestes
      '<ellipse cx="46" cy="56" rx="12" ry="16" transform="rotate(-15 46 56)" fill="url(#egg-grad)"/>' +
      '<ellipse cx="74" cy="56" rx="12" ry="16" transform="rotate(15 74 56)" fill="url(#egg-grad)"/>' +
      '<ellipse cx="60" cy="51" rx="13" ry="17" fill="url(#egg-grad)"/>' +
      // Motas de los huevos
      '<circle cx="58" cy="48" r="1.5" fill="#0284C7" opacity="0.6"/>' +
      '<circle cx="64" cy="54" r="1.5" fill="#0284C7" opacity="0.6"/>' +
      '<circle cx="45" cy="55" r="1.2" fill="#0284C7" opacity="0.6"/>' +
      '<circle cx="75" cy="58" r="1.2" fill="#0284C7" opacity="0.6"/>' +
      // Cuenco del nido
      '<path d="M14 62 C 16 98, 104 98, 106 62 C 86 70, 34 70, 14 62 Z" fill="url(#nest-grad)"/>' +
      // Ramitas entrelazadas superpuestas
      '<path d="M12 60 Q 60 76 108 60" stroke="#B45309" stroke-width="4" stroke-linecap="round" fill="none"/>' +
      '<path d="M18 68 Q 60 88 102 68" stroke="#78350F" stroke-width="4.5" stroke-linecap="round" fill="none"/>' +
      '<path d="M22 76 Q 60 96 98 76" stroke="#B45309" stroke-width="4" stroke-linecap="round" fill="none"/>' +
      '<path d="M30 84 Q 60 100 90 84" stroke="#451A03" stroke-width="3.5" stroke-linecap="round" fill="none"/>' +
      '<path d="M10 66 L 36 78 M 84 78 L 110 66 M 40 86 L 80 84" stroke="#D97706" stroke-width="2.5" stroke-linecap="round"/>' +
    '</svg>',

    // 3. NUDO: Cuerda gruesa dorada en nudo en ocho marinero
    NUDO: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Nudo">' +
      '<defs>' +
        '<linearGradient id="rope-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#FCD34D"/>' +
          '<stop offset="50%" stop-color="#F59E0B"/>' +
          '<stop offset="100%" stop-color="#B45309"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="102" rx="36" ry="8" fill="#000000" opacity="0.2"/>' +
      // Curvas del nudo marinero (cuerpo)
      '<path d="M 28 24 C 28 50, 92 40, 92 72 C 92 94, 60 98, 48 82 C 34 64, 86 56, 86 32 C 86 16, 54 14, 38 34 L 20 88" ' +
        'stroke="#78350F" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' +
      '<path d="M 28 24 C 28 50, 92 40, 92 72 C 92 94, 60 98, 48 82 C 34 64, 86 56, 86 32 C 86 16, 54 14, 38 34 L 20 88" ' +
        'stroke="url(#rope-grad)" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' +
      // Tramas de la cuerda
      '<path d="M 32 30 L 36 34 M 44 42 L 48 46 M 60 48 L 64 52 M 76 48 L 80 52 M 88 64 L 92 68 M 86 78 L 82 82 M 66 90 L 62 94 M 48 82 L 44 86 M 24 78 L 28 82" ' +
        'stroke="#FDE68A" stroke-width="2" stroke-linecap="round"/>' +
    '</svg>',

    // 4. IGLU: Cúpula de bloques de hielo polar con puerta abovedada
    IGLU: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Iglú">' +
      '<defs>' +
        '<linearGradient id="ice-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#FFFFFF"/>' +
          '<stop offset="50%" stop-color="#E0F2FE"/>' +
          '<stop offset="100%" stop-color="#BAE6FD"/>' +
        '</linearGradient>' +
        '<linearGradient id="ice-door" x1="0%" y1="0%" x2="0%" y2="100%">' +
          '<stop offset="0%" stop-color="#0284C7"/>' +
          '<stop offset="100%" stop-color="#075985"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="100" rx="48" ry="10" fill="#000000" opacity="0.18"/>' +
      // Cúpula principal
      '<path d="M18 96 C 18 42, 102 42, 102 96 Z" fill="url(#ice-grad)" stroke="#0284C7" stroke-width="2.5"/>' +
      // Líneas de bloques de hielo
      '<path d="M22 80 Q 60 76 98 80" stroke="#0284C7" stroke-width="2" fill="none" opacity="0.6"/>' +
      '<path d="M28 62 Q 60 58 92 62" stroke="#0284C7" stroke-width="2" fill="none" opacity="0.6"/>' +
      '<path d="M42 46 Q 60 42 78 46" stroke="#0284C7" stroke-width="2" fill="none" opacity="0.6"/>' +
      // Juntas verticales de bloques
      '<line x1="38" y1="80" x2="38" y2="96" stroke="#0284C7" stroke-width="1.8" opacity="0.6"/>' +
      '<line x1="82" y1="80" x2="82" y2="96" stroke="#0284C7" stroke-width="1.8" opacity="0.6"/>' +
      '<line x1="48" y1="62" x2="48" y2="80" stroke="#0284C7" stroke-width="1.8" opacity="0.6"/>' +
      '<line x1="72" y1="62" x2="72" y2="80" stroke="#0284C7" stroke-width="1.8" opacity="0.6"/>' +
      '<line x1="60" y1="46" x2="60" y2="62" stroke="#0284C7" stroke-width="1.8" opacity="0.6"/>' +
      // Túnel de entrada frontal
      '<path d="M44 96 C 44 76, 76 76, 76 96 Z" fill="url(#ice-door)" stroke="#0284C7" stroke-width="2.5"/>' +
      '<path d="M50 96 C 50 82, 70 82, 70 96 Z" fill="#0C4A6E"/>' +
    '</svg>',

    // 5. FOCA: Foca ártica redondeada gris con bigotes y ojos brillantes
    FOCA: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Foca">' +
      '<defs>' +
        '<linearGradient id="seal-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#CBD5E1"/>' +
          '<stop offset="60%" stop-color="#94A3B8"/>' +
          '<stop offset="100%" stop-color="#64748B"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="102" rx="46" ry="8" fill="#000000" opacity="0.2"/>' +
      // Cola trasera
      '<path d="M88 88 Q 112 80 114 70 Q 104 84 94 92 Z" fill="#64748B"/>' +
      '<path d="M92 92 Q 114 92 116 82 Q 104 90 92 96 Z" fill="#475569"/>' +
      // Cuerpo regordete
      '<path d="M22 66 C 22 36, 68 34, 76 54 C 84 72, 94 94, 78 98 C 50 102, 22 92, 22 66 Z" fill="url(#seal-grad)"/>' +
      // Aleta delantera
      '<path d="M42 86 C 46 98, 62 98, 58 86 Z" fill="#475569"/>' +
      // Ojos simpáticos
      '<circle cx="36" cy="50" r="4.5" fill="#0F172A"/>' +
      '<circle cx="35" cy="48" r="1.5" fill="#FFFFFF"/>' +
      // Hocico blanco crema
      '<ellipse cx="26" cy="62" rx="9" ry="7" fill="#F8FAFC"/>' +
      // Nariz negra
      '<path d="M23 58 L 27 58 L 25 61 Z" fill="#0F172A"/>' +
      // Bigotes nítidos
      '<line x1="14" y1="60" x2="22" y2="61" stroke="#0F172A" stroke-width="1.6" stroke-linecap="round"/>' +
      '<line x1="13" y1="64" x2="22" y2="63" stroke="#0F172A" stroke-width="1.6" stroke-linecap="round"/>' +
      '<line x1="15" y1="68" x2="23" y2="65" stroke="#0F172A" stroke-width="1.6" stroke-linecap="round"/>' +
    '</svg>',

    // 6. ÑANDÚ: Ave corredora tipo avestruz con plumaje estilizado y patas fuertes
    ÑANDÚ: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Ñandú">' +
      '<defs>' +
        '<linearGradient id="nandu-body" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#94A3B8"/>' +
          '<stop offset="100%" stop-color="#475569"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="58" cy="106" rx="36" ry="6" fill="#000000" opacity="0.2"/>' +
      // Patas fuertes zancudas
      '<line x1="48" y1="78" x2="44" y2="104" stroke="#D97706" stroke-width="4" stroke-linecap="round"/>' +
      '<line x1="44" y1="104" x2="36" y2="105" stroke="#D97706" stroke-width="3.5" stroke-linecap="round"/>' +
      '<line x1="64" y1="78" x2="68" y2="104" stroke="#D97706" stroke-width="4" stroke-linecap="round"/>' +
      '<line x1="68" y1="104" x2="76" y2="105" stroke="#D97706" stroke-width="3.5" stroke-linecap="round"/>' +
      // Cuerpo plumoso
      '<ellipse cx="56" cy="66" rx="28" ry="20" fill="url(#nandu-body)"/>' +
      '<path d="M30 68 C 22 74, 26 84, 38 82 C 28 88, 36 94, 52 86 Z" fill="#334155"/>' +
      // Cuello largo esbelto
      '<path d="M72 68 Q 86 52 84 32 L 76 33 Q 76 54 64 68 Z" fill="#64748B"/>' +
      // Cabeza
      '<circle cx="82" cy="28" r="9" fill="#64748B"/>' +
      // Ojo
      '<circle cx="84" cy="26" r="2.2" fill="#0F172A"/>' +
      '<circle cx="83.5" cy="25" r="0.8" fill="#FFFFFF"/>' +
      // Pico
      '<polygon points="90,26 104,29 90,32" fill="#F59E0B"/>' +
    '</svg>',

    // 7. RUEDA: Rueda de goma con llanta y radios nítidos
    RUEDA: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Rueda">' +
      '<defs>' +
        '<linearGradient id="tire-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#475569"/>' +
          '<stop offset="100%" stop-color="#0F172A"/>' +
        '</linearGradient>' +
        '<linearGradient id="rim-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#F1F5F9"/>' +
          '<stop offset="100%" stop-color="#94A3B8"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="106" rx="40" ry="7" fill="#000000" opacity="0.25"/>' +
      // Neumático exterior
      '<circle cx="60" cy="58" r="46" fill="url(#tire-grad)"/>' +
      '<circle cx="60" cy="58" r="38" fill="#1E293B"/>' +
      // Llanta metálica
      '<circle cx="60" cy="58" r="28" fill="url(#rim-grad)"/>' +
      '<circle cx="60" cy="58" r="14" fill="#475569"/>' +
      // Cubo central
      '<circle cx="60" cy="58" r="6" fill="#F8FAFC"/>' +
      // Radios
      '<line x1="60" y1="32" x2="60" y2="44" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>' +
      '<line x1="60" y1="72" x2="60" y2="84" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>' +
      '<line x1="34" y1="58" x2="46" y2="58" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>' +
      '<line x1="74" y1="58" x2="86" y2="58" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>' +
      '<line x1="42" y1="40" x2="50" y2="48" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>' +
      '<line x1="78" y1="40" x2="70" y2="48" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>' +
      '<line x1="42" y1="76" x2="50" y2="68" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>' +
      '<line x1="78" y1="76" x2="70" y2="68" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round"/>' +
    '</svg>',

    // 8. COMETA: Cometa en rombo dividida en 4 sectores vivos con cola de lazos
    COMETA: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Cometa">' +
      // Rombo dividido en 4 colores
      '<polygon points="56,12 88,44 56,44" fill="#EF4444"/>' +
      '<polygon points="56,12 24,44 56,44" fill="#FBBF24"/>' +
      '<polygon points="56,44 88,44 56,86" fill="#3B82F6"/>' +
      '<polygon points="56,44 24,44 56,86" fill="#10B981"/>' +
      // Varillas
      '<line x1="56" y1="12" x2="56" y2="86" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/>' +
      '<line x1="24" y1="44" x2="88" y2="44" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/>' +
      // Cola sinuosa
      '<path d="M56 86 Q 44 96 52 104 T 48 116" stroke="#94A3B8" stroke-width="2" fill="none"/>' +
      // Lazos de la cola
      '<polygon points="46,96 54,98 46,100" fill="#EC4899"/>' +
      '<polygon points="54,96 46,98 54,100" fill="#EC4899"/>' +
      '<polygon points="52,106 60,108 52,110" fill="#8B5CF6"/>' +
      '<polygon points="60,106 52,108 60,110" fill="#8B5CF6"/>' +
    '</svg>',

    // 9. YOYÓ: Yoyó circular rojo brillante con cuerda
    YOYÓ: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Yoyó">' +
      '<defs>' +
        '<linearGradient id="yoyo-body" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#F87171"/>' +
          '<stop offset="60%" stop-color="#EF4444"/>' +
          '<stop offset="100%" stop-color="#B91C1C"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="64" cy="104" rx="36" ry="8" fill="#000000" opacity="0.2"/>' +
      // Cuerda hacia arriba
      '<path d="M54 60 C 50 40, 70 24, 60 10" stroke="#FDE68A" stroke-width="3" stroke-linecap="round" fill="none"/>' +
      // Disco trasero
      '<ellipse cx="68" cy="64" rx="32" ry="32" fill="#991B1B"/>' +
      // Eje central amarillo
      '<rect x="52" y="58" width="12" height="12" rx="4" fill="#F59E0B"/>' +
      // Disco delantero
      '<ellipse cx="58" cy="64" rx="32" ry="32" fill="url(#yoyo-body)"/>' +
      // Centro decorativo
      '<circle cx="58" cy="64" r="14" fill="#FEF08A"/>' +
      '<circle cx="58" cy="64" r="8" fill="#EF4444"/>' +
      // Brillo
      '<path d="M42 46 Q 58 38 74 46" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" fill="none" opacity="0.6"/>' +
    '</svg>',

    // 10. POZO: Brocal de piedra con tejadillo y cubo
    POZO: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Pozo">' +
      '<defs>' +
        '<linearGradient id="roof-grad" x1="0%" y1="0%" x2="0%" y2="100%">' +
          '<stop offset="0%" stop-color="#EF4444"/>' +
          '<stop offset="100%" stop-color="#B91C1C"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="106" rx="46" ry="8" fill="#000000" opacity="0.2"/>' +
      // Postes de madera
      '<rect x="24" y="38" width="8" height="48" rx="2" fill="#78350F"/>' +
      '<rect x="88" y="38" width="8" height="48" rx="2" fill="#78350F"/>' +
      '<rect x="24" y="44" width="72" height="6" rx="2" fill="#92400E"/>' +
      // Polea y cuerda con cubo
      '<circle cx="60" cy="47" r="6" fill="#475569"/>' +
      '<line x1="60" y1="52" x2="60" y2="68" stroke="#FDE68A" stroke-width="2"/>' +
      // Cubito colgando
      '<polygon points="54,68 66,68 64,78 56,78" fill="#0284C7"/>' +
      // Tejadillo a dos aguas
      '<polygon points="14,40 60,16 106,40 98,42 60,22 22,42" fill="url(#roof-grad)"/>' +
      // Brocal de piedra
      '<path d="M20 78 C 20 70, 100 70, 100 78 L 96 102 C 96 108, 24 108, 24 102 Z" fill="#64748B"/>' +
      // Boca del pozo oscura
      '<ellipse cx="60" cy="78" rx="38" ry="7" fill="#1E293B"/>' +
      // Líneas de bloques de piedra
      '<path d="M22 88 Q 60 94 98 88" stroke="#475569" stroke-width="2" fill="none"/>' +
      '<path d="M23 96 Q 60 102 97 96" stroke="#475569" stroke-width="2" fill="none"/>' +
    '</svg>',

    // 11. CUBO: Cubo / balde azul con asa metálica
    CUBO: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Cubo">' +
      '<defs>' +
        '<linearGradient id="bucket-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#38BDF8"/>' +
          '<stop offset="100%" stop-color="#0284C7"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="104" rx="36" ry="8" fill="#000000" opacity="0.2"/>' +
      // Asa de alambre levantada
      '<path d="M28 50 C 28 20, 92 20, 92 50" stroke="#94A3B8" stroke-width="4" stroke-linecap="round" fill="none"/>' +
      // Cuerpo del cubo
      '<polygon points="26,50 94,50 82,100 38,100" fill="url(#bucket-grad)"/>' +
      // Boca superior
      '<ellipse cx="60" cy="50" rx="34" ry="8" fill="#7DD3FC"/>' +
      '<ellipse cx="60" cy="50" rx="30" ry="6" fill="#0284C7"/>' +
      // Remaches del asa
      '<circle cx="28" cy="52" r="3.5" fill="#475569"/>' +
      '<circle cx="92" cy="52" r="3.5" fill="#475569"/>' +
      // Brillo frontal
      '<path d="M38 58 L 44 94" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.4"/>' +
    '</svg>',

    // 12. TRONCO: Sección cortada de madera con anillos
    TRONCO: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Tronco">' +
      '<defs>' +
        '<linearGradient id="bark-grad" x1="0%" y1="0%" x2="0%" y2="100%">' +
          '<stop offset="0%" stop-color="#78350F"/>' +
          '<stop offset="100%" stop-color="#451A03"/>' +
        '</linearGradient>' +
        '<linearGradient id="wood-top" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#FEF08A"/>' +
          '<stop offset="100%" stop-color="#F59E0B"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="104" rx="44" ry="8" fill="#000000" opacity="0.2"/>' +
      // Cuerpo de corteza
      '<path d="M20 54 L 20 92 C 20 104, 100 104, 100 92 L 100 54 Z" fill="url(#bark-grad)"/>' +
      // Tapa superior elíptica
      '<ellipse cx="60" cy="54" rx="40" ry="16" fill="url(#wood-top)" stroke="#78350F" stroke-width="3"/>' +
      // Anillos de crecimiento concéntricos
      '<ellipse cx="60" cy="54" rx="28" ry="10" stroke="#B45309" stroke-width="2" fill="none"/>' +
      '<ellipse cx="60" cy="54" rx="16" ry="6" stroke="#B45309" stroke-width="2" fill="none"/>' +
      '<circle cx="60" cy="54" r="3" fill="#78350F"/>' +
      // Ranuras de la corteza
      '<line x1="36" y1="68" x2="36" y2="96" stroke="#451A03" stroke-width="2.5" stroke-linecap="round"/>' +
      '<line x1="60" y1="72" x2="60" y2="100" stroke="#451A03" stroke-width="2.5" stroke-linecap="round"/>' +
      '<line x1="84" y1="68" x2="84" y2="96" stroke="#451A03" stroke-width="2.5" stroke-linecap="round"/>' +
      // Pequeño brote verde
      '<path d="M96 50 Q 110 44 108 34 Q 98 40 96 50 Z" fill="#22C55E"/>' +
    '</svg>',

    // 13. PIEDRA: Roca sólida poligonal con sombras
    PIEDRA: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Piedra">' +
      // Sombra
      '<ellipse cx="60" cy="102" rx="44" ry="8" fill="#000000" opacity="0.2"/>' +
      // Cara iluminada
      '<polygon points="34,42 66,28 88,48 58,62" fill="#94A3B8"/>' +
      // Cara frontal
      '<polygon points="34,42 58,62 50,96 18,84" fill="#64748B"/>' +
      // Cara derecha
      '<polygon points="66,28 104,58 92,94 50,96 58,62 88,48" fill="#475569"/>' +
      // Borde de sombra
      '<polygon points="50,96 92,94 102,96 18,96" fill="#334155" opacity="0.6"/>' +
      // Aristas destacadas
      '<line x1="34" y1="42" x2="58" y2="62" stroke="#CBD5E1" stroke-width="2"/>' +
      '<line x1="66" y1="28" x2="58" y2="62" stroke="#CBD5E1" stroke-width="2"/>' +
      '<line x1="58" y1="62" x2="50" y2="96" stroke="#334155" stroke-width="2"/>' +
    '</svg>',

    // 14. SAPO: Sapo verde simpático con ojos saltones dorados
    SAPO: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Sapo">' +
      '<defs>' +
        '<linearGradient id="toad-grad" x1="0%" y1="0%" x2="100%" y2="100%">' +
          '<stop offset="0%" stop-color="#4ADE80"/>' +
          '<stop offset="60%" stop-color="#22C55E"/>' +
          '<stop offset="100%" stop-color="#15803D"/>' +
        '</linearGradient>' +
      '</defs>' +
      // Sombra
      '<ellipse cx="60" cy="102" rx="42" ry="8" fill="#000000" opacity="0.2"/>' +
      // Patas traseras flexionadas
      '<ellipse cx="26" cy="84" rx="14" ry="10" fill="#15803D"/>' +
      '<ellipse cx="94" cy="84" rx="14" ry="10" fill="#15803D"/>' +
      // Patas delanteras
      '<rect x="40" y="80" width="8" height="20" rx="4" fill="#16A34A"/>' +
      '<rect x="72" y="80" width="8" height="20" rx="4" fill="#16A34A"/>' +
      // Cuerpo regordete
      '<ellipse cx="60" cy="74" rx="32" ry="24" fill="url(#toad-grad)"/>' +
      // Barriga clara
      '<ellipse cx="60" cy="80" rx="20" ry="14" fill="#BBF7D0"/>' +
      // Ojos saltones
      '<circle cx="42" cy="46" r="13" fill="#22C55E"/>' +
      '<circle cx="42" cy="46" r="9" fill="#FACC15"/>' +
      '<ellipse cx="42" cy="46" rx="4" ry="7" fill="#0F172A"/>' +
      '<circle cx="40" cy="43" r="2" fill="#FFFFFF"/>' +
      '<circle cx="78" cy="46" r="13" fill="#22C55E"/>' +
      '<circle cx="78" cy="46" r="9" fill="#FACC15"/>' +
      '<ellipse cx="78" cy="46" rx="4" ry="7" fill="#0F172A"/>' +
      '<circle cx="76" cy="43" r="2" fill="#FFFFFF"/>' +
      // Sonrisa ancha
      '<path d="M44 68 Q 60 78 76 68" stroke="#14532D" stroke-width="3" stroke-linecap="round" fill="none"/>' +
      // Manchas decorativas
      '<circle cx="34" cy="74" r="3" fill="#15803D"/>' +
      '<circle cx="86" cy="74" r="3" fill="#15803D"/>' +
      '<circle cx="60" cy="62" r="2.5" fill="#15803D"/>' +
    '</svg>',

    // 15. PARACAÍDAS: Paracaídas abierto con saltador
    PARACAÍDAS: '<svg viewBox="0 0 120 120" class="reading-svg-icon" role="img" aria-label="Paracaídas">' +
      // Cúpula en 3 franjas de colores
      '<path d="M16 52 C 16 18, 45 18, 45 52 Z" fill="#EF4444"/>' +
      '<path d="M45 52 C 45 18, 75 18, 75 52 Z" fill="#F8FAFC"/>' +
      '<path d="M75 52 C 75 18, 104 18, 104 52 Z" fill="#3B82F6"/>' +
      '<path d="M16 52 C 16 22, 104 22, 104 52 Q 60 56 16 52 Z" stroke="#1E293B" stroke-width="2" fill="none"/>' +
      // Cuerdas convergiendo hacia el saltador
      '<line x1="18" y1="52" x2="60" y2="94" stroke="#94A3B8" stroke-width="1.8"/>' +
      '<line x1="45" y1="52" x2="60" y2="94" stroke="#94A3B8" stroke-width="1.8"/>' +
      '<line x1="75" y1="52" x2="60" y2="94" stroke="#94A3B8" stroke-width="1.8"/>' +
      '<line x1="102" y1="52" x2="60" y2="94" stroke="#94A3B8" stroke-width="1.8"/>' +
      // Saltador estilizado
      '<circle cx="60" cy="94" r="4" fill="#F59E0B"/>' +
      '<rect x="56" y="98" width="8" height="12" rx="3" fill="#3B82F6"/>' +
      '<line x1="58" y1="110" x2="56" y2="118" stroke="#1E293B" stroke-width="2.5" stroke-linecap="round"/>' +
      '<line x1="62" y1="110" x2="64" y2="118" stroke="#1E293B" stroke-width="2.5" stroke-linecap="round"/>' +
    '</svg>'
  };

  // Alias y normalización de claves
  var KEY_MAP = {
    'mesa': 'MESA',
    'table': 'MESA',
    'nido': 'NIDO',
    'nest': 'NIDO',
    'nudo': 'NUDO',
    'knot': 'NUDO',
    'iglu': 'IGLU',
    'iglú': 'IGLU',
    'igloo': 'IGLU',
    'foca': 'FOCA',
    'seal': 'FOCA',
    'ñandú': 'ÑANDÚ',
    'ñandu': 'ÑANDÚ',
    'nandu': 'ÑANDÚ',
    'rhea': 'ÑANDÚ',
    'rueda': 'RUEDA',
    'wheel': 'RUEDA',
    'cometa': 'COMETA',
    'kite': 'COMETA',
    'yoyó': 'YOYÓ',
    'yoyo': 'YOYÓ',
    'pozo': 'POZO',
    'well': 'POZO',
    'cubo': 'CUBO',
    'bucket': 'CUBO',
    'tronco': 'TRONCO',
    'log': 'TRONCO',
    'piedra': 'PIEDRA',
    'rock': 'PIEDRA',
    'stone': 'PIEDRA',
    'sapo': 'SAPO',
    'toad': 'SAPO',
    'paracaídas': 'PARACAÍDAS',
    'paracaidas': 'PARACAÍDAS',
    'parachute': 'PARACAÍDAS'
  };

  function normalizeKey(str) {
    if (!str || typeof str !== 'string') return '';
    return str.trim().toLowerCase().replace(/^svg:/, '');
  }

  function getSvg(keyOrWord) {
    var raw = normalizeKey(keyOrWord);
    var canonical = KEY_MAP[raw] || KEY_MAP[raw.toUpperCase()] || (SVGS[raw.toUpperCase()] ? raw.toUpperCase() : null);
    if (canonical && SVGS[canonical]) {
      return SVGS[canonical];
    }
    return null;
  }

  function hasSvg(keyOrWord) {
    return !!getSvg(keyOrWord);
  }

  function escapeHtml(str) {
    if (!str && str !== 0) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  function renderVisual(emojiOrToken, wordHint) {
    var val = emojiOrToken || '';
    // 1. Probar por token explícito si empieza por 'svg:' o coincide con una clave
    var svg = getSvg(val);
    if (!svg && wordHint) {
      // 2. Probar por palabra de referencia (ej. word === 'MESA' o 'NUDO')
      svg = getSvg(wordHint);
    }
    if (svg) {
      return svg;
    }
    // 3. Fallback a emoji estándar encapsulado con escape HTML estricto (INV-READ-5)
    return '<span class="reading-emoji-char">' + escapeHtml(val) + '</span>';
  }

  return {
    SVGS: SVGS,
    KEY_MAP: KEY_MAP,
    getSvg: getSvg,
    hasSvg: hasSvg,
    renderVisual: renderVisual
  };
});
