/**
 * capcut_fx_engine_v10.js — V10.4 Hybrid Explainer Cinema & Natural Non-AI Editorial VFX Library
 * ==============================================================================================
 * Drop-in zero-dependency HTML5 Canvas 2D VFX + Natural Editorial Coded-Model library for ALL 10 channels (9:16 & 16:9).
 *
 * V10.4 Upgrades (2026-12-15):
 *   1. Natural Non-AI Video-Synced Coded-Model Primitives (ZERO dark-navy neon grids, shadowBlur = 0!):
 *      - V104_CHANNEL_PALETTES, drawEditorialPaperBg, drawPhotoBackedDiagramCanvas,
 *        drawMatteEditorialHeader (auto-shrinking title fit guard), drawCleanMetricCallout,
 *        drawCurvedFlowArrow, drawEditorialSplitDivider.
 *   2. Standardized "BeVietnamPro", "Be Vietnam Pro", sans-serif font stack across all helpers.
 *   3. V10.4 Clarity-First safe defaults (`v104Safe: true` disables Dutch-tilt rotation, shake, and harsh flash).
 *
 * Usage inside any channel's 24fps HTML rig:
 *   <script src="../../02_HE_THONG/tools/capcut_fx_engine_v10.js"></script>
 *   // Call window.CapCutV10.drawEditorialPaperBg(...), drawMatteEditorialHeader(...), fxSplitScreenWipe(...), etc.
 */
