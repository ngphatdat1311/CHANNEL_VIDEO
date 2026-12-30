/**
 * geo_map_v12.js — V12.0 Real Geographic Map Engine (D3-Geo + Natural Earth 50m TopoJSON · 100% Offline)
 * Designed for LS (Archival Investigation), TN (Documentary News), and KH (Geography/Weather).
 * Requires vendor scripts loaded before this file:
 *   d3-array.min.js, d3-geo.min.js, topojson-client.min.js, world_50m_bundle.js
 */
(function (global) {
  'use strict';

  const VN_ISO_NUM = '704'; // ISO 3166-1 numeric code for Vietnam in Natural Earth world-atlas

  const VN_COORDS = {
    hanoi: [105.8342, 21.0278],
    ha_long: [107.0843, 20.9599],
    sapa: [103.8438, 22.3364],
    hue: [107.5909, 16.4637],
    da_nang: [108.2022, 16.0544],
    cu_lao_cham: [108.5110, 15.9570],
    hoi_an: [108.3380, 15.8801],
    nha_trang: [109.1967, 12.2388],
    ho_chi_minh: [106.6297, 10.8231],
    an_giang: [105.1259, 10.5216],
    phu_quoc: [103.9840, 10.2899],
    hoang_sa: [111.6100, 16.5300],
    truong_sa: [114.2500, 9.9000],
  };

  const MAP_THEMES = {
    LS: {
      ocean: '#DCE6E8',
      oceanGrid: 'rgba(65, 88, 98, 0.14)',
      land: '#EFE7D6',
      landStroke: '#8C7A5B',
      highlightLand: '#E3B778',
      highlightStroke: '#7C2D12',
      route: '#B91C1C',
      pin: '#B91C1C',
      ink: '#2B2118',
      labelBg: 'rgba(250, 245, 234, 0.92)',
    },
    TN: {
      ocean: '#DDE7F0',
      oceanGrid: 'rgba(30, 58, 95, 0.12)',
      land: '#F1F5F9',
      landStroke: '#94A3B8',
      highlightLand: '#FCA5A5',
      highlightStroke: '#991B1B',
      route: '#DC2626',
      pin: '#DC2626',
      ink: '#0F172A',
      labelBg: 'rgba(255, 255, 255, 0.94)',
    },
    KH: {
      ocean: '#D9EAF4',
      oceanGrid: 'rgba(15, 76, 129, 0.12)',
      land: '#F4F1EA',
      landStroke: '#94A3B8',
      highlightLand: '#93C5FD',
      highlightStroke: '#0F4C81',
      route: '#D97706',
      pin: '#DC2626',
      ink: '#1E293B',
      labelBg: 'rgba(255, 255, 255, 0.92)',
    },
  };

  let cachedFeatures = null;
  function getWorldFeatures() {
    if (cachedFeatures) return cachedFeatures;
    if (!global.__WORLD_50M_TOPO__ || !global.topojson) {
      throw new Error('geo_map_v12.js requires topojson-client.min.js and world_50m_bundle.js loaded first.');
    }
    cachedFeatures = global.topojson.feature(
      global.__WORLD_50M_TOPO__,
      global.__WORLD_50M_TOPO__.objects.countries
    ).features;
    return cachedFeatures;
  }

  /**
   * Draw an authentic Johnny Harris / Vox-grade geographic map onto Canvas 2D.
   * @param {CanvasRenderingContext2D} ctx
   * @param {number} x - viewport top-left X
   * @param {number} y - viewport top-left Y
   * @param {number} w - viewport width
   * @param {number} h - viewport height
   * @param {object} opts
   *   - channel: 'LS' | 'TN' | 'KH'
   *   - center: [lon, lat] (default [107.2, 16.0] Vietnam)
   *   - scale: Mercator scale (default 2100)
   *   - highlightIds: array of ISO numeric strings (default ['704'] Vietnam)
   *   - routes: [{ from: [lon,lat], to: [lon,lat], progress: 0..1, color, dashed: true, curve: 0.18 }]
   *   - pins: [{ coord: [lon,lat], label: 'Cù Lao Chàm', pulse: 0..1, color }]
   *   - showCompass: boolean
   *   - title: optional editorial map header
   */
  function drawRealGeoMap(ctx, x, y, w, h, opts = {}) {
    const ch = String(opts.channel || 'LS').toUpperCase();
    const theme = Object.assign({}, MAP_THEMES[ch] || MAP_THEMES.LS, opts.theme || {});
    const center = opts.center || [107.4, 16.2];
    const scale = opts.scale || Math.min(w, h) * 3.1;
    const highlightSet = new Set((opts.highlightIds || [VN_ISO_NUM]).map(String));

    const projection = global.d3.geoMercator()
      .center(center)
      .scale(scale)
      .translate([x + w * 0.5, y + h * 0.52]);

    const pathGen = global.d3.geoPath(projection, ctx);
    const features = getWorldFeatures();

    ctx.save();
    // Clip to map viewport with subtle rounded editorial frame
    ctx.beginPath();
    const rad = opts.radius != null ? opts.radius : 18;
    if (ctx.roundRect && rad > 0) ctx.roundRect(x, y, w, h, rad);
    else ctx.rect(x, y, w, h);
    ctx.clip();

    // 1. Ocean fill + gentle cartographic vignette
    ctx.fillStyle = theme.ocean;
    ctx.fillRect(x, y, w, h);

    // 2. Graticule (lat/lon lines)
    const graticule = global.d3.geoGraticule().step([5, 5]);
    ctx.beginPath();
    pathGen(graticule());
    ctx.strokeStyle = theme.oceanGrid;
    ctx.lineWidth = 1.0;
    ctx.stroke();

    // 3. Draw countries with soft terrain drop shadow
    ctx.save();
    ctx.shadowColor = 'rgba(30, 41, 59, 0.14)';
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 3;
    for (const f of features) {
      const isHi = highlightSet.has(String(f.id));
      ctx.beginPath();
      pathGen(f);
      ctx.fillStyle = isHi ? theme.highlightLand : theme.land;
      ctx.fill();
    }
    ctx.restore();

    // 4. Crisp coastlines & country borders
    for (const f of features) {
      const isHi = highlightSet.has(String(f.id));
      ctx.beginPath();
      pathGen(f);
      ctx.strokeStyle = isHi ? theme.highlightStroke : theme.landStroke;
      ctx.lineWidth = isHi ? 2.2 : 1.0;
      ctx.stroke();
    }

    // 5. Animated curved routes (sea trade routes, storm paths, supply chains)
    for (const rt of (opts.routes || [])) {
      const p0 = projection(rt.from);
      const p1 = projection(rt.to);
      if (!p0 || !p1) continue;
      const prog = Math.max(0, Math.min(1, rt.progress != null ? rt.progress : 1));
      if (prog <= 0.01) continue;
      const mx = (p0[0] + p1[0]) / 2;
      const my = (p0[1] + p1[1]) / 2;
      const dx = p1[0] - p0[0];
      const dy = p1[1] - p0[1];
      const bend = rt.curve != null ? rt.curve : 0.20;
      const cx = mx - dy * bend;
      const cy = my + dx * bend;

      const steps = 40;
      const maxStep = Math.max(1, Math.round(steps * prog));
      ctx.save();
      ctx.beginPath();
      for (let s = 0; s <= maxStep; s++) {
        const u = s / steps;
        const px = (1 - u) * (1 - u) * p0[0] + 2 * (1 - u) * u * cx + u * u * p1[0];
        const py = (1 - u) * (1 - u) * p0[1] + 2 * (1 - u) * u * cy + u * u * p1[1];
        if (s === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = rt.color || theme.route;
      ctx.lineWidth = rt.width || 4.0;
      ctx.lineCap = 'round';
      if (rt.dashed !== false) ctx.setLineDash([10, 8]);
      ctx.stroke();
      ctx.restore();
    }

    // 6. Map pins with pulsing ring & clean editorial labels
    for (const pin of (opts.pins || [])) {
      const pt = projection(pin.coord);
      if (!pt) continue;
      const px = pt[0], py = pt[1];
      const pCol = pin.color || theme.pin;
      const pulse = pin.pulse != null ? pin.pulse : 0.4;

      // Pulse ring
      ctx.save();
      ctx.beginPath();
      ctx.arc(px, py, 9 + pulse * 18, 0, Math.PI * 2);
      ctx.strokeStyle = pCol;
      ctx.globalAlpha = Math.max(0, 0.55 * (1 - pulse));
      ctx.lineWidth = 2.5;
      ctx.stroke();
      ctx.restore();

      // Solid pin core
      ctx.save();
      ctx.beginPath();
      ctx.arc(px, py, 7, 0, Math.PI * 2);
      ctx.fillStyle = pCol;
      ctx.fill();
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = '#FFFFFF';
      ctx.stroke();

      if (pin.label) {
        ctx.font = '700 20px BeVietnamPro, sans-serif';
        const tw = ctx.measureText(pin.label).width;
        const lx = px + (pin.align === 'left' ? -(tw + 26) : 14);
        const ly = py - 15;
        ctx.fillStyle = theme.labelBg;
        ctx.beginPath();
        if (ctx.roundRect) ctx.roundRect(lx - 8, ly - 14, tw + 16, 28, 7);
        else ctx.rect(lx - 8, ly - 14, tw + 16, 28);
        ctx.fill();
        ctx.fillStyle = theme.ink;
        ctx.textBaseline = 'middle';
        ctx.textAlign = 'left';
        ctx.fillText(pin.label, lx, ly);
      }
      ctx.restore();
    }

    // 7. Minimal cartographic compass rose (optional)
    if (opts.showCompass !== false) {
      const rx = x + w - 44, ry = y + h - 44;
      ctx.save();
      ctx.translate(rx, ry);
      ctx.strokeStyle = theme.ink;
      ctx.globalAlpha = 0.45;
      ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.arc(0, 0, 20, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(0, -16); ctx.lineTo(5, 0); ctx.lineTo(0, 16); ctx.lineTo(-5, 0); ctx.closePath();
      ctx.fillStyle = theme.pin; ctx.fill();
      ctx.font = '700 11px BeVietnamPro, sans-serif';
      ctx.fillStyle = theme.ink; ctx.textAlign = 'center';
      ctx.fillText('N', 0, -23);
      ctx.restore();
    }

    // Subtle crisp frame border
    ctx.strokeStyle = 'rgba(30, 41, 59, 0.18)';
    ctx.lineWidth = 2;
    if (ctx.roundRect && rad > 0) { ctx.beginPath(); ctx.roundRect(x + 1, y + 1, w - 2, h - 2, rad); ctx.stroke(); }
    else ctx.strokeRect(x + 1, y + 1, w - 2, h - 2);

    ctx.restore();
    return { projection };
  }

  global.GeoMapV12 = {
    VERSION: '12.0',
    VN_COORDS,
    MAP_THEMES,
    drawRealGeoMap,
  };
})(typeof window !== 'undefined' ? window : globalThis);
