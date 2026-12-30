/**
 * sdk_channels_v12.js — V12.0 4 Strictly Separated Channel Component SDKs
 * Enforces V12 Law #1 (YPP Swap-Test Proof — ZERO cross-channel component mixing!):
 *   1. SCIENCE_TECH   (KH, LK, TT): drawThermalFlowTube, drawAlgorithmStepGraph, drawCutawayCalloutLeader
 *   2. ARCHIVAL_DOC   (LS, TN)    : drawPaperHighlighterClip, drawWaxSealStamp, drawArchivalTimeline (+ GeoMapV12)
 *   3. SUNLIT_EDIT    (MB, SA)    : drawFabricTapeMeasure, drawKinfolkSoftMeter, drawPoeticQuoteCard (0 industrial gauges!)
 *   4. EXPLAINER_SAT  (SH, TC, QL): drawRollingOdometer, drawTornReceiptCard, drawOfficeSubtextBubble, drawBioMicroscopeLens
 */
(function (global) {
  'use strict';

  const FAMILY_MAP = {
    KH: 'SCIENCE_TECH', LK: 'SCIENCE_TECH', TT: 'SCIENCE_TECH',
    LS: 'ARCHIVAL_DOC', TN: 'ARCHIVAL_DOC',
    MB: 'SUNLIT_EDIT', SA: 'SUNLIT_EDIT',
    SH: 'EXPLAINER_SAT', TC: 'EXPLAINER_SAT', QL: 'EXPLAINER_SAT',
  };

  function assertFamily(channel, expectedFamily, fnName) {
    if (!channel) return;
    const ch = String(channel).toUpperCase();
    const fam = FAMILY_MAP[ch];
    if (fam && fam !== expectedFamily) {
      throw new Error(
        `[V12 SDK BOUNDARY VIOLATION] Channel '${ch}' (${fam}) CANNOT call '${fnName}' belonging to '${expectedFamily}'! Use your own channel family SDK.`
      );
    }
  }

  const FONT = "'BeVietnamPro', 'DejaVu Sans', sans-serif";
  const HAND = "'PatrickHand', 'Pangolin', cursive";

  // =========================================================================
  // FAMILY 1 · SCIENCE & TECH (KH · LK · TT)
  // =========================================================================
  function drawThermalFlowTube(ctx, x, y, w, h, tSec, opts = {}) {
    assertFamily(opts.channel, 'SCIENCE_TECH', 'drawThermalFlowTube');
    const dir = opts.direction === 'left' ? -1 : 1;
    const speed = opts.speed || 130;
    const hot = opts.hot !== false;
    ctx.save();
    // Brushed metallic outer pipe casing
    const metal = ctx.createLinearGradient(x, y, x, y + h);
    metal.addColorStop(0, '#94A3B8');
    metal.addColorStop(0.22, '#E2E8F0');
    metal.addColorStop(0.55, '#64748B');
    metal.addColorStop(1, '#334155');
    ctx.fillStyle = metal;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, h, h * 0.22);
    else ctx.rect(x, y, w, h);
    ctx.fill();

    // Inner glass cutaway channel
    const pad = Math.max(6, h * 0.16);
    const ix = x + 4, iy = y + pad, iw = w - 8, ih = h - pad * 2;
    const inner = ctx.createLinearGradient(ix, iy, ix + iw, iy);
    if (hot) {
      inner.addColorStop(0, '#DBEAFE');
      inner.addColorStop(0.5, '#FDE68A');
      inner.addColorStop(1, '#F97316');
    } else {
      inner.addColorStop(0, '#E0F2FE');
      inner.addColorStop(1, '#0284C7');
    }
    ctx.fillStyle = inner;
    ctx.fillRect(ix, iy, iw, ih);

    // Non-correlated physical flow particles
    const count = opts.particles || 26;
    ctx.save();
    ctx.beginPath(); ctx.rect(ix, iy, iw, ih); ctx.clip();
    for (let i = 0; i < count; i++) {
      const seed = (i * 0.271828) % 1;
      const lane = ((i * 0.618033) % 1);
      const u = ((seed + (tSec * speed * dir) / Math.max(100, iw)) % 1 + 1) % 1;
      const px = ix + u * iw;
      const py = iy + 6 + lane * Math.max(4, ih - 12);
      const r = 3.5 + (i % 3) * 1.4;
      ctx.fillStyle = hot ? `rgba(185, 28, 28, ${0.45 + 0.45 * u})` : `rgba(255, 255, 255, 0.72)`;
      ctx.beginPath(); ctx.ellipse(px, py, r * 1.9, r * 0.75, 0, 0, Math.PI * 2); ctx.fill();
    }
    // Glass specular streak
    ctx.fillStyle = 'rgba(255,255,255,0.34)';
    ctx.fillRect(ix, iy + 2, iw, Math.max(3, ih * 0.16));
    ctx.restore();

    // Machined bolted flanges on both ends
    for (const fx of [x - 6, x + w - 10]) {
      ctx.fillStyle = '#475569';
      ctx.fillRect(fx, y - 6, 16, h + 12);
      ctx.fillStyle = '#CBD5E1';
      ctx.beginPath(); ctx.arc(fx + 8, y + 4, 3.2, 0, Math.PI * 2); ctx.fill();
      ctx.beginPath(); ctx.arc(fx + 8, y + h - 4, 3.2, 0, Math.PI * 2); ctx.fill();
    }
    if (opts.label) {
      ctx.font = `700 20px ${FONT}`;
      ctx.fillStyle = '#0F172A';
      ctx.textAlign = 'center';
      ctx.fillText(opts.label, x + w / 2, y - 14);
    }
    ctx.restore();
  }

  function drawAlgorithmStepGraph(ctx, x, y, w, h, activeIdx, opts = {}) {
    assertFamily(opts.channel, 'SCIENCE_TECH', 'drawAlgorithmStepGraph');
    const nodes = opts.nodes || ['Input', 'Filter', 'Score', 'Rank'];
    ctx.save();
    const step = w / Math.max(1, nodes.length);
    const cy = y + h * 0.54;
    const pillW = Math.min(152, step * 0.72);
    const pillH = 54;
    for (let i = 0; i < nodes.length - 1; i++) {
      const x1 = x + step * (i + 0.5) + pillW / 2 + 2;
      const x2 = x + step * (i + 1.5) - pillW / 2 - 2;
      const done = i < activeIdx;
      ctx.strokeStyle = done ? '#0F766E' : '#CBD5E1';
      ctx.lineWidth = done ? 4 : 2.5;
      ctx.beginPath(); ctx.moveTo(x1, cy); ctx.lineTo(x2, cy); ctx.stroke();
    }
    nodes.forEach((lbl, i) => {
      const cx = x + step * (i + 0.5);
      const isCur = i === activeIdx;
      const isDone = i < activeIdx;
      const pw = isCur ? pillW + 8 : pillW;
      const ph = isCur ? pillH + 6 : pillH;
      ctx.beginPath();
      if (ctx.roundRect) ctx.roundRect(cx - pw / 2, cy - ph / 2, pw, ph, ph / 2);
      else ctx.rect(cx - pw / 2, cy - ph / 2, pw, ph);
      ctx.fillStyle = isCur ? '#0F766E' : (isDone ? '#CCFBF1' : '#F8FAFC');
      ctx.fill();
      ctx.lineWidth = 3;
      ctx.strokeStyle = isCur || isDone ? '#0F766E' : '#94A3B8';
      ctx.stroke();
      ctx.font = `700 ${isCur ? 19 : 17}px ${FONT}`;
      ctx.fillStyle = isCur ? '#FFFFFF' : '#0F172A';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(String(lbl), cx, cy + 1, pw - 22);
    });
    ctx.restore();
  }

  function drawCutawayCalloutLeader(ctx, targetX, targetY, labelX, labelY, title, subtitle, opts = {}) {
    assertFamily(opts.channel, 'SCIENCE_TECH', 'drawCutawayCalloutLeader');
    const prog = Math.max(0, Math.min(1, opts.progress != null ? opts.progress : 1));
    const accent = opts.color || '#0F4C81';
    const alignRight = labelX >= targetX;
    const elbowX = targetX + (labelX - targetX) * 0.45;
    ctx.save();
    // Target anchor ring
    ctx.beginPath();
    ctx.arc(targetX, targetY, 7, 0, Math.PI * 2);
    ctx.fillStyle = accent;
    ctx.fill();
    ctx.lineWidth = 2.5;
    ctx.strokeStyle = '#FFFFFF';
    ctx.stroke();

    // Animated two-segment engineering leader line
    const p1 = Math.min(1, prog * 2);
    const p2 = Math.max(0, (prog - 0.5) * 2);
    ctx.strokeStyle = accent;
    ctx.lineWidth = 2.6;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(targetX, targetY);
    ctx.lineTo(targetX + (elbowX - targetX) * p1, targetY + (labelY - targetY) * p1);
    if (p2 > 0) {
      ctx.lineTo(elbowX + (labelX - elbowX) * p2, labelY);
    }
    ctx.stroke();

    if (p2 > 0.3) {
      ctx.globalAlpha = Math.min(1, (p2 - 0.3) / 0.7);
      ctx.font = `800 22px ${FONT}`;
      const tw = ctx.measureText(String(title || '')).width;
      ctx.font = `600 16px ${FONT}`;
      const sw = subtitle ? ctx.measureText(String(subtitle)).width : 0;
      const bw = Math.max(tw, sw) + 28;
      const bh = subtitle ? 64 : 42;
      const bx = alignRight ? labelX + 8 : labelX - bw - 8;
      const by = labelY - bh / 2;

      ctx.fillStyle = 'rgba(255, 253, 248, 0.95)';
      ctx.beginPath();
      if (ctx.roundRect) ctx.roundRect(bx, by, bw, bh, 8);
      else ctx.rect(bx, by, bw, bh);
      ctx.fill();
      ctx.lineWidth = 2;
      ctx.strokeStyle = accent;
      ctx.stroke();

      ctx.fillStyle = '#0F172A';
      ctx.font = `800 21px ${FONT}`;
      ctx.textAlign = 'left';
      ctx.textBaseline = 'middle';
      ctx.fillText(String(title || ''), bx + 14, subtitle ? by + 22 : labelY);
      if (subtitle) {
        ctx.fillStyle = '#475569';
        ctx.font = `600 15px ${FONT}`;
        ctx.fillText(String(subtitle), bx + 14, by + 46);
      }
    }
    ctx.restore();
  }

  // =========================================================================
  // FAMILY 2 · ARCHIVAL & DOCUMENTARY (LS · TN)
  // =========================================================================
  function drawPaperHighlighterClip(ctx, x, y, w, h, lines, progress, opts = {}) {
    assertFamily(opts.channel, 'ARCHIVAL_DOC', 'drawPaperHighlighterClip');
    const hiLine = opts.highlightLine != null ? opts.highlightLine : 1;
    const hiColor = opts.highlightColor || 'rgba(250, 204, 21, 0.58)';
    const prog = Math.max(0, Math.min(1, progress));
    ctx.save();
    // Soft grounded paper shadow
    ctx.shadowColor = 'rgba(15, 23, 42, 0.16)';
    ctx.shadowBlur = 18;
    ctx.shadowOffsetY = 6;
    ctx.fillStyle = opts.paperBg || '#FAF6EC';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, h, 8);
    else ctx.rect(x, y, w, h);
    ctx.fill();
    ctx.shadowColor = 'transparent';

    // Editorial newspaper masthead rule
    ctx.strokeStyle = '#78716C';
    ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(x + 22, y + 36); ctx.lineTo(x + w - 22, y + 36); ctx.stroke();
    ctx.font = `700 14px ${FONT}`;
    ctx.fillStyle = '#78716C';
    ctx.textAlign = 'left';
    ctx.fillText(opts.sourceTag || 'HỒ SƠ TƯ LIỆU THỰC ĐỊA', x + 22, y + 25);

    // Auto-fit font size so text NEVER overflows the right margin of the paper clip!
    const availW = w - 48;
    let fontSize = opts.fontSize || 22;
    ctx.font = `600 ${fontSize}px ${FONT}`;
    const maxLineW = Math.max(...lines.map(l => ctx.measureText(l).width), 1);
    if (maxLineW > availW) {
      fontSize = Math.max(14, Math.floor(fontSize * (availW / maxLineW)));
      ctx.font = `600 ${fontSize}px ${FONT}`;
    }

    const lineH = Math.round(fontSize * 1.65);
    const startY = y + 66;
    lines.forEach((ln, idx) => {
      const ly = startY + idx * lineH;
      if (idx === hiLine && prog > 0.01) {
        const tw = Math.min(availW, ctx.measureText(ln).width);
        ctx.fillStyle = hiColor;
        ctx.fillRect(x + 20, ly - fontSize * 0.65, (tw + 8) * prog, fontSize * 1.3);
      }
      ctx.fillStyle = idx === hiLine ? '#1C1917' : '#57534E';
      ctx.textBaseline = 'middle';
      ctx.fillText(ln, x + 24, ly, availW);
    });
    ctx.restore();
  }

  function drawWaxSealStamp(ctx, cx, cy, text, opts = {}) {
    assertFamily(opts.channel, 'ARCHIVAL_DOC', 'drawWaxSealStamp');
    const col = opts.color || '#991B1B';
    const rot = opts.rotate != null ? opts.rotate : -0.14;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot);
    ctx.strokeStyle = col;
    ctx.lineWidth = 4;
    ctx.font = `800 22px ${FONT}`;
    const tw = ctx.measureText(text).width;
    const bw = tw + 34, bh = 46;
    ctx.fillStyle = 'rgba(254, 242, 242, 0.85)';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(-bw / 2, -bh / 2, bw, bh, 6);
    else ctx.rect(-bw / 2, -bh / 2, bw, bh);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = col;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(text, 0, 1);
    ctx.restore();
  }

  function drawArchivalTimeline(ctx, x, y, w, milestones, activeIdx, opts = {}) {
    assertFamily(opts.channel, 'ARCHIVAL_DOC', 'drawArchivalTimeline');
    const items = Array.isArray(milestones) && milestones.length ? milestones : [{ year: '1990', label: 'Khởi đầu' }];
    const accent = opts.color || '#991B1B';
    const ink = opts.ink || '#2B2118';
    ctx.save();
    // Base editorial axis rule
    ctx.strokeStyle = 'rgba(120, 113, 108, 0.45)';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(x + 24, y);
    ctx.lineTo(x + w - 24, y);
    ctx.stroke();

    const step = items.length > 1 ? (w - 48) / (items.length - 1) : 0;
    const act = Math.max(0, Math.min(items.length - 1, activeIdx || 0));
    if (act > 0) {
      ctx.strokeStyle = accent;
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.moveTo(x + 24, y);
      ctx.lineTo(x + 24 + act * step, y);
      ctx.stroke();
    }

    items.forEach((m, i) => {
      const cx = x + 24 + i * step;
      const isCur = i === act;
      const isDone = i <= act;
      ctx.beginPath();
      ctx.arc(cx, y, isCur ? 11 : 7, 0, Math.PI * 2);
      ctx.fillStyle = isCur ? accent : (isDone ? '#B45309' : '#FAF6EC');
      ctx.fill();
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = isDone ? accent : '#78716C';
      ctx.stroke();

      ctx.font = `800 ${isCur ? 21 : 17}px ${FONT}`;
      ctx.fillStyle = isCur ? accent : ink;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'bottom';
      ctx.fillText(String(m.year || ''), cx, y - 16);

      if (m.label) {
        ctx.font = `${isCur ? 700 : 500} 15px ${FONT}`;
        ctx.fillStyle = isCur ? ink : '#57534E';
        ctx.textBaseline = 'top';
        ctx.fillText(String(m.label), cx, y + 16, Math.max(90, step * 0.92));
      }
    });
    ctx.restore();
  }

  // =========================================================================
  // FAMILY 3 · SUNLIT EDITORIAL & LIFESTYLE (MB · SA — ZERO industrial gauges!)
  // =========================================================================
  function drawFabricTapeMeasure(ctx, x, y, w, h, progress, opts = {}) {
    assertFamily(opts.channel, 'SUNLIT_EDIT', 'drawFabricTapeMeasure');
    const prog = Math.max(0, Math.min(1, progress));
    const maxCm = opts.maxCm || 10;
    const targetCm = opts.targetCm || 5;
    ctx.save();
    // Warm cream woven fabric ribbon
    ctx.shadowColor = 'rgba(120, 80, 60, 0.14)';
    ctx.shadowBlur = 12;
    ctx.shadowOffsetY = 4;
    ctx.fillStyle = '#F7EFE2';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, h, 10);
    else ctx.rect(x, y, w, h);
    ctx.fill();
    ctx.shadowColor = 'transparent';

    // Highlighted measured length fill
    const fillW = w * Math.min(1, (targetCm / maxCm) * prog);
    ctx.fillStyle = 'rgba(194, 109, 83, 0.24)';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, fillW, h, 10);
    else ctx.rect(x, y, fillW, h);
    ctx.fill();

    // Fine stitched border
    ctx.strokeStyle = '#C26D53';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([5, 4]);
    ctx.strokeRect(x + 4, y + 4, w - 8, h - 8);
    ctx.setLineDash([]);

    // Millimeter & centimeter graduation ticks
    const stepPx = (w - 28) / maxCm;
    ctx.strokeStyle = '#785A46';
    ctx.fillStyle = '#5C4033';
    ctx.font = `700 15px ${FONT}`;
    ctx.textAlign = 'center';
    for (let cm = 0; cm <= maxCm; cm++) {
      const tx = x + 14 + cm * stepPx;
      ctx.lineWidth = 1.8;
      ctx.beginPath(); ctx.moveTo(tx, y); ctx.lineTo(tx, y + 18); ctx.stroke();
      ctx.fillText(String(cm), tx, y + 34);
      if (cm < maxCm) {
        ctx.lineWidth = 1.0;
        ctx.beginPath(); ctx.moveTo(tx + stepPx * 0.5, y); ctx.lineTo(tx + stepPx * 0.5, y + 11); ctx.stroke();
      }
    }

    // Active value pill tag
    const curVal = (targetCm * prog).toFixed(1).replace('.', ',');
    const tagTxt = opts.label || `+${curVal} cm`;
    const pinX = x + 14 + targetCm * prog * stepPx;
    ctx.fillStyle = '#C26D53';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(pinX - 48, y + h - 30, 96, 26, 13);
    else ctx.rect(pinX - 48, y + h - 30, 96, 26);
    ctx.fill();
    ctx.fillStyle = '#FFFDF9';
    ctx.font = `700 15px ${FONT}`;
    ctx.textBaseline = 'middle';
    ctx.fillText(tagTxt, pinX, y + h - 17);
    ctx.restore();
  }

  function drawKinfolkSoftMeter(ctx, x, y, w, label, ratio, opts = {}) {
    assertFamily(opts.channel, 'SUNLIT_EDIT', 'drawKinfolkSoftMeter');
    const r = Math.max(0, Math.min(1, ratio));
    const col = opts.color || '#4F7759';
    ctx.save();
    ctx.font = `700 20px ${FONT}`;
    ctx.fillStyle = '#3F3229';
    ctx.textAlign = 'left';
    ctx.fillText(label, x, y - 10);
    if (opts.valueText) {
      ctx.textAlign = 'right';
      ctx.fillStyle = col;
      ctx.fillText(opts.valueText, x + w, y - 10);
    }
    ctx.fillStyle = '#EAE2D6';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, 16, 8);
    else ctx.rect(x, y, w, 16);
    ctx.fill();

    ctx.fillStyle = col;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, Math.max(16, w * r), 16, 8);
    else ctx.rect(x, y, Math.max(16, w * r), 16);
    ctx.fill();
    ctx.restore();
  }

  function drawPoeticQuoteCard(ctx, x, y, w, h, quote, author, opts = {}) {
    assertFamily(opts.channel, 'SUNLIT_EDIT', 'drawPoeticQuoteCard');
    const accent = opts.color || '#9A5B3E';
    ctx.save();
    ctx.shadowColor = 'rgba(92, 64, 51, 0.14)';
    ctx.shadowBlur = 18;
    ctx.shadowOffsetY = 6;
    ctx.fillStyle = opts.paperBg || '#FBF7F0';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, h, 14);
    else ctx.rect(x, y, w, h);
    ctx.fill();
    ctx.shadowColor = 'transparent';

    // Warm vertical linen book-spine accent bar
    ctx.fillStyle = accent;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x + 20, y + 22, 5, h - 44, 3);
    else ctx.rect(x + 20, y + 22, 5, h - 44);
    ctx.fill();

    // Opening quotation glyph
    ctx.font = `700 44px Georgia, serif`;
    ctx.fillStyle = 'rgba(154, 91, 62, 0.28)';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText('“', x + 36, y + 14);

    // Word-wrapped quote lines
    const maxW = w - 72;
    const fontSize = opts.fontSize || 24;
    ctx.font = `italic 600 ${fontSize}px ${FONT}`;
    ctx.fillStyle = '#3B2F27';
    const words = String(quote || '').split(/\s+/);
    const lines = [];
    let cur = '';
    for (const wd of words) {
      const cand = cur ? `${cur} ${wd}` : wd;
      if (ctx.measureText(cand).width <= maxW || !cur) cur = cand;
      else { lines.push(cur); cur = wd; }
    }
    if (cur) lines.push(cur);

    const lh = Math.round(fontSize * 1.48);
    let cy = y + 48;
    for (const ln of lines.slice(0, 5)) {
      ctx.fillText(ln, x + 42, cy, maxW);
      cy += lh;
    }

    if (author) {
      ctx.font = `700 17px ${FONT}`;
      ctx.fillStyle = accent;
      ctx.textAlign = 'right';
      ctx.textBaseline = 'bottom';
      ctx.fillText(`— ${author}`, x + w - 28, y + h - 18);
    }
    ctx.restore();
  }

  // =========================================================================
  // FAMILY 4 · EXPLAINER SATIRE (SH · TC · QL)
  // =========================================================================
  function drawRollingOdometer(ctx, cx, cy, valueNum, opts = {}) {
    assertFamily(opts.channel, 'EXPLAINER_SAT', 'drawRollingOdometer');
    const decimals = opts.decimals != null ? opts.decimals : (Math.abs(valueNum) >= 1000 ? 0 : 2);
    const suffix = opts.suffix !== undefined ? opts.suffix : (opts.unit !== undefined ? opts.unit : (decimals === 0 ? 'đ' : ' TỶ'));
    const prefix = opts.prefix || '';
    const formatted = decimals === 0
      ? Math.round(valueNum).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.')
      : valueNum.toFixed(decimals).replace('.', ',');
    const fullStr = `${prefix}${formatted}${suffix}`;
    const accent = opts.color || '#B91C1C';

    ctx.save();
    ctx.font = `800 ${opts.fontSize || 48}px ${FONT}`;
    const charW = ctx.measureText('0').width + 8;
    const totalW = fullStr.length * charW + 24;
    const boxH = (opts.fontSize || 48) + 28;

    // Tactile matte mechanical housing
    ctx.shadowColor = 'rgba(15, 23, 42, 0.16)';
    ctx.shadowBlur = 14;
    ctx.shadowOffsetY = 5;
    ctx.fillStyle = '#FAF6EE';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(cx - totalW / 2, cy - boxH / 2, totalW, boxH, 14);
    else ctx.rect(cx - totalW / 2, cy - boxH / 2, totalW, boxH);
    ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = 'rgba(15, 23, 42, 0.14)';
    ctx.lineWidth = 2;
    ctx.stroke();

    // Mechanical horizontal split seam
    ctx.strokeStyle = 'rgba(15, 23, 42, 0.08)';
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(cx - totalW / 2 + 10, cy);
    ctx.lineTo(cx + totalW / 2 - 10, cy);
    ctx.stroke();

    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillStyle = accent;
    ctx.fillText(fullStr, cx, cy + 2);

    const cap = opts.caption || opts.label;
    if (cap) {
      ctx.font = `700 18px ${FONT}`;
      ctx.fillStyle = '#475569';
      ctx.fillText(cap, cx, cy - boxH / 2 - 16);
    }
    ctx.restore();
  }

  function drawTornReceiptCard(ctx, x, y, w, h, rows, opts = {}) {
    assertFamily(opts.channel, 'EXPLAINER_SAT', 'drawTornReceiptCard');
    ctx.save();
    ctx.shadowColor = 'rgba(15, 23, 42, 0.18)';
    ctx.shadowBlur = 18;
    ctx.shadowOffsetY = 6;
    ctx.fillStyle = '#FFFDF7';

    // Zigzag torn top & bottom edges
    const teeth = Math.max(8, Math.floor(w / 18));
    const tw = w / teeth;
    ctx.beginPath();
    ctx.moveTo(x, y + 8);
    for (let i = 0; i < teeth; i++) {
      ctx.lineTo(x + (i + 0.5) * tw, y);
      ctx.lineTo(x + (i + 1) * tw, y + 8);
    }
    ctx.lineTo(x + w, y + h - 8);
    for (let i = teeth; i > 0; i--) {
      ctx.lineTo(x + (i - 0.5) * tw, y + h);
      ctx.lineTo(x + (i - 1) * tw, y + h - 8);
    }
    ctx.closePath();
    ctx.fill();
    ctx.shadowColor = 'transparent';

    ctx.fillStyle = '#1E293B';
    ctx.font = `800 20px ${FONT}`;
    ctx.textAlign = 'center';
    ctx.fillText(opts.title || 'BẢNG TÍNH THỰC TRẢ', x + w / 2, y + 36);

    ctx.strokeStyle = '#CBD5E1';
    ctx.setLineDash([5, 4]);
    ctx.beginPath(); ctx.moveTo(x + 18, y + 52); ctx.lineTo(x + w - 18, y + 52); ctx.stroke();
    ctx.setLineDash([]);

    let cy = y + 82;
    for (const row of (rows || [])) {
      ctx.font = `${row.bold ? 800 : 600} ${row.bold ? 22 : 18}px ${FONT}`;
      ctx.fillStyle = row.color || '#334155';
      ctx.textAlign = 'left';
      ctx.fillText(row.label, x + 22, cy);
      ctx.textAlign = 'right';
      ctx.fillText(row.value, x + w - 22, cy);
      cy += row.bold ? 38 : 32;
    }
    ctx.restore();
  }

  function drawOfficeSubtextBubble(ctx, x, y, w, spokenLine, subtextLine, opts = {}) {
    assertFamily(opts.channel, 'EXPLAINER_SAT', 'drawOfficeSubtextBubble');
    const prog = Math.max(0, Math.min(1, opts.progress != null ? opts.progress : 1));
    ctx.save();
    // Top crisp corporate speech bubble ("Miệng nói...")
    ctx.fillStyle = '#FFFFFF';
    ctx.strokeStyle = '#CBD5E1';
    ctx.lineWidth = 2;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, 74, 14);
    else ctx.rect(x, y, w, 74);
    ctx.fill();
    ctx.stroke();

    ctx.font = `700 14px ${FONT}`;
    ctx.fillStyle = '#64748B';
    ctx.textAlign = 'left';
    ctx.fillText(opts.topTag || 'MIỆNG NÓI:', x + 18, y + 22);
    ctx.font = `700 21px ${FONT}`;
    ctx.fillStyle = '#0F172A';
    ctx.fillText(String(spokenLine || ''), x + 18, y + 52, w - 36);

    // Bottom witty subtext sticky-note ("Ý thật trong đầu...") revealed smoothly
    if (prog > 0.05) {
      ctx.globalAlpha = prog;
      const by = y + 88;
      ctx.fillStyle = opts.subBg || '#FEF3C7';
      ctx.strokeStyle = '#D97706';
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      if (ctx.roundRect) ctx.roundRect(x + 14, by, w - 14, 78, 12);
      else ctx.rect(x + 14, by, w - 14, 78);
      ctx.fill();
      ctx.stroke();

      ctx.font = `800 14px ${FONT}`;
      ctx.fillStyle = '#B45309';
      ctx.fillText(opts.bottomTag || 'Ý THẬT TRONG ĐẦU:', x + 32, by + 23);
      ctx.font = `italic 700 22px ${HAND}`;
      ctx.fillStyle = '#7C2D12';
      ctx.fillText(String(subtextLine || ''), x + 32, by + 56, w - 48);
    }
    ctx.restore();
  }

  function drawBioMicroscopeLens(ctx, cx, cy, radius, mediaOrDrawer, opts = {}) {
    assertFamily(opts.channel, 'EXPLAINER_SAT', 'drawBioMicroscopeLens');
    const zoom = opts.zoom || 1.65;
    const magLabel = opts.magnification || '400× SEM';
    ctx.save();
    // Outer soft shadow
    ctx.shadowColor = 'rgba(15, 23, 42, 0.28)';
    ctx.shadowBlur = 22;
    ctx.shadowOffsetY = 8;
    ctx.beginPath();
    ctx.arc(cx, cy, radius, 0, Math.PI * 2);
    ctx.fillStyle = '#0F172A';
    ctx.fill();
    ctx.shadowColor = 'transparent';

    // Clip inside circular optical field
    ctx.save();
    ctx.beginPath();
    ctx.arc(cx, cy, radius - 8, 0, Math.PI * 2);
    ctx.clip();
    if (typeof mediaOrDrawer === 'function') {
      mediaOrDrawer(ctx, cx, cy, radius - 8);
    } else if (mediaOrDrawer) {
      const mw = mediaOrDrawer.naturalWidth || mediaOrDrawer.videoWidth || mediaOrDrawer.width || 1;
      const mh = mediaOrDrawer.naturalHeight || mediaOrDrawer.videoHeight || mediaOrDrawer.height || 1;
      const sc = Math.max((radius * 2) / mw, (radius * 2) / mh) * zoom;
      const dw = mw * sc, dh = mh * sc;
      ctx.drawImage(mediaOrDrawer, cx - dw / 2, cy - dh / 2, dw, dh);
    }
    // Subtle optical vignette & fine microscope reticle
    const vg = ctx.createRadialGradient(cx, cy, radius * 0.45, cx, cy, radius);
    vg.addColorStop(0, 'rgba(0,0,0,0)');
    vg.addColorStop(1, 'rgba(15, 23, 42, 0.42)');
    ctx.fillStyle = vg;
    ctx.fillRect(cx - radius, cy - radius, radius * 2, radius * 2);

    ctx.strokeStyle = 'rgba(94, 234, 212, 0.35)';
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.moveTo(cx - 18, cy); ctx.lineTo(cx + 18, cy);
    ctx.moveTo(cx, cy - 18); ctx.lineTo(cx, cy + 18);
    ctx.stroke();
    ctx.restore();

    // Machined optical bezel ring
    const bezel = ctx.createLinearGradient(cx - radius, cy - radius, cx + radius, cy + radius);
    bezel.addColorStop(0, '#E2E8F0');
    bezel.addColorStop(0.5, '#64748B');
    bezel.addColorStop(1, '#1E293B');
    ctx.beginPath();
    ctx.arc(cx, cy, radius - 4, 0, Math.PI * 2);
    ctx.lineWidth = 9;
    ctx.strokeStyle = bezel;
    ctx.stroke();

    // Scale badge tucked cleanly at bottom rim
    ctx.fillStyle = '#0F766E';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(cx - 56, cy + radius - 18, 112, 28, 14);
    else ctx.rect(cx - 56, cy + radius - 18, 112, 28);
    ctx.fill();
    ctx.font = `800 15px ${FONT}`;
    ctx.fillStyle = '#FFFFFF';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(magLabel, cx, cy + radius - 4);
    ctx.restore();
  }

  global.SDKV12 = {
    VERSION: '12.1',
    FAMILY_MAP,
    assertFamily,
    SCIENCE_TECH: { drawThermalFlowTube, drawAlgorithmStepGraph, drawCutawayCalloutLeader },
    ARCHIVAL_DOC: { drawPaperHighlighterClip, drawWaxSealStamp, drawArchivalTimeline },
    SUNLIT_EDIT: { drawFabricTapeMeasure, drawKinfolkSoftMeter, drawPoeticQuoteCard },
    EXPLAINER_SAT: { drawRollingOdometer, drawTornReceiptCard, drawOfficeSubtextBubble, drawBioMicroscopeLens },
  };
})(typeof window !== 'undefined' ? window : globalThis);