(function (global) {
  'use strict';

  const FONT_FAMILY = '"BeVietnamPro", "Be Vietnam Pro", sans-serif';
  const HANDWRITTEN_FONT = '"Patrick Hand", "PatrickHand", "Pangolin", cursive, sans-serif';
  const _paperGrainCache = new Map();

  /**
   * V10.4 Natural Non-AI Daylight Editorial Palettes for all 10 channels (ZERO dark-navy neon AI themes!)
   */
  const V104_CHANNEL_PALETTES = {
    KH: { paper: '#F4F6F8', paperAlt: '#EEF2F6', ink: '#1E293B', muted: '#475569', primary: '#1D4ED8', accent: '#C2410C', positive: '#15803D', rule: 'rgba(30,41,59,0.14)' },
    LS: { paper: '#F5EFE4', paperAlt: '#EAE0CE', ink: '#29211B', muted: '#5C4D40', primary: '#9A6B2F', accent: '#A62626', positive: '#2F6F4E', rule: 'rgba(41,33,27,0.16)' },
    SH: { paper: '#F5F1E6', paperAlt: '#E9E5D8', ink: '#182620', muted: '#445950', primary: '#1F7A6F', accent: '#C8553D', positive: '#15803D', rule: 'rgba(24,38,32,0.14)' },
    LK: { paper: '#F4F5F7', paperAlt: '#E6E9EE', ink: '#181C22', muted: '#4B5563', primary: '#B45309', accent: '#0369A1', positive: '#15803D', rule: 'rgba(24,28,34,0.14)' },
    TC: { paper: '#EFE9DC', paperAlt: '#E5DEC9', ink: '#18181B', muted: '#52525B', primary: '#A16207', accent: '#B91C1C', positive: '#15803D', rule: 'rgba(24,24,27,0.15)' },
    TT: { paper: '#F8F7F4', paperAlt: '#ECEAE3', ink: '#111827', muted: '#4B5563', primary: '#2544D8', accent: '#D94826', positive: '#15803D', rule: 'rgba(17,24,39,0.14)' },
    SA: { paper: '#F3ECE1', paperAlt: '#E8DEC8', ink: '#2C221E', muted: '#645249', primary: '#8C4A27', accent: '#3B5949', positive: '#3B5949', rule: 'rgba(44,34,30,0.15)' },
    TN: { paper: '#F5F4F0', paperAlt: '#E7E5DF', ink: '#111827', muted: '#4B5563', primary: '#B45309', accent: '#DC2626', positive: '#15803D', rule: 'rgba(17,24,39,0.15)' },
    QL: { paper: '#EDEBE6', paperAlt: '#DFDCD4', ink: '#182230', muted: '#4B5563', primary: '#1B365D', accent: '#C26A0A', positive: '#15803D', rule: 'rgba(24,34,48,0.15)' },
    MB: { paper: '#FAF6F0', paperAlt: '#EFE6DA', ink: '#2D2420', muted: '#6B5A52', primary: '#A65465', accent: '#4C6B57', positive: '#4C6B57', rule: 'rgba(45,36,32,0.13)' },
  };

  function getChannelPaletteV104(channelCode) {
    return V104_CHANNEL_PALETTES[(channelCode || 'KH').toUpperCase()] || V104_CHANNEL_PALETTES.KH;
  }

  function _getPaperGrainTile(seed = 42) {
    if (_paperGrainCache.has(seed)) return _paperGrainCache.get(seed);
    if (typeof document === 'undefined') return null;
    const sz = 160;
    const c = document.createElement('canvas');
    c.width = sz;
    c.height = sz;
    const g = c.getContext('2d');
    const img = g.createImageData(sz, sz);
    let s = seed >>> 0;
    for (let i = 0; i < img.data.length; i += 4) {
      s = (1664525 * s + 1013904223) >>> 0;
      const v = (s >>> 24) & 255;
      img.data[i] = v;
      img.data[i + 1] = v;
      img.data[i + 2] = v;
      img.data[i + 3] = 10; // subtle organic tactile paper grain
    }
    g.putImageData(img, 0, 0);
    _paperGrainCache.set(seed, c);
    return c;
  }

  /**
   * V10.4 #A — Warm Natural Editorial Paper Background (Vox × NYT × VTV7, ZERO neon/dark-navy AI theme!)
   */
  function drawEditorialPaperBg(ctx, W, H, opts = {}) {
    const pal = getChannelPaletteV104(opts.channel);
    const baseColor = opts.bg || pal.paper;
    const altColor = opts.bgAlt || pal.paperAlt;

    ctx.save();
    ctx.shadowBlur = 0;
    const grad = ctx.createLinearGradient(0, 0, 0, H);
    grad.addColorStop(0, baseColor);
    grad.addColorStop(1, altColor);
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, W, H);

    // Subtle tactile organic paper grain (cached offscreen tile for fast 24fps)
    const grain = _getPaperGrainTile(opts.grainSeed ?? 42);
    if (grain && opts.grain !== false) {
      const pat = ctx.createPattern(grain, 'repeat');
      if (pat) {
        ctx.fillStyle = pat;
        ctx.fillRect(0, 0, W, H);
      }
    }

    // Optional faint matte drafting hairlines (NEVER glowing cyan blueprint grids!)
    if (opts.hairlines) {
      const step = opts.hairlineStep ?? 96;
      ctx.strokeStyle = opts.hairlineColor || 'rgba(30, 41, 59, 0.045)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      for (let x = step; x < W; x += step) {
        ctx.moveTo(x + 0.5, 0);
        ctx.lineTo(x + 0.5, H);
      }
      for (let y = step; y < H; y += step) {
        ctx.moveTo(0, y + 0.5);
        ctx.lineTo(W, y + 0.5);
      }
      ctx.stroke();
    }
    ctx.restore();
    return pal;
  }

  /**
   * V10.4 #B — Real-Footage-Backed Soft Diagram Surface (100% luminance-synced with live video!)
   * Draws the real photo/video softly blurred + lightly washed with warm paper tint so crisp matte ink
   * vector arrows, cutaways & labels sit naturally over real footage without dark AI contrast whiplash.
   */
  function drawPhotoBackedDiagramCanvas(ctx, media, W, H, opts = {}) {
    const pal = getChannelPaletteV104(opts.channel);
    const blurPx = opts.blurPx ?? 10;
    const washAlpha = opts.washAlpha ?? 0.72;
    const washColor = opts.washColor || pal.paper;

    if (media) {
      drawCoverMedia(ctx, media, W, H, {
        zoom: opts.zoom ?? 1.04,
        panX: opts.panX ?? 0,
        panY: opts.panY ?? 0,
        filter: `blur(${blurPx}px) saturate(0.88) brightness(1.06)`,
      });
    } else {
      drawEditorialPaperBg(ctx, W, H, { channel: opts.channel });
    }

    ctx.save();
    ctx.globalAlpha = clamp(washAlpha, 0, 0.95);
    ctx.fillStyle = washColor;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
    return pal;
  }

  /**
   * V10.4 #C — Matte Editorial Section Header with Automatic Font-Shrink Fit Guard (0 overflow, 0 HUD pills, shadowBlur=0!)
   */
  function drawMatteEditorialHeader(ctx, title, subtitle, W, H, opts = {}) {
    const pal = getChannelPaletteV104(opts.channel);
    const isShort = H > W;
    const marginX = opts.marginX ?? (isShort ? 72 : 110);
    const maxW = opts.maxWidth ?? (W - marginX * 2);
    const topY = opts.y ?? (isShort ? 155 : 88);
    const align = opts.align || 'left';
    const xPos = align === 'center' ? W * 0.5 : marginX;
    let titleSize = opts.titleSize ?? (isShort ? 52 : 48);
    const minTitleSize = opts.minTitleSize ?? 28;

    ctx.save();
    ctx.shadowBlur = 0;
    ctx.textAlign = align;
    ctx.textBaseline = 'top';

    if (opts.kicker) {
      const kSize = opts.kickerSize ?? (isShort ? 22 : 20);
      ctx.font = `700 ${kSize}px ${FONT_FAMILY}`;
      ctx.fillStyle = opts.kickerColor || pal.accent;
      ctx.fillText(String(opts.kicker).toUpperCase(), xPos, topY - kSize - 10);
    }

    // Auto-shrink title so Vietnamese diacritics NEVER clip or overflow frame edges
    const cleanTitle = String(title || '').trim();
    ctx.font = `800 ${titleSize}px ${FONT_FAMILY}`;
    while (ctx.measureText(cleanTitle).width > maxW && titleSize > minTitleSize) {
      titleSize -= 2;
      ctx.font = `800 ${titleSize}px ${FONT_FAMILY}`;
    }
    ctx.fillStyle = opts.titleColor || pal.ink;
    ctx.fillText(cleanTitle, xPos, topY);

    let nextY = topY + titleSize * 1.18;
    if (subtitle) {
      let subSize = opts.subSize ?? (isShort ? 27 : 24);
      const cleanSub = String(subtitle).trim();
      ctx.font = `600 ${subSize}px ${FONT_FAMILY}`;
      while (ctx.measureText(cleanSub).width > maxW && subSize > 18) {
        subSize -= 1;
        ctx.font = `600 ${subSize}px ${FONT_FAMILY}`;
      }
      ctx.fillStyle = opts.subColor || pal.muted;
      ctx.fillText(cleanSub, xPos, nextY);
      nextY += subSize * 1.35;
    }

    // Crisp editorial hairline rule (0 rounded card boxes!)
    if (opts.divider !== false) {
      ctx.strokeStyle = opts.ruleColor || pal.rule;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(marginX, nextY + 6);
      ctx.lineTo(W - marginX, nextY + 6);
      ctx.stroke();
    }
    ctx.restore();
    return nextY + 18;
  }

  /**
   * V10.4 #D — Clean Editorial Metric Callout (left accent hairline + crisp ink — ZERO dark AI boxes, shadowBlur=0!)
   */
  function drawCleanMetricCallout(ctx, value, label, x, y, opts = {}) {
    const pal = getChannelPaletteV104(opts.channel);
    const valSize = opts.valSize ?? 54;
    const lblSize = opts.lblSize ?? 24;
    const accent = opts.accent || pal.accent;

    ctx.save();
    ctx.shadowBlur = 0;
    // Matte left vertical editorial hairline
    ctx.fillStyle = accent;
    ctx.fillRect(x, y + 4, 6, valSize + lblSize + 8);

    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.font = `800 ${valSize}px ${FONT_FAMILY}`;
    ctx.fillStyle = opts.valColor || pal.ink;
    ctx.fillText(String(value), x + 20, y);

    if (label) {
      ctx.font = `600 ${lblSize}px ${FONT_FAMILY}`;
      ctx.fillStyle = opts.lblColor || pal.muted;
      ctx.fillText(String(label), x + 20, y + valSize + 4);
    }
    ctx.restore();
  }

  /**
   * V10.4 #E — Matte Ink Curved Flow/Force Arrow with Smooth Sub-Pixel Progress (0..1, shadowBlur=0!)
   */
  function drawCurvedFlowArrow(ctx, x1, y1, cx, cy, x2, y2, opts = {}) {
    const p = clamp(opts.progress ?? 1.0, 0, 1);
    if (p <= 0.01) return;
    const color = opts.color || '#C2410C';
    const width = opts.lineWidth ?? 5;
    const headLen = opts.headLen ?? 18;
    const steps = 28;

    // Sample quadratic Bézier up to parameter p
    const pt = (t) => {
      const u = 1 - t;
      return {
        x: u * u * x1 + 2 * u * t * cx + t * t * x2,
        y: u * u * y1 + 2 * u * t * cy + t * t * y2,
      };
    };

    ctx.save();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = width;
    ctx.lineCap = 'round';
    if (opts.dashed) ctx.setLineDash([12, 9]);

    ctx.beginPath();
    const p0 = pt(0);
    ctx.moveTo(p0.x, p0.y);
    for (let i = 1; i <= steps; i++) {
      const q = pt((i / steps) * p);
      ctx.lineTo(q.x, q.y);
    }
    ctx.stroke();

    // Tangent at tip for crisp arrowhead
    const tip = pt(p);
    const prev = pt(Math.max(0, p - 0.04));
    const ang = Math.atan2(tip.y - prev.y, tip.x - prev.x);
    ctx.setLineDash([]);
    ctx.beginPath();
    ctx.moveTo(tip.x, tip.y);
    ctx.lineTo(tip.x - headLen * Math.cos(ang - 0.45), tip.y - headLen * Math.sin(ang - 0.45));
    ctx.lineTo(tip.x - headLen * Math.cos(ang + 0.45), tip.y - headLen * Math.sin(ang + 0.45));
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  /**
   * V10.4 #F — Clean Matte Editorial Split Divider (shadowBlur = 0)
   */
  function drawEditorialSplitDivider(ctx, pos, W, H, opts = {}) {
    const vertical = (opts.orientation || 'vertical') === 'vertical';
    const pal = getChannelPaletteV104(opts.channel);
    ctx.save();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = opts.color || pal.rule;
    ctx.lineWidth = opts.lineWidth ?? 2;
    ctx.beginPath();
    if (vertical) {
      ctx.moveTo(pos, opts.padStart ?? 80);
      ctx.lineTo(pos, H - (opts.padEnd ?? 80));
    } else {
      ctx.moveTo(opts.padStart ?? 60, pos);
      ctx.lineTo(W - (opts.padEnd ?? 60), pos);
    }
    ctx.stroke();
    ctx.restore();
  }

  const clamp = (v, lo = 0, hi = 1) => Math.max(lo, Math.min(hi, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const easeOutCubic = (t) => 1 - Math.pow(1 - clamp(t), 3);
  const easeInOutCubic = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const easeOutBack = (t) => {
    const c1 = 1.70158;
    const c3 = c1 + 1;
    const x = clamp(t);
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  };

  /**
   * Smart full-bleed cover crop with focal point, zoom, pan, subtle vignette, and optional filter.
   * Prevents awkward letterboxing on horizontal photos inside 9:16 Shorts.
   */
  function drawCoverMedia(ctx, media, W, H, opts = {}) {
    if (!media) return;
    const mw = media.videoWidth || media.naturalWidth || media.width || W;
    const mh = media.videoHeight || media.naturalHeight || media.height || H;
    if (!mw || !mh) return;

    const zoom = opts.zoom ?? 1.0;
    const panX = opts.panX ?? 0; // pixels
    const panY = opts.panY ?? 0;
    const fx = opts.focalX ?? 0.5; // 0..1
    const fy = opts.focalY ?? 0.5;
    const rotDeg = opts.rotateDeg ?? 0;
    const filter = opts.filter || 'none';
    const alpha = opts.alpha ?? 1.0;

    const baseScale = Math.max(W / mw, H / mh);
    const s = baseScale * zoom;
    const dw = mw * s;
    const dh = mh * s;
    // Clamp offsets so full-bleed cover NEVER exposes black bars or underlying bleed
    const rawDx = W * 0.5 - dw * fx + panX;
    const rawDy = H * 0.5 - dh * fy + panY;
    const dx = clamp(rawDx, W - dw, 0);
    const dy = clamp(rawDy, H - dh, 0);

    ctx.save();
    ctx.globalAlpha = alpha;
    if (filter !== 'none') ctx.filter = filter;
    if (rotDeg !== 0) {
      ctx.translate(W * 0.5, H * 0.5);
      ctx.rotate((rotDeg * Math.PI) / 180);
      ctx.translate(-W * 0.5, -H * 0.5);
    }
    ctx.drawImage(media, dx, dy, dw, dh);
    ctx.restore();

    if (opts.vignette) {
      drawVignette(ctx, W, H, opts.vignette);
    }
    if (opts.topGradient) {
      const g = ctx.createLinearGradient(0, 0, 0, H * 0.32);
      g.addColorStop(0, `rgba(0,0,0,${opts.topGradient})`);
      g.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H * 0.32);
    }
    if (opts.bottomGradient) {
      const g = ctx.createLinearGradient(0, H * 0.62, 0, H);
      g.addColorStop(0, 'rgba(0,0,0,0)');
      g.addColorStop(1, `rgba(0,0,0,${opts.bottomGradient})`);
      ctx.fillStyle = g;
      ctx.fillRect(0, H * 0.62, W, H * 0.38);
    }
  }

  function drawVignette(ctx, W, H, strength = 0.38) {
    ctx.save();
    const g = ctx.createRadialGradient(W * 0.5, H * 0.48, Math.min(W, H) * 0.28, W * 0.5, H * 0.5, Math.max(W, H) * 0.72);
    g.addColorStop(0, 'rgba(0,0,0,0)');
    g.addColorStop(1, `rgba(0,0,0,${clamp(strength, 0, 0.85)})`);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  /**
   * #1 — 3-Shot Rapid Hook Flash Montage (0–2.5s Scroll-Stopper)
   */
  function fxHookFlashMontage(ctx, medias, tLocal, W, H, opts = {}) {
    if (!medias || !medias.length) return;
    const stepDur = opts.stepDur ?? 0.55;
    const idx = Math.min(medias.length - 1, Math.floor(Math.max(0, tLocal) / stepDur));
    const subT = Math.max(0, tLocal - idx * stepDur);
    const p = clamp(subT / stepDur);
    const zoom = lerp(1.04, 1.16, easeOutCubic(p));
    const panX = (idx % 2 === 0 ? 1 : -1) * lerp(0, 22, p);

    drawCoverMedia(ctx, medias[idx], W, H, {
      zoom,
      panX,
      vignette: 0.28,
      bottomGradient: 0.45,
      filter: 'contrast(1.06) saturate(1.08)',
    });

    // 2-frame crisp white shutter hit on each rapid cut
    if (subT < 0.085 && idx > 0) {
      fxShutterFlash(ctx, subT, W, H, 0.55);
    }
  }

  /**
   * #2 — Freeze-Frame Desaturate + 3-Frame Crash Punch-In (TWIST / Myth-Busting)
   */
  function fxFreezeCrashPunch(ctx, media, tLocal, W, H, opts = {}) {
    const punchP = easeOutCubic(clamp(tLocal / 0.14)); // 3-4 frames @ 24fps
    const zoom = lerp(1.02, opts.maxZoom ?? 1.20, punchP);
    const desat = lerp(0, opts.grayscale ?? 0.72, punchP);
    // V10.4 Anti-Shake default: v104Safe=true disables jitter/shake completely
    const shakePx = (opts.v104Safe ?? true) ? 0 : (opts.shakePx ?? 9);
    const shakeAmp = (shakePx > 0 && tLocal < 0.18) ? (1 - tLocal / 0.18) * shakePx : 0;
    const sx = shakeAmp ? Math.sin(tLocal * 130) * shakeAmp : 0;
    const sy = shakeAmp ? Math.cos(tLocal * 110) * shakeAmp * 0.6 : 0;

    drawCoverMedia(ctx, media, W, H, {
      zoom,
      panX: (opts.panX ?? 0) + sx,
      panY: (opts.panY ?? 0) + sy,
      focalX: opts.focalX ?? 0.5,
      focalY: opts.focalY ?? 0.48,
      filter: `grayscale(${desat.toFixed(2)}) contrast(${lerp(1.0, 1.18, punchP).toFixed(2)}) brightness(${lerp(1.0, 0.78, punchP).toFixed(2)})`,
      vignette: 0.52,
    });

    if (opts.slamText) {
      fxKineticWordSlam(ctx, [opts.slamText], tLocal, W, H, {
        y: opts.textY ?? H * 0.44,
        color: opts.accentColor ?? '#FACC15',
        fontSize: opts.fontSize ?? Math.round(W * 0.105),
      });
    }
  }

  /**
   * #3 — Dynamic Split-Screen Wipe (Scale / Cost / Before-After Comparison)
   */
  function fxSplitScreenWipe(ctx, mediaA, mediaB, tLocal, W, H, opts = {}) {
    const mode = opts.mode || 'vertical'; // 'vertical' (top/bottom for 9:16) | 'horizontal' (left/right) | 'diagonal'
    const wipeP = easeOutCubic(clamp(tLocal / (opts.wipeDur ?? 0.28)));
    const zoomA = lerp(1.02, 1.09, clamp(tLocal / 3.0));
    const zoomB = lerp(1.08, 1.02, clamp(tLocal / 3.0));

    // Base Layer A
    drawCoverMedia(ctx, mediaA, W, H, {
      zoom: zoomA,
      focalY: mode === 'vertical' ? 0.35 : 0.5,
      vignette: 0.25,
    });

    // Clipped Layer B
    ctx.save();
    ctx.beginPath();
    if (mode === 'vertical') {
      const splitY = lerp(H, H * (opts.ratio ?? 0.5), wipeP);
      ctx.rect(0, splitY, W, H - splitY);
      ctx.clip();
      drawCoverMedia(ctx, mediaB, W, H, { zoom: zoomB, focalY: 0.65, vignette: 0.25 });
      ctx.restore();

      // Crisp cinema divider bar
      ctx.save();
      ctx.fillStyle = '#FFFFFF';
      ctx.shadowColor = 'rgba(0,0,0,0.45)';
      ctx.shadowBlur = 12;
      ctx.fillRect(0, splitY - 4, W, 8);
      ctx.restore();
    } else if (mode === 'diagonal') {
      const shift = lerp(W * 1.4, 0, wipeP);
      ctx.moveTo(W * 0.62 + shift, 0);
      ctx.lineTo(W + shift, 0);
      ctx.lineTo(W + shift, H);
      ctx.lineTo(W * 0.38 + shift, H);
      ctx.closePath();
      ctx.clip();
      drawCoverMedia(ctx, mediaB, W, H, { zoom: zoomB, vignette: 0.25 });
      ctx.restore();

      ctx.save();
      ctx.strokeStyle = '#FFFFFF';
      ctx.lineWidth = 8;
      ctx.beginPath();
      ctx.moveTo(W * 0.62 + shift, 0);
      ctx.lineTo(W * 0.38 + shift, H);
      ctx.stroke();
      ctx.restore();
    } else {
      const splitX = lerp(W, W * (opts.ratio ?? 0.5), wipeP);
      ctx.rect(splitX, 0, W - splitX, H);
      ctx.clip();
      drawCoverMedia(ctx, mediaB, W, H, { zoom: zoomB, vignette: 0.25 });
      ctx.restore();

      ctx.save();
      ctx.fillStyle = '#FFFFFF';
      ctx.fillRect(splitX - 4, 0, 8, H);
      ctx.restore();
    }

    // Minimal clean comparison labels (0 heavy UI cards)
    if (opts.labelA) {
      _drawCleanTag(ctx, opts.labelA, W * 0.5, mode === 'vertical' ? H * 0.14 : H * 0.2, opts.colorA || '#FFFFFF');
    }
    if (opts.labelB) {
      _drawCleanTag(ctx, opts.labelB, W * 0.5, mode === 'vertical' ? H * 0.57 : H * 0.72, opts.colorB || '#FACC15');
    }
  }

  /**
   * #4 — Creative Geometric / Iris / Tear Match-Cut (Zero Muddy Alpha Ghosting)
   */
  function fxMatchCutWipe(ctx, mediaFrom, mediaTo, progress, W, H, opts = {}) {
    const p = easeInOutCubic(clamp(progress));
    const style = opts.style || 'iris'; // 'iris' | 'curtain_v' | 'curtain_h' | 'tear'

    drawCoverMedia(ctx, mediaFrom, W, H, { zoom: lerp(1.04, 1.14, p) });

    ctx.save();
    ctx.beginPath();
    if (style === 'iris') {
      const maxR = Math.hypot(W, H) * 0.65;
      ctx.arc(opts.cx ?? W * 0.5, opts.cy ?? H * 0.46, maxR * p, 0, Math.PI * 2);
    } else if (style === 'curtain_h') {
      const half = (W * 0.5) * p;
      ctx.rect(W * 0.5 - half, 0, half * 2, H);
    } else {
      const cutY = H * (1 - p);
      ctx.rect(0, cutY, W, H - cutY);
    }
    ctx.clip();
    drawCoverMedia(ctx, mediaTo, W, H, { zoom: lerp(1.16, 1.03, p) });
    ctx.restore();
  }

  /**
   * #5 — 2.5D Multi-Layer Depth Parallax Cutout
   */
  function fxDepthParallax25D(ctx, bgMedia, fgCutout, tLocal, W, H, opts = {}) {
    const dur = opts.dur ?? 3.0;
    const p = clamp(tLocal / dur);
    const popP = easeOutBack(clamp(tLocal / 0.24));

    // Background drifts slightly slower & softly blurred (real lens bokeh)
    drawCoverMedia(ctx, bgMedia, W, H, {
      zoom: lerp(1.06, 1.12, p),
      panX: lerp(-12, 16, p),
      filter: `blur(${opts.bgBlur ?? 7}px) brightness(0.76)`,
      vignette: 0.42,
    });

    // Foreground cutout moves independently with crisp shadow
    if (fgCutout) {
      const fw = fgCutout.naturalWidth || fgCutout.width || 400;
      const fh = fgCutout.naturalHeight || fgCutout.height || 400;
      const targetH = H * (opts.fgHeightRatio ?? 0.46);
      const scale = (targetH / fh) * lerp(0.82, 1.0, popP) * lerp(1.0, 1.07, p);
      const dw = fw * scale;
      const dh = fh * scale;
      const cx = W * (opts.fgX ?? 0.5) + lerp(22, -26, p);
      const cy = H * (opts.fgY ?? 0.48) + Math.sin(tLocal * 2.2) * 5;

      ctx.save();
      ctx.shadowColor = 'rgba(0,0,0,0.52)';
      ctx.shadowBlur = 32;
      ctx.shadowOffsetY = 18;
      ctx.drawImage(fgCutout, cx - dw * 0.5, cy - dh * 0.5, dw, dh);
      ctx.restore();
    }
  }

  /**
   * #6 — Rack-Focus Blur → Razor-Sharp Reveal + Directional Spotlight Mask
   */
  function fxRackFocusSpotlight(ctx, media, tLocal, W, H, opts = {}) {
    const focusP = easeOutCubic(clamp(tLocal / (opts.focusDur ?? 0.42)));
    const blurPx = lerp(opts.startBlur ?? 13, 0, focusP);
    const zoom = lerp(1.02, 1.10, clamp(tLocal / 3.0));

    drawCoverMedia(ctx, media, W, H, {
      zoom,
      focalX: opts.focalX ?? 0.5,
      focalY: opts.focalY ?? 0.46,
      filter: blurPx > 0.2 ? `blur(${blurPx.toFixed(1)}px) contrast(1.05)` : 'contrast(1.06)',
    });

    // Soft spotlight mask isolating clue
    const sx = W * (opts.spotX ?? 0.5);
    const sy = H * (opts.spotY ?? 0.45);
    const sr = Math.min(W, H) * (opts.spotRadius ?? 0.34);
    ctx.save();
    const g = ctx.createRadialGradient(sx, sy, sr * 0.55, sx, sy, sr * 1.65);
    g.addColorStop(0, 'rgba(0,0,0,0)');
    g.addColorStop(1, `rgba(0,0,0,${(opts.darkness ?? 0.62) * focusP})`);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  /**
   * #7 — Fast Motion-Blur Whip-Pan Transition (0.16s)
   */
  function fxWhipPanTransition(ctx, mediaFrom, mediaTo, progress, W, H, dir = 'left') {
    const p = easeInOutCubic(clamp(progress));
    const blurAmt = Math.sin(p * Math.PI) * 18;
    const isH = dir === 'left' || dir === 'right';
    const sign = dir === 'left' || dir === 'up' ? -1 : 1;

    ctx.save();
    if (blurAmt > 0.5) ctx.filter = `blur(${blurAmt.toFixed(1)}px)`;

    if (isH) {
      const offFrom = sign * p * W;
      const offTo = offFrom - sign * W;
      ctx.save();
      ctx.translate(offFrom, 0);
      drawCoverMedia(ctx, mediaFrom, W, H, { zoom: 1.06 });
      ctx.restore();
      ctx.save();
      ctx.translate(offTo, 0);
      drawCoverMedia(ctx, mediaTo, W, H, { zoom: 1.06 });
      ctx.restore();
    } else {
      const offFrom = sign * p * H;
      const offTo = offFrom - sign * H;
      ctx.save();
      ctx.translate(0, offFrom);
      drawCoverMedia(ctx, mediaFrom, W, H, { zoom: 1.06 });
      ctx.restore();
      ctx.save();
      ctx.translate(0, offTo);
      drawCoverMedia(ctx, mediaTo, W, H, { zoom: 1.06 });
      ctx.restore();
    }
    ctx.restore();
  }

  /**
   * #8 — Pause-Tilt Deadpan Comedic Freeze
   */
  function fxPauseTiltDeadpan(ctx, media, tLocal, W, H, opts = {}) {
    const p = easeOutBack(clamp(tLocal / 0.18));
    // V10.4 Clarity-First default: v104Safe=true keeps horizon level (0 deg tilt — bans dizzy crooked frames!)
    const tilt = (opts.v104Safe ?? true) ? 0 : lerp(0, opts.tiltDeg ?? -2.8, p);
    const zoom = lerp(1.03, opts.zoom ?? 1.14, p);

    drawCoverMedia(ctx, media, W, H, {
      zoom,
      rotateDeg: tilt,
      filter: 'contrast(1.05) saturate(0.92)',
      vignette: 0.32,
    });

    if (opts.noteText) {
      ctx.save();
      ctx.translate(W * (opts.noteX ?? 0.68), H * (opts.noteY ?? 0.28));
      if (tilt !== 0) ctx.rotate((tilt * 1.4 * Math.PI) / 180);
      ctx.font = `700 ${opts.fontSize ?? Math.round(W * 0.044)}px ${FONT_FAMILY}`;
      ctx.textAlign = 'center';
      ctx.lineWidth = 8;
      ctx.strokeStyle = 'rgba(15,23,42,0.88)';
      ctx.strokeText(opts.noteText, 0, 0);
      ctx.fillStyle = opts.noteColor || '#FDE047';
      ctx.fillText(opts.noteText, 0, 0);
      ctx.restore();
    }
  }

  /**
   * #9 — Kinetic Typography Rhythm Slam (ZERO UI Boxes!)
   */
  function fxKineticWordSlam(ctx, words, tLocal, W, H, opts = {}) {
    if (!words || !words.length) return;
    const step = opts.stepSec ?? 0.22;
    const baseY = opts.y ?? H * 0.44;
    const fontSize = opts.fontSize ?? Math.round(W * 0.095);
    const lineGap = fontSize * 1.18;

    ctx.save();
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    words.forEach((word, i) => {
      const wt = tLocal - i * step;
      if (wt < 0) return;
      const p = easeOutBack(clamp(wt / 0.16));
      const scale = lerp(1.45, 1.0, p);
      const y = baseY + (i - (words.length - 1) * 0.5) * lineGap;

      ctx.save();
      ctx.translate(W * 0.5, y);
      ctx.scale(scale, scale);
      ctx.font = `800 ${fontSize}px ${FONT_FAMILY}`;
      ctx.shadowColor = 'rgba(0,0,0,0.45)';
      ctx.shadowBlur = (opts.v104Safe ?? true) ? 0 : 12;
      ctx.shadowOffsetY = 5;
      ctx.lineWidth = Math.max(8, fontSize * 0.11);
      ctx.lineJoin = 'round';
      ctx.strokeStyle = 'rgba(10,15,25,0.92)';
      ctx.strokeText(word, 0, 0);
      ctx.fillStyle = i === words.length - 1 ? (opts.color || '#FACC15') : '#FFFFFF';
      ctx.fillText(word, 0, 0);
      ctx.restore();
    });
    ctx.restore();
  }

  /**
   * #10 — Optical Brushed-Steel Glass Magnifier (1.75x zoom, max 1-2 per Short)
   */
  function fxOpticalMagnifier(ctx, media, tLocal, W, H, opts = {}) {
    if (!media) return;
    const pop = easeOutBack(clamp(tLocal / 0.22));
    const cx = W * (opts.cx ?? 0.5);
    const cy = H * (opts.cy ?? 0.45);
    const r = Math.min(W, H) * (opts.radiusRatio ?? 0.21) * pop;
    const mag = opts.magnify ?? 1.75;
    if (r < 8) return;

    ctx.save();
    // Drop shadow
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.shadowColor = 'rgba(0,0,0,0.58)';
    ctx.shadowBlur = 28;
    ctx.shadowOffsetY = 12;
    ctx.fillStyle = '#000';
    ctx.fill();
    ctx.restore();

    // Magnified real photo inside lens
    ctx.save();
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.clip();
    drawCoverMedia(ctx, media, W, H, {
      zoom: (opts.baseZoom ?? 1.05) * mag,
      focalX: opts.targetX ?? 0.5,
      focalY: opts.targetY ?? 0.45,
      filter: 'contrast(1.08) saturate(1.06)',
    });
    // Subtle glass specular arc
    const g = ctx.createLinearGradient(cx - r, cy - r, cx + r, cy + r);
    g.addColorStop(0, 'rgba(255,255,255,0.28)');
    g.addColorStop(0.35, 'rgba(255,255,255,0.03)');
    g.addColorStop(1, 'rgba(0,0,0,0.12)');
    ctx.fillStyle = g;
    ctx.fillRect(cx - r, cy - r, r * 2, r * 2);
    ctx.restore();

    // Brushed metallic rim
    ctx.save();
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.lineWidth = 9;
    ctx.strokeStyle = opts.rimColor || '#E2E8F0';
    ctx.stroke();
    ctx.lineWidth = 2.5;
    ctx.strokeStyle = 'rgba(15,23,42,0.55)';
    ctx.stroke();
    ctx.restore();
  }

  /**
   * #11 — Interactive Before/After Slider Wipe Reveal
   */
  function fxSliderBeforeAfter(ctx, mediaBefore, mediaAfter, tLocal, W, H, opts = {}) {
    const dur = opts.dur ?? 1.8;
    const p = easeInOutCubic(clamp(tLocal / dur));
    const x = lerp(W * 0.12, W * 0.88, p);

    drawCoverMedia(ctx, mediaBefore, W, H, { zoom: 1.04 });
    ctx.save();
    ctx.beginPath();
    ctx.rect(0, 0, x, H);
    ctx.clip();
    drawCoverMedia(ctx, mediaAfter, W, H, { zoom: 1.04 });
    ctx.restore();

    // Clean vertical slider handle
    ctx.save();
    ctx.fillStyle = '#FFFFFF';
    ctx.shadowColor = 'rgba(0,0,0,0.45)';
    ctx.shadowBlur = 10;
    ctx.fillRect(x - 3, 0, 6, H);
    ctx.beginPath();
    ctx.arc(x, H * 0.5, 22, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  /**
   * #12 — Authentic DSLR Camera Shutter Blink (3 frames)
   */
  function fxShutterFlash(ctx, tSinceHit, W, H, peakAlpha = 0.28) {
    if (tSinceHit < 0 || tSinceHit > 0.10) return;
    const cappedAlpha = Math.min(peakAlpha, 0.35); // V10.4: subtle tactile shutter blink, NEVER blinding flash
    const a = cappedAlpha * (1 - tSinceHit / 0.10);
    ctx.save();
    ctx.fillStyle = `rgba(255,255,255,${a.toFixed(3)})`;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  /**
   * #13 — Slow Cinematic Push-In + Natural Warm Light-Leak Outro (OUTRO_NO_LOGO)
   */
  function fxWarmLightLeakOutro(ctx, media, tLocal, W, H, opts = {}) {
    const dur = opts.dur ?? 4.0;
    const p = clamp(tLocal / dur);
    drawCoverMedia(ctx, media, W, H, {
      zoom: lerp(1.02, 1.12, p),
      vignette: 0.35,
      bottomGradient: 0.50,
    });

    // Organic warm amber film light-leak (screen blend)
    ctx.save();
    ctx.globalCompositeOperation = 'screen';
    const lx = W * lerp(0.15, 0.82, p);
    const ly = H * 0.22;
    const g = ctx.createRadialGradient(lx, ly, 10, lx, ly, W * 0.75);
    g.addColorStop(0, 'rgba(255, 196, 112, 0.28)');
    g.addColorStop(0.5, 'rgba(249, 115, 22, 0.12)');
    g.addColorStop(1, 'rgba(0, 0, 0, 0)');
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  /**
   * #14 — V10.1 1-Line Short Snappy YouTube-Clean Subtitle Renderer (ZERO AI Boxes / ZERO Borders / ZERO Glow!)
   * Owner Lock (2026-12-14 · ALL 10 Channels): Always render compact 1-LINE short chunks (4-8 words, <=34 chars).
   */
  function drawYouTubeCleanSubtitle(ctx, text, W, H, opts = {}) {
    if (!text || !text.trim()) return;
    const isShort = H > W;
    let fontSize = opts.fontSize ?? (isShort ? 38 : 42);
    const maxWidth = opts.maxWidth ?? (isShort ? 880 : 1380);
    const yBase = opts.y ?? (isShort ? 1455 : H - 96);
    const useStrip = opts.useStrip ?? true;
    const singleLine = opts.singleLine ?? true;

    ctx.save();
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';

    let lines = [];
    if (singleLine) {
      // Auto-fit strictly onto 1 crisp single line (never wrap into 2-3 tall walls!)
      const clean = text.trim().replace(/\s+/g, ' ');
      ctx.font = `600 ${fontSize}px "BeVietnamPro", "Be Vietnam Pro", sans-serif`;
      while (ctx.measureText(clean).width > maxWidth && fontSize > 26) {
        fontSize -= 2;
        ctx.font = `600 ${fontSize}px "BeVietnamPro", "Be Vietnam Pro", sans-serif`;
      }
      lines = [clean];
    } else {
      ctx.font = `600 ${fontSize}px "BeVietnamPro", "Be Vietnam Pro", sans-serif`;
      const words = text.trim().split(/\s+/);
      let cur = '';
      for (const w of words) {
        const test = cur ? `${cur} ${w}` : w;
        if (ctx.measureText(test).width > maxWidth && cur) {
          lines.push(cur);
          cur = w;
        } else {
          cur = test;
        }
      }
      if (cur) lines.push(cur);
    }

    const lineH = fontSize * 1.28;
    const startY = yBase - ((lines.length - 1) * lineH) * 0.5;

    lines.forEach((ln, idx) => {
      const ly = startY + idx * lineH;
      const tw = ctx.measureText(ln).width;
      if (useStrip) {
        // Native YouTube minimal translucent strip — 0 border, 0 glow, 0 card shadow!
        ctx.fillStyle = 'rgba(0, 0, 0, 0.52)';
        const padX = 18;
        const padY = 8;
        ctx.beginPath();
        ctx.roundRect(W * 0.5 - tw * 0.5 - padX, ly - fontSize * 0.55 - padY * 0.5, tw + padX * 2, fontSize + padY, 6);
        ctx.fill();
      } else {
        ctx.lineWidth = 7;
        ctx.lineJoin = 'round';
        ctx.strokeStyle = 'rgba(0, 0, 0, 0.85)';
        ctx.strokeText(ln, W * 0.5, ly);
      }
      ctx.fillStyle = '#FFFFFF';
      ctx.fillText(ln, W * 0.5, ly);
    });
    ctx.restore();
  }

  /**
   * V10.5 #1 — Jenny Huỳnh 3-Step Jump Punch-In Zoom (ZERO shake, ZERO tilt!)
   * Snaps crisply across zoom levels (e.g. 1.00 -> 1.12 -> 1.24) right on vocal emphasis syllables.
   */
  function fxStepZoomPunch(ctx, media, tLocal, W, H, opts = {}) {
    const stepTimes = opts.stepTimes || [0.0, 0.36, 0.72];
    const stepZooms = opts.stepZooms || [1.03, 1.14, 1.26];
    const stepWords = opts.stepWords || null;
    let stepIdx = 0;
    for (let i = 0; i < stepTimes.length; i++) {
      if (tLocal >= stepTimes[i]) stepIdx = i;
    }
    const localStepT = Math.max(0, tLocal - stepTimes[stepIdx]);
    const prevZ = stepIdx > 0 ? stepZooms[stepIdx - 1] : stepZooms[0];
    const targetZ = stepZooms[Math.min(stepIdx, stepZooms.length - 1)];
    // Crisp 2-frame snap ease (0.08s) with zero wobble
    const snapP = easeOutCubic(clamp(localStepT / 0.08));
    const zoom = stepIdx === 0 ? targetZ : lerp(prevZ, targetZ, snapP);

    drawCoverMedia(ctx, media, W, H, {
      zoom,
      focalX: opts.focalX ?? 0.5,
      focalY: opts.focalY ?? 0.46,
      vignette: opts.vignette ?? 0.24,
      bottomGradient: opts.bottomGradient ?? 0.38,
      filter: opts.filter || 'contrast(1.05) saturate(1.05)',
    });

    if (stepWords && stepWords[stepIdx]) {
      const wTxt = String(stepWords[stepIdx]);
      const pop = easeOutBack(clamp(localStepT / 0.12));
      const fSize = opts.fontSize ?? Math.round(W * 0.085);
      ctx.save();
      ctx.translate(W * 0.5, opts.textY ?? H * 0.36);
      ctx.scale(lerp(1.22, 1.0, pop), lerp(1.22, 1.0, pop));
      ctx.font = `800 ${fSize}px ${FONT_FAMILY}`;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.lineWidth = Math.max(8, fSize * 0.11);
      ctx.lineJoin = 'round';
      ctx.strokeStyle = 'rgba(15, 23, 42, 0.90)';
      ctx.strokeText(wTxt, 0, 0);
      ctx.fillStyle = stepIdx === stepWords.length - 1 ? (opts.accentColor || '#FDE047') : '#FFFFFF';
      ctx.fillText(wTxt, 0, 0);
      ctx.restore();
    }
  }

  /**
   * V10.5 #2 — Jenny Huỳnh Handwritten Vietnamese Side-Note ("Tiếng lòng / Tự cà khịa")
   * Appears cleanly in an open corner for 1.2–2.2s using real Vietnamese handwritten font (Patrick Hand / Pangolin).
   */
  function drawHandwrittenSideNote(ctx, text, x, y, tLocal, opts = {}) {
    if (!text || tLocal < 0) return;
    const dur = opts.dur ?? 1.8;
    if (tLocal > dur) return;

    const inP = easeOutBack(clamp(tLocal / 0.18));
    const outAlpha = tLocal > dur - 0.18 ? clamp((dur - tLocal) / 0.18) : 1.0;
    const fontSize = opts.fontSize ?? 38;
    const tiltDeg = opts.tiltDeg ?? -2.2; // subtle handwritten note slant ONLY on text, NEVER tilting the video frame!
    const maxW = opts.maxWidth ?? 460;
    const inkColor = opts.color || '#FFFBEB';
    const strokeColor = opts.strokeColor || 'rgba(15, 23, 42, 0.88)';
    const darkOnLight = opts.darkOnLight ?? false;

    ctx.save();
    ctx.globalAlpha = outAlpha;
    ctx.translate(x, y);
    ctx.rotate((tiltDeg * Math.PI) / 180);
    ctx.scale(lerp(0.75, 1.0, inP), lerp(0.75, 1.0, inP));
    ctx.font = `400 ${fontSize}px ${HANDWRITTEN_FONT}`;
    ctx.textAlign = opts.align || 'center';
    ctx.textBaseline = 'middle';

    // Word-wrap neatly onto max 2 short handwritten lines
    const words = String(text).trim().split(/\s+/);
    const lines = [];
    let cur = '';
    for (const w of words) {
      const cand = cur ? `${cur} ${w}` : w;
      if (ctx.measureText(cand).width > maxW && cur) {
        lines.push(cur);
        cur = w;
      } else {
        cur = cand;
      }
    }
    if (cur) lines.push(cur);

    const lh = fontSize * 1.18;
    const y0 = -((lines.length - 1) * lh) * 0.5;
    lines.forEach((ln, i) => {
      const ly = y0 + i * lh;
      if (!darkOnLight) {
        ctx.lineWidth = Math.max(6, fontSize * 0.18);
        ctx.lineJoin = 'round';
        ctx.strokeStyle = strokeColor;
        ctx.strokeText(ln, 0, ly);
        ctx.fillStyle = inkColor;
      } else {
        ctx.fillStyle = opts.color || '#1E293B';
      }
      ctx.fillText(ln, 0, ly);
    });
    ctx.restore();
  }

  /**
   * V10.5 #3 — Animated Organic Apple-Pencil Hand-Drawn Arrow (draws itself frame-by-frame 0 -> 1!)
   */
  function drawAnimatedDoodleArrow(ctx, x1, y1, cx, cy, x2, y2, progress, opts = {}) {
    const p = clamp(progress, 0, 1);
    if (p <= 0.01) return;
    const color = opts.color || '#FEF08A';
    const outline = opts.outline || 'rgba(15, 23, 42, 0.78)';
    const width = opts.lineWidth ?? 6;
    const headLen = opts.headLen ?? 22;
    const steps = 32;

    const pt = (t) => {
      const u = 1 - t;
      // Tiny organic pencil wobble (deterministic, zero jitter between frames!)
      const wob = Math.sin(t * Math.PI * 3.0) * 2.4;
      return {
        x: u * u * x1 + 2 * u * t * cx + t * t * x2 + wob,
        y: u * u * y1 + 2 * u * t * cy + t * t * y2 - wob * 0.6,
      };
    };

    const drawStroke = (strokeCol, lw) => {
      ctx.save();
      ctx.shadowBlur = 0;
      ctx.strokeStyle = strokeCol;
      ctx.lineWidth = lw;
      ctx.lineCap = 'round';
      ctx.lineJoin = 'round';
      ctx.beginPath();
      const s0 = pt(0);
      ctx.moveTo(s0.x, s0.y);
      for (let i = 1; i <= steps; i++) {
        const q = pt((i / steps) * p);
        ctx.lineTo(q.x, q.y);
      }
      ctx.stroke();

      if (p > 0.75) {
        const hp = clamp((p - 0.75) / 0.25);
        const tip = pt(p);
        const prev = pt(Math.max(0, p - 0.06));
        const ang = Math.atan2(tip.y - prev.y, tip.x - prev.x);
        ctx.beginPath();
        ctx.moveTo(tip.x - headLen * hp * Math.cos(ang - 0.52), tip.y - headLen * hp * Math.sin(ang - 0.52));
        ctx.lineTo(tip.x, tip.y);
        ctx.lineTo(tip.x - headLen * hp * Math.cos(ang + 0.58), tip.y - headLen * hp * Math.sin(ang + 0.58));
        ctx.stroke();
      }
      ctx.restore();
    };

    if (opts.useOutline !== false) drawStroke(outline, width + 5);
    drawStroke(color, width);
  }

  /**
   * V10.5 #4 — Animated Organic Hand-Drawn Marker Circle/Ellipse (draws itself around detail 0 -> 1!)
   */
  function drawAnimatedDoodleCircle(ctx, cx, cy, rx, ry, progress, opts = {}) {
    const p = clamp(progress, 0, 1);
    if (p <= 0.01) return;
    const color = opts.color || '#EF4444';
    const outline = opts.outline || 'rgba(255, 255, 255, 0.85)';
    const width = opts.lineWidth ?? 6;
    const startAng = opts.startAngle ?? -Math.PI * 0.65;
    const sweep = Math.PI * 2.12 * p; // slight organic hand-drawn overlap
    const steps = 44;

    const strokePath = (col, lw) => {
      ctx.save();
      ctx.shadowBlur = 0;
      ctx.strokeStyle = col;
      ctx.lineWidth = lw;
      ctx.lineCap = 'round';
      ctx.beginPath();
      for (let i = 0; i <= steps; i++) {
        const u = i / steps;
        const a = startAng + sweep * u;
        const rMod = 1 + 0.035 * Math.sin(a * 3.0 + 0.7) + 0.02 * u;
        const px = cx + Math.cos(a) * rx * rMod;
        const py = cy + Math.sin(a) * ry * rMod;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();
      ctx.restore();
    };

    if (opts.useOutline !== false) strokePath(outline, width + 4);
    strokePath(color, width);
  }

  /**
   * V10.5 #5 — Clean White-Border Meme Sticker Pop-Up (0.8–1.5s boing in open corner, NEVER blocking focal subject!)
   */
  function drawWhiteStickerPop(ctx, stickerImg, x, y, tLocal, opts = {}) {
    if (!stickerImg || tLocal < 0) return;
    const dur = opts.dur ?? 1.3;
    if (tLocal > dur) return;

    const inP = easeOutBack(clamp(tLocal / 0.20));
    const outP = tLocal > dur - 0.16 ? clamp((dur - tLocal) / 0.16) : 1.0;
    const scale = lerp(0.15, 1.0, inP) * lerp(0.75, 1.0, outP);
    const size = opts.size ?? 190;
    const sw = stickerImg.naturalWidth || stickerImg.width || size;
    const sh = stickerImg.naturalHeight || stickerImg.height || size;
    const aspect = sw / Math.max(1, sh);
    const dw = (aspect >= 1 ? size : size * aspect) * scale;
    const dh = (aspect >= 1 ? size / aspect : size) * scale;
    const bob = Math.sin(tLocal * 7.5) * 3.5;
    const tilt = ((opts.tiltDeg ?? -4) + Math.sin(tLocal * 5.0) * 1.6) * (Math.PI / 180);

    ctx.save();
    ctx.globalAlpha = outP;
    ctx.translate(x, y + bob);
    ctx.rotate(tilt);
    ctx.shadowColor = 'rgba(15, 23, 42, 0.28)';
    ctx.shadowBlur = 12;
    ctx.shadowOffsetY = 6;
    ctx.drawImage(stickerImg, -dw * 0.5, -dh * 0.5, dw, dh);
    ctx.restore();
  }

  /**
   * V10.5 #6 — Clean Copyright-Safe Meme Reaction Cut-In (0.8–1.5s Hard-Cut!)
   * Full-bleed real Pixabay/CC0 reaction clip + crisp handwritten top reaction caption (ZERO dark AI UI boxes!).
   */
  function fxMemeReactionCard(ctx, reactionMedia, topCaption, tLocal, W, H, opts = {}) {
    const dur = opts.dur ?? 1.3;
    const p = clamp(tLocal / Math.max(0.2, dur));
    const zoom = lerp(1.04, opts.endZoom ?? 1.15, easeOutCubic(p));

    drawCoverMedia(ctx, reactionMedia, W, H, {
      zoom,
      focalX: opts.focalX ?? 0.5,
      focalY: opts.focalY ?? 0.48,
      topGradient: 0.42,
      bottomGradient: 0.30,
      filter: opts.filter || 'contrast(1.05) saturate(1.06)',
    });

    if (topCaption) {
      drawHandwrittenSideNote(ctx, topCaption, W * 0.5, opts.captionY ?? (H > W ? H * 0.17 : H * 0.14), tLocal, {
        dur: dur + 0.2,
        fontSize: opts.fontSize ?? (H > W ? 52 : 48),
        maxWidth: W * 0.84,
        tiltDeg: opts.tiltDeg ?? -1.2,
        color: opts.color || '#FEF08A',
      });
    }
  }

  // ============================================================================================
  // V11.0 VISUAL CONTINUITY, UNIFIED 10-CHANNEL COLOR LUT, 3D EMOJI & PRO EDIT ENGINE (2026-12-15)
  // ============================================================================================

  const V11_CHANNEL_COLOR_LUTS = {
    KH: { overlay: 'rgba(255, 248, 235, 0.045)', blend: 'soft-light', shadowTint: 'rgba(15, 28, 46, 0.08)', contrastBoost: 1.04 },
    LS: { overlay: 'rgba(217, 179, 120, 0.10)',  blend: 'soft-light', shadowTint: 'rgba(42, 26, 14, 0.12)', contrastBoost: 1.06 },
    SH: { overlay: 'rgba(220, 248, 238, 0.055)', blend: 'soft-light', shadowTint: 'rgba(12, 38, 30, 0.06)', contrastBoost: 1.03 },
    LK: { overlay: 'rgba(226, 238, 250, 0.055)', blend: 'soft-light', shadowTint: 'rgba(15, 23, 38, 0.07)', contrastBoost: 1.05 },
    TC: { overlay: 'rgba(245, 226, 188, 0.08)',  blend: 'soft-light', shadowTint: 'rgba(38, 28, 12, 0.08)', contrastBoost: 1.05 },
    TT: { overlay: 'rgba(224, 236, 255, 0.05)',  blend: 'soft-light', shadowTint: 'rgba(14, 22, 48, 0.07)', contrastBoost: 1.05 },
    SA: { overlay: 'rgba(245, 214, 175, 0.11)',  blend: 'soft-light', shadowTint: 'rgba(44, 28, 18, 0.10)', contrastBoost: 1.03 },
    TN: { overlay: 'rgba(240, 235, 225, 0.045)', blend: 'soft-light', shadowTint: 'rgba(20, 24, 30, 0.09)', contrastBoost: 1.06 },
    QL: { overlay: 'rgba(232, 238, 245, 0.05)',  blend: 'soft-light', shadowTint: 'rgba(20, 30, 44, 0.08)', contrastBoost: 1.04 },
    MB: { overlay: 'rgba(255, 240, 232, 0.075)', blend: 'soft-light', shadowTint: 'rgba(48, 30, 28, 0.04)', contrastBoost: 1.02 },
  };

  function easeInCubic(t) { return t * t * t; }
  function easeOutQuart(t) { return 1 - Math.pow(1 - clamp(t), 4); }
  function easeOutExpo(t) { const x = clamp(t); return x >= 1 ? 1 : 1 - Math.pow(2, -10 * x); }

  // Offscreen scratch buffer cache for velocity-matched transitions (0 allocations per frame!)
  let _txBufA = null, _txBufB = null;
  function _ensureTxBufs(W, H) {
    if (typeof document === 'undefined') return null;
    if (!_txBufA || _txBufA.width !== W || _txBufA.height !== H) {
      _txBufA = document.createElement('canvas'); _txBufA.width = W; _txBufA.height = H;
      _txBufB = document.createElement('canvas'); _txBufB.width = W; _txBufB.height = H;
    }
    return { a: _txBufA, ca: _txBufA.getContext('2d'), b: _txBufB, cb: _txBufB.getContext('2d') };
  }

  /**
   * V11.0 #1 — Unified 10-Channel Film Color-Grading LUT (eliminates visual mismatch across stock clips!)
   */
  function applyChannelColorGrade(ctx, W, H, channelCode = 'KH', strength = 1.0) {
    const lut = V11_CHANNEL_COLOR_LUTS[(channelCode || 'KH').toUpperCase()] || V11_CHANNEL_COLOR_LUTS.KH;
    ctx.save();
    ctx.globalAlpha = clamp(strength, 0, 1.5);
    ctx.globalCompositeOperation = lut.blend;
    ctx.fillStyle = lut.overlay;
    ctx.fillRect(0, 0, W, H);

    // Gentle cohesive edge depth
    ctx.globalCompositeOperation = 'source-over';
    const g = ctx.createRadialGradient(W * 0.5, H * 0.48, Math.min(W, H) * 0.36, W * 0.5, H * 0.5, Math.max(W, H) * 0.78);
    g.addColorStop(0, 'rgba(0,0,0,0)');
    g.addColorStop(1, lut.shadowTint);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  /**
   * V11.0 #2 — Velocity-Matched Zoom-Through Transition (ZERO muddy gray xfade!)
   * Shot A accelerates zoom-in (1.00 -> 1.42) then hands off momentum directly into Shot B settling (0.82 -> 1.00).
   */
  function txZoomThrough(ctx, drawA, drawB, p, W, H, opts = {}) {
    const prog = clamp(p, 0, 1);
    const bufs = _ensureTxBufs(W, H);
    if (!bufs) { if (prog < 0.5) drawA(ctx); else drawB(ctx); return; }
    const cx = (opts.focalX ?? 0.5) * W;
    const cy = (opts.focalY ?? 0.5) * H;
    const dir = opts.zoomOut ? -1 : 1;

    bufs.ca.clearRect(0, 0, W, H);
    bufs.cb.clearRect(0, 0, W, H);
    drawA(bufs.ca);
    drawB(bufs.cb);

    ctx.save();
    if (prog < 0.5) {
      const u = prog * 2; // 0..1
      const zA = dir > 0 ? lerp(1.0, 1.42, easeInCubic(u)) : lerp(1.0, 0.76, easeInCubic(u));
      const blurA = u * 5.5;
      ctx.translate(cx, cy);
      ctx.scale(zA, zA);
      ctx.translate(-cx, -cy);
      if (blurA > 0.4) ctx.filter = `blur(${blurA.toFixed(1)}px)`;
      ctx.drawImage(bufs.a, 0, 0);
    } else {
      const u = (prog - 0.5) * 2; // 0..1
      const zB = dir > 0 ? lerp(0.82, 1.0, easeOutExpo(u)) : lerp(1.28, 1.0, easeOutExpo(u));
      const blurB = (1 - u) * 5.0;
      ctx.translate(cx, cy);
      ctx.scale(zB, zB);
      ctx.translate(-cx, -cy);
      if (blurB > 0.4) ctx.filter = `blur(${blurB.toFixed(1)}px)`;
      ctx.drawImage(bufs.b, 0, 0);
    }
    ctx.restore();
  }

  /**
   * V11.0 #3 — Directional Motion-Blur Whip-Pan Transition ('left' | 'right' | 'up' | 'down')
   */
  function txWhipPanMotionBlur(ctx, drawA, drawB, p, W, H, dir = 'left') {
    const prog = clamp(p, 0, 1);
    const bufs = _ensureTxBufs(W, H);
    if (!bufs) { if (prog < 0.5) drawA(ctx); else drawB(ctx); return; }

    bufs.ca.clearRect(0, 0, W, H);
    bufs.cb.clearRect(0, 0, W, H);
    drawA(bufs.ca);
    drawB(bufs.cb);

    const e = easeInOutCubic(prog);
    const vel = Math.sin(prog * Math.PI); // peaks at 0.5
    const blur = vel * 12;
    const isHoriz = dir === 'left' || dir === 'right';
    const sign = (dir === 'left' || dir === 'up') ? -1 : 1;
    const dist = isHoriz ? W : H;
    const offA = sign * e * dist;
    const offB = offA - sign * dist;

    ctx.save();
    if (blur > 0.5) ctx.filter = `blur(${blur.toFixed(1)}px)`;
    if (isHoriz) {
      ctx.drawImage(bufs.a, offA, 0);
      ctx.drawImage(bufs.b, offB, 0);
    } else {
      ctx.drawImage(bufs.a, 0, offA);
      ctx.drawImage(bufs.b, 0, offB);
    }
    ctx.restore();
  }

  /**
   * V11.0 #4 — Real-Photo X-Ray Cutaway Peel Reveal (seamlessly opens coded cutaway over real scene!)
   * Eliminates abrupt jumps from real footage to disconnected flat slides!
   */
  function txXRayPeelReveal(ctx, drawReal, drawCutaway, p, W, H, opts = {}) {
    const prog = clamp(p, 0, 1);
    const bufs = _ensureTxBufs(W, H);
    if (!bufs) { drawCutaway(ctx); return; }
    const e = easeOutQuart(prog);
    const mode = opts.mode || 'iris'; // 'iris' | 'diagonal' | 'horizontal'
    const cx = (opts.cx ?? 0.5) * W;
    const cy = (opts.cy ?? 0.48) * H;

    bufs.ca.clearRect(0, 0, W, H);
    bufs.cb.clearRect(0, 0, W, H);
    drawReal(bufs.ca);
    drawCutaway(bufs.cb);

    ctx.save();
    ctx.drawImage(bufs.a, 0, 0);

    ctx.save();
    ctx.beginPath();
    if (mode === 'diagonal') {
      const sweep = lerp(-H * 0.35, W + H * 0.45, e);
      ctx.moveTo(0, 0);
      ctx.lineTo(sweep, 0);
      ctx.lineTo(sweep - H * 0.28, H);
      ctx.lineTo(0, H);
      ctx.closePath();
    } else if (mode === 'horizontal') {
      ctx.rect(0, 0, W * e, H);
    } else {
      const maxR = Math.hypot(W, H) * 0.85;
      ctx.arc(cx, cy, Math.max(2, maxR * e), 0, Math.PI * 2);
    }
    ctx.clip();
    ctx.drawImage(bufs.b, 0, 0);
    ctx.restore();

    // Subtle crisp metallic scan/peel rim while transitioning
    if (prog > 0.02 && prog < 0.96) {
      ctx.save();
      ctx.strokeStyle = opts.rimColor || 'rgba(254, 240, 138, 0.85)';
      ctx.lineWidth = 4;
      ctx.beginPath();
      if (mode === 'diagonal') {
        const sweep = lerp(-H * 0.35, W + H * 0.45, e);
        ctx.moveTo(sweep, 0);
        ctx.lineTo(sweep - H * 0.28, H);
      } else if (mode === 'horizontal') {
        ctx.moveTo(W * e, 0);
        ctx.lineTo(W * e, H);
      } else {
        const maxR = Math.hypot(W, H) * 0.85;
        ctx.arc(cx, cy, Math.max(2, maxR * e), 0, Math.PI * 2);
      }
      ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
  }

  /**
   * V11.0 #5 — Tactile Spring Slide-Push Transition (zero shake, crisp editorial motion)
   */
  function txTactileSlidePush(ctx, drawA, drawB, p, W, H, dir = 'up') {
    const prog = clamp(p, 0, 1);
    const bufs = _ensureTxBufs(W, H);
    if (!bufs) { if (prog < 0.5) drawA(ctx); else drawB(ctx); return; }
    bufs.ca.clearRect(0, 0, W, H);
    bufs.cb.clearRect(0, 0, W, H);
    drawA(bufs.ca);
    drawB(bufs.cb);

    const e = easeOutQuart(prog);
    const isH = dir === 'left' || dir === 'right';
    const sign = (dir === 'left' || dir === 'up') ? -1 : 1;
    const d = isH ? W : H;
    const offA = sign * e * d * 0.35; // subtle parallax push on outgoing shot
    const offB = sign * (e - 1) * d;

    ctx.save();
    if (isH) {
      ctx.drawImage(bufs.a, offA, 0);
      ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 28;
      ctx.drawImage(bufs.b, offB, 0);
    } else {
      ctx.drawImage(bufs.a, 0, offA);
      ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 28;
      ctx.drawImage(bufs.b, 0, offB);
    }
    ctx.restore();
  }

  /**
   * V11.0 #6 — Studio 3D Fluent Emoji Pop-In (spring physics, specular lift, keyword-timed!)
   */
  function drawEmoji3DPop(ctx, emojiImg, x, y, tLocal, opts = {}) {
    if (!emojiImg || tLocal < 0) return;
    const dur = opts.dur ?? 1.25;
    if (tLocal > dur) return;
    const inP = easeOutBack(clamp(tLocal / 0.18));
    const outP = tLocal > dur - 0.15 ? clamp((dur - tLocal) / 0.15) : 1.0;
    const size = opts.size ?? 142;
    const scale = lerp(0.18, 1.0, inP) * lerp(0.72, 1.0, outP);
    const floatY = Math.sin(tLocal * 6.4) * 5.0;
    const rot = ((opts.tiltDeg ?? -4) + Math.sin(tLocal * 5.2) * 3.5) * (Math.PI / 180);

    ctx.save();
    ctx.globalAlpha = outP;
    ctx.translate(x, y + floatY);
    ctx.rotate(rot);
    ctx.scale(scale, scale);

    // Optional soft circular badge backing for ultra-busy backgrounds
    if (opts.backing) {
      ctx.fillStyle = opts.backingColor || 'rgba(255, 255, 255, 0.92)';
      ctx.shadowColor = 'rgba(15, 23, 42, 0.30)';
      ctx.shadowBlur = 18;
      ctx.shadowOffsetY = 8;
      ctx.beginPath();
      ctx.arc(0, 0, size * 0.56, 0, Math.PI * 2);
      ctx.fill();
    } else {
      ctx.shadowColor = 'rgba(15, 23, 42, 0.42)';
      ctx.shadowBlur = 20;
      ctx.shadowOffsetY = 9;
    }

    ctx.drawImage(emojiImg, -size * 0.5, -size * 0.5, size, size);
    ctx.restore();
  }

  /**
   * V11.0 #7 — CapCut Pro "Text-Behind-Subject" Effect (requires clean rembg foreground cutout PNG)
   */
  function drawTextBehindSubject(ctx, bgImg, fgCutout, text, tLocal, W, H, opts = {}) {
    const dur = opts.dur ?? 2.4;
    const p = clamp(tLocal / Math.max(0.2, dur));
    const bgZoom = lerp(1.02, 1.09, easeOutCubic(p));
    const fgZoom = lerp(1.05, 1.15, easeOutCubic(p));
    const pop = easeOutExpo(clamp(tLocal / 0.24));

    // Layer 1: Background slightly softened
    drawCoverMedia(ctx, bgImg, W, H, {
      zoom: bgZoom,
      focalX: opts.focalX ?? 0.5,
      focalY: opts.focalY ?? 0.5,
      filter: opts.bgFilter || 'brightness(0.88) contrast(1.08)',
      vignette: 0.28,
    });

    // Layer 2: Giant bold editorial headline tucked BEHIND the foreground subject!
    ctx.save();
    const fSize = opts.fontSize ?? Math.round(W * 0.145);
    const ty = (opts.textY ?? H * 0.42) + lerp(48, 0, pop);
    ctx.globalAlpha = clamp(tLocal / 0.14);
    ctx.font = `800 ${fSize}px ${FONT_FAMILY}`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.shadowColor = 'rgba(0,0,0,0.48)';
    ctx.shadowBlur = 24;
    ctx.fillStyle = opts.color || '#FEF08A';
    ctx.fillText(String(text || ''), W * 0.5, ty);
    ctx.restore();

    // Layer 3: Crisp foreground cutout overlapping lower half of the text!
    if (fgCutout) {
      drawCoverMedia(ctx, fgCutout, W, H, {
        zoom: fgZoom,
        focalX: opts.focalX ?? 0.5,
        focalY: opts.focalY ?? 0.5,
        vignette: 0,
        bottomGradient: 0,
      });
    }
  }

  function _drawCleanTag(ctx, text, x, y, color) {
    ctx.save();
    ctx.font = `800 44px ${FONT_FAMILY}`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.lineWidth = 9;
    ctx.lineJoin = 'round';
    ctx.strokeStyle = 'rgba(10, 15, 25, 0.88)';
    ctx.strokeText(text, x, y);
    ctx.fillStyle = color;
    ctx.fillText(text, x, y);
    ctx.restore();
  }

  // V12.2 Clean Reference Subtitle Style (Owner Directive 2026-12-20 — modeled on oZFlz6ebtw0):
  // 1 clean line (3-5 words), bold white text + thick crisp black outline, active word pops in vibrant yellow #FFD60A, ZERO dark pill box!
  const V12_SUBTITLE_ACCENTS = {
    KH: '#FFD60A', LK: '#FFD60A', TT: '#FFD60A',
    LS: '#FFD60A', TN: '#FFD60A',
    MB: '#FFD60A', SA: '#FFD60A',
    SH: '#FFD60A', TC: '#FFD60A', QL: '#FFD60A',
  };

  function drawKineticSubtitleV12(ctx, cue, tSec, W, H, opts = {}) {
    if (!cue) return;
    const words = Array.isArray(cue.words) && cue.words.length > 0
      ? cue.words
      : String(cue.text || '').trim().split(/\s+/).filter(Boolean).map((w, i, arr) => {
          const span = Math.max(0.15, (cue.end || 1) - (cue.start || 0));
          const step = span / arr.length;
          return { w, start: (cue.start || 0) + i * step, end: (cue.start || 0) + (i + 1) * step };
        });
    if (!words.length) return;

    const ch = String(opts.channel || 'KH').toUpperCase();
    const isShort = H > W;
    const fontSize = opts.fontSize || (isShort ? 50 : 38);
    // V12.2 YouTube Shorts Safe Zone (reference oZFlz6ebtw0 look): y=0.745*H, maxW=0.78*W clears bottom bar & right buttons
    const y = opts.y != null ? opts.y : (isShort ? Math.round(H * 0.745) : Math.round(H * 0.90));
    const accent = opts.highlightColor || V12_SUBTITLE_ACCENTS[ch] || '#FFD60A';
    const baseColor = opts.baseColor || '#FFFFFF';
    const spokenColor = opts.spokenColor || '#FFFFFF';
    const stripAlpha = opts.stripAlpha != null ? opts.stripAlpha : 0.0;

    ctx.save();
    ctx.font = `800 ${fontSize}px ${FONT_FAMILY}`;
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';

    const spaceW = ctx.measureText(' ').width * 1.42;
    const widths = words.map(item => ctx.measureText(item.w).width);
    const totalW = widths.reduce((a, b) => a + b, 0) + spaceW * Math.max(0, words.length - 1);
    const maxW = isShort ? W * 0.82 : W * 0.84;
    const fitScale = totalW > maxW ? (maxW / totalW) : 1.0;

    // Centered cleanly with slight safe margin on Shorts
    const centerX = opts.x != null ? opts.x : (isShort ? W * 0.48 : W * 0.5);
    ctx.translate(centerX, y);
    ctx.scale(fitScale, fitScale);

    // Optional soft backdrop (disabled by default in V12.2 clean stroke style)
    if (stripAlpha > 0) {
      const padX = 24;
      const padY = 12;
      const bw = totalW + padX * 2;
      const bh = fontSize + padY * 2;
      ctx.fillStyle = `rgba(10, 14, 22, ${stripAlpha})`;
      ctx.beginPath();
      if (ctx.roundRect) ctx.roundRect(-bw / 2, -bh / 2, bw, bh, 12);
      else ctx.rect(-bw / 2, -bh / 2, bw, bh);
      ctx.fill();
    }

    // V12.1 Single-Active-Word Lock: strictly highlight 1 crisp word at a time (zero double-word overlap)
    let activeIdx = -1;
    for (let i = 0; i < words.length; i++) {
      if (tSec >= words[i].start - 0.01 && tSec < words[i].end) {
        activeIdx = i;
        break;
      }
    }
    if (activeIdx === -1 && words.length > 0 && tSec >= words[0].start - 0.02 && tSec <= words[words.length - 1].end + 0.04) {
      for (let i = words.length - 1; i >= 0; i--) {
        if (tSec >= words[i].start - 0.01) {
          activeIdx = i;
          break;
        }
      }
    }

    let curX = -totalW / 2;
    for (let i = 0; i < words.length; i++) {
      const item = words[i];
      const wWidth = widths[i];
      const isActive = i === activeIdx;
      const isPast = activeIdx >= 0 ? i < activeIdx : tSec > item.end;
      const pActive = isActive
        ? clamp((tSec - item.start) / Math.max(0.06, Math.min(0.14, item.end - item.start)), 0, 1)
        : 0;
      const popScale = isActive ? (1.0 + 0.07 * easeOutBack(pActive)) : 1.0;

      ctx.save();
      ctx.translate(curX + wWidth / 2, 0);
      ctx.scale(popScale, popScale);
      ctx.textAlign = 'center';
      ctx.lineWidth = isActive ? 11.5 : 9.5;
      ctx.lineJoin = 'round';
      ctx.strokeStyle = 'rgba(0, 0, 0, 0.94)';
      ctx.strokeText(item.w, 0, 0);
      ctx.fillStyle = isActive ? accent : (isPast ? spokenColor : baseColor);
      ctx.fillText(item.w, 0, 0);
      ctx.restore();

      curX += wWidth + spaceW;
    }
    ctx.restore();
  }

  /**
   * V12.2 Clean Yellow Hook Title Card (0–3s Shorts opener, modeled on oZFlz6ebtw0):
   * Rounded #FFD60A yellow card with crisp bold black 2-line hook text in top-center safe zone;
   * pops in cleanly at 0.0s and fades out smoothly around 2.8–3.1s so the rest of the video stays clean.
   */
  function drawYellowHookCard(ctx, lines, tSec, W, H, opts = {}) {
    const startSec = opts.startSec ?? 0.0;
    const endSec = opts.endSec ?? 3.1;
    if (tSec < startSec || tSec > endSec) return;
    const arr = Array.isArray(lines)
      ? lines.map(s => String(s || '').trim()).filter(Boolean)
      : String(lines || '').split('\n').map(s => s.trim()).filter(Boolean);
    if (!arr.length) return;

    const isShort = H > W;
    const pIn = clamp((tSec - startSec) / 0.18, 0, 1);
    const pOut = clamp((endSec - tSec) / 0.25, 0, 1);
    const alpha = Math.min(easeOutCubic(pIn), easeOutCubic(pOut));
    const scale = lerp(0.92, 1.0, easeOutBack(pIn));

    let fontSize = opts.fontSize ?? (isShort ? 62 : 52);
    const maxTextW = isShort ? W * 0.62 : W * 0.56;
    ctx.save();
    ctx.font = `800 ${fontSize}px ${FONT_FAMILY}`;
    while (Math.max(...arr.map(s => ctx.measureText(s).width)) > maxTextW && fontSize > 34) {
      fontSize -= 2;
      ctx.font = `800 ${fontSize}px ${FONT_FAMILY}`;
    }

    const lineH = Math.round(fontSize * 1.24);
    const textW = Math.max(...arr.map(s => ctx.measureText(s).width));
    const padX = opts.padX ?? 42;
    const padY = opts.padY ?? 26;
    const boxW = textW + padX * 2;
    const boxH = arr.length * lineH + padY * 2 - Math.round(fontSize * 0.18);
    const cx = opts.x ?? Math.round(W * 0.5);
    const cy = opts.y ?? Math.round(isShort ? H * 0.19 : H * 0.18);
    const radius = opts.radius ?? 24;

    ctx.globalAlpha = alpha;
    ctx.translate(cx, cy);
    ctx.scale(scale, scale);

    ctx.shadowBlur = 0;
    ctx.fillStyle = opts.bgColor || '#FFD60A';
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(-boxW / 2, -boxH / 2, boxW, boxH, radius);
    else ctx.rect(-boxW / 2, -boxH / 2, boxW, boxH);
    ctx.fill();

    ctx.fillStyle = opts.textColor || '#0A0A0A';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    const firstY = -((arr.length - 1) * lineH) / 2;
    for (let i = 0; i < arr.length; i++) {
      ctx.fillText(arr[i], 0, firstY + i * lineH);
    }
    ctx.restore();
  }

  /**
   * V3.0 — Editorial Deadpan Freeze VN (0.45–0.85s witty comedic pause)
   * Gentle 35% desaturation + slow creep zoom 1.00->1.07x + subtle -1.8deg tilt + crisp handwritten whisper.
   * ZERO dark-navy AI boxes, ZERO blinding black crash!
   */
  function fxDeadpanFreezeVN(ctx, media, tLocal, dur, W, H, opts = {}) {
    const p = clamp(tLocal / Math.max(0.2, dur || 0.65), 0, 1);
    const zoom = lerp(1.02, 1.09, easeOutCubic(p));
    const tiltDeg = lerp(0, opts.tiltDeg ?? -1.8, easeOutCubic(p));
    const sat = lerp(1.0, opts.saturate ?? 0.62, Math.min(1, p * 2.2));
    const focusX = opts.focusX ?? 0.5;
    const focusY = opts.focusY ?? 0.45;

    ctx.save();
    ctx.translate(W * focusX, H * focusY);
    ctx.rotate((tiltDeg * Math.PI) / 180);
    ctx.scale(zoom, zoom);
    ctx.translate(-W * focusX, -H * focusY);
    if (media) {
      drawCoverMedia(ctx, media, W, H, {
        zoom: 1.0,
        filter: `saturate(${sat.toFixed(2)}) contrast(1.06)`,
        vignette: 0.22,
      });
    }
    ctx.restore();

    if (opts.note) {
      const noteY = opts.noteY ?? (H > W ? H * 0.66 : H * 0.72);
      const noteX = opts.noteX ?? W * 0.5;
      drawTypographyTierV3(ctx, 3, opts.note, W, H, {
        x: noteX,
        y: noteY,
        color: opts.noteColor || '#FFFBEB',
        bgPaper: opts.bgPaper ?? false,
        angleDeg: opts.noteAngle ?? -2.4,
        alpha: easeOutCubic(clamp(p * 2.5, 0, 1)),
      });
    }
  }

  /**
   * V3.0 — 3-Tier Cinematic Typography Hierarchy (ZERO HUD pills, ZERO AI rounded cards!)
   *   Tier 1: Hero Impact (76-108px bold, 1-3 words max, crisp grounded shadow)
   *   Tier 2: Data Callout (46-64px + hand-drawn ink underline)
   *   Tier 3: Editorial Whisper / Side-note (28-36px handwritten italic slight tilt)
   */
  function drawTypographyTierV3(ctx, tier, text, W, H, opts = {}) {
    if (!text || !String(text).trim()) return;
    const clean = String(text).trim();
    const isShort = H > W;
    const x = opts.x ?? W * 0.5;
    const y = opts.y ?? (tier === 1 ? H * 0.22 : tier === 2 ? H * 0.34 : H * 0.68);
    const maxW = opts.maxWidth ?? (isShort ? W * 0.80 : W * 0.72);
    const alpha = opts.alpha ?? 1;
    const pIn = clamp(opts.pIn ?? 1, 0, 1);
    const accent = opts.accent || '#D97706';

    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.translate(x, y);
    if (opts.angleDeg) ctx.rotate((opts.angleDeg * Math.PI) / 180);

    if (tier === 1) {
      let sz = opts.fontSize ?? (isShort ? 92 : 98);
      ctx.font = `900 ${sz}px ${FONT_FAMILY}`;
      while (ctx.measureText(clean).width > maxW && sz > 44) {
        sz -= 3;
        ctx.font = `900 ${sz}px ${FONT_FAMILY}`;
      }
      const sc = lerp(1.16, 1.0, easeOutBack(pIn));
      ctx.scale(sc, sc);
      ctx.textAlign = opts.align || 'center';
      ctx.textBaseline = 'middle';
      ctx.lineWidth = Math.max(8, sz * 0.11);
      ctx.lineJoin = 'round';
      ctx.strokeStyle = opts.strokeColor || 'rgba(12, 16, 24, 0.88)';
      ctx.strokeText(clean, 0, 0);
      ctx.fillStyle = opts.color || '#FFFFFF';
      ctx.fillText(clean, 0, 0);
    } else if (tier === 2) {
      let sz = opts.fontSize ?? (isShort ? 56 : 60);
      ctx.font = `800 ${sz}px ${FONT_FAMILY}`;
      while (ctx.measureText(clean).width > maxW && sz > 32) {
        sz -= 2;
        ctx.font = `800 ${sz}px ${FONT_FAMILY}`;
      }
      const tw = ctx.measureText(clean).width;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      if (opts.onPhoto !== false) {
        ctx.lineWidth = 7;
        ctx.lineJoin = 'round';
        ctx.strokeStyle = 'rgba(12, 16, 24, 0.82)';
        ctx.strokeText(clean, 0, 0);
      }
      ctx.fillStyle = opts.color || '#FFFBEB';
      ctx.fillText(clean, 0, 0);
      // Hand-drawn ink underline sweep (interpolated control point prevents backward loop at low uProg)
      const uProg = easeOutCubic(pIn);
      if (uProg > 0.02) {
        const endX = lerp(-tw * 0.48, tw * 0.48, uProg);
        const ctrlX = lerp(-tw * 0.48, 0, uProg);
        ctx.strokeStyle = accent;
        ctx.lineWidth = 5;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(-tw * 0.48, sz * 0.56);
        ctx.quadraticCurveTo(ctrlX, sz * 0.64, endX, sz * 0.54);
        ctx.stroke();
      }
    } else {
      let sz = opts.fontSize ?? (isShort ? 34 : 34);
      ctx.font = `italic 700 ${sz}px ${HANDWRITTEN_FONT}`;
      while (ctx.measureText(clean).width > maxW && sz > 22) {
        sz -= 2;
        ctx.font = `italic 700 ${sz}px ${HANDWRITTEN_FONT}`;
      }
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      if (!opts.bgPaper) {
        ctx.lineWidth = 5.5;
        ctx.lineJoin = 'round';
        ctx.strokeStyle = 'rgba(15, 23, 42, 0.82)';
        ctx.strokeText(clean, 0, 0);
      }
      ctx.fillStyle = opts.color || (opts.bgPaper ? '#334155' : '#FEF3C7');
      ctx.fillText(clean, 0, 0);
    }
    ctx.restore();
  }

  /**
   * V3.0 — Dynamic Sawtooth Pacing Curve per Channel Ecosystem
   * Returns recommended cut cadence & motion energy so videos breathe naturally instead of robotic 2.0s cuts.
   */
  function getDynamicPacingCurve(channel, sec, totalSec) {
    const ch = String(channel || 'KH').toUpperCase();
    const prog = clamp(sec / Math.max(1, totalSec || 55), 0, 1);
    const isCalm = ch === 'SA' || ch === 'MB' || ch === 'LS';
    const isSnappy = ch === 'TC' || ch === 'QL' || ch === 'SH' || ch === 'KH';

    if (prog < 0.08) {
      return { phase: 'HOOK_FAST', cutIntervalSec: isCalm ? 1.8 : 1.2, zoomIntensity: 1.08, sfxDensity: 'HIGH' };
    }
    if (prog < 0.24) {
      return { phase: 'STAKES_RISE', cutIntervalSec: isCalm ? 2.4 : 1.7, zoomIntensity: 1.05, sfxDensity: 'MEDIUM' };
    }
    if (prog < 0.56) {
      return { phase: 'EXPLAIN_BREATHE', cutIntervalSec: isCalm ? 3.2 : 2.3, zoomIntensity: 1.03, sfxDensity: 'LOW' };
    }
    if (prog < 0.78) {
      return { phase: 'TWIST_PEAK', cutIntervalSec: isSnappy ? 1.5 : 2.1, zoomIntensity: 1.07, sfxDensity: 'HIGH' };
    }
    return { phase: 'ENDING_SNAP', cutIntervalSec: isCalm ? 2.2 : 1.6, zoomIntensity: 1.04, sfxDensity: 'MEDIUM' };
  }

  global.CapCutV10 = {
    VERSION: '12.3-V3',
    FONT_FAMILY,
    HANDWRITTEN_FONT,
    V104_CHANNEL_PALETTES,
    V11_CHANNEL_COLOR_LUTS,
    V12_SUBTITLE_ACCENTS,
    getChannelPaletteV104,
    applyChannelColorGrade,
    txZoomThrough,
    txWhipPanMotionBlur,
    txXRayPeelReveal,
    txTactileSlidePush,
    drawEmoji3DPop,
    drawTextBehindSubject,
    drawEditorialPaperBg,
    drawPhotoBackedDiagramCanvas,
    drawMatteEditorialHeader,
    drawCleanMetricCallout,
    drawCurvedFlowArrow,
    drawEditorialSplitDivider,
    fxStepZoomPunch,
    drawHandwrittenSideNote,
    drawAnimatedDoodleArrow,
    drawAnimatedDoodleCircle,
    drawWhiteStickerPop,
    fxMemeReactionCard,
    clamp,
    lerp,
    easeInCubic,
    easeOutCubic,
    easeOutQuart,
    easeOutExpo,
    easeInOutCubic,
    easeOutBack,
    drawCoverMedia,
    drawVignette,
    fxHookFlashMontage,
    fxFreezeCrashPunch,
    fxSplitScreenWipe,
    fxMatchCutWipe,
    fxDepthParallax25D,
    fxRackFocusSpotlight,
    fxWhipPanTransition,
    fxPauseTiltDeadpan,
    fxKineticWordSlam,
    fxOpticalMagnifier,
    fxSliderBeforeAfter,
    fxShutterFlash,
    fxWarmLightLeakOutro,
    drawYouTubeCleanSubtitle,
    drawKineticSubtitleV12,
    drawYellowHookCard,
    fxDeadpanFreezeVN,
    drawTypographyTierV3,
    getDynamicPacingCurve,
  };
})(typeof window !== 'undefined' ? window : globalThis);
