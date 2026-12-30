/**
 * photoreal_model_kit_v106.js — V10.6 Studio-Grade Photorealistic Coded Model Kit (ALL 10 CHANNELS)
 *
 * Replaces flat "MS Paint / PowerPoint 2005" primitive shapes with tactile, photographic studio craft:
 *  - Real-Photo Cutaway / X-Ray Beveled Aperture Windows (Animagraffs x Vox x Veritasium)
 *  - Cylindrical PBR-style Brushed Steel / Brass / Copper / Aluminum Pipes, Flanges & Hex Bolts
 *  - Domed Pressurized Cutaway Tanks with Translucent Liquid Meniscus, Ripples & Rising Micro-Bubbles
 *  - Machined Stainless-Steel Analog Pressure / Temp Gauges with Curved Glass Glare & Damped Needles
 *  - Turbulent Multi-Layer Volumetric Fire Plumes + Incandescent Core + Incandescent Sparks (0 flat ovals!)
 *  - Uncorrelated Multi-Size Volumetric Mist / Spray / Airflow Plumes (0 vertical banding!)
 *  - Grounded Soft Ambient Occlusion Shadows & Precision Editorial Leader Pins
 *
 * Usage: <script src="./photoreal_model_kit_v106.js"></script> -> window.PhotoModelV106
 */
(function (global) {
  'use strict';

  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  // Deterministic uncorrelated hash in [0, 1)
  function hash1(n) {
    const x = Math.sin(n * 127.1 + 311.7) * 43758.5453123;
    return x - Math.floor(x);
  }

  // Cached subtle organic paper/studio grain canvas
  let _grainPattern = null;
  function getGrainCanvas() {
    if (_grainPattern) return _grainPattern;
    const c = document.createElement('canvas');
    c.width = 160;
    c.height = 160;
    const g = c.getContext('2d');
    const img = g.createImageData(160, 160);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = Math.floor(hash1(i * 0.17) * 255);
      img.data[i] = v;
      img.data[i + 1] = v;
      img.data[i + 2] = v;
      img.data[i + 3] = 14;
    }
    g.putImageData(img, 0, 0);
    _grainPattern = c;
    return c;
  }

  /**
   * Studio photographic lighting backdrop (daylight studio, warm archival paper, or softly blurred real photo).
   */
  function drawStudioBackdrop(ctx, W, H, opts = {}) {
    const {
      style = 'warm_studio', // 'warm_studio' | 'clean_lab' | 'photo_soft'
      bgImg = null,
      photoOpacity = 0.24,
      blurPx = 12,
    } = opts;

    ctx.save();
    if (style === 'clean_lab') {
      const g = ctx.createRadialGradient(W * 0.45, H * 0.34, 40, W * 0.5, H * 0.5, Math.max(W, H) * 0.85);
      g.addColorStop(0, '#FFFFFF');
      g.addColorStop(0.55, '#F3F6FA');
      g.addColorStop(1, '#E2E8F0');
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H);
    } else {
      const g = ctx.createRadialGradient(W * 0.42, H * 0.32, 60, W * 0.5, H * 0.52, Math.max(W, H) * 0.88);
      g.addColorStop(0, '#FDFBF6');
      g.addColorStop(0.58, '#F5EFE4');
      g.addColorStop(1, '#E7DEC9');
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H);
    }

    if (bgImg && bgImg.naturalWidth > 0) {
      ctx.save();
      ctx.globalAlpha = photoOpacity;
      ctx.filter = `blur(${blurPx}px) saturate(0.85) brightness(1.12)`;
      const ir = bgImg.naturalWidth / bgImg.naturalHeight;
      const cr = W / H;
      let dw, dh;
      if (ir > cr) { dh = H * 1.08; dw = dh * ir; }
      else { dw = W * 1.08; dh = dw / ir; }
      ctx.drawImage(bgImg, (W - dw) / 2, (H - dh) / 2, dw, dh);
      ctx.restore();
    }

    // Subtle organic tactile grain
    const pat = ctx.createPattern(getGrainCanvas(), 'repeat');
    if (pat) {
      ctx.fillStyle = pat;
      ctx.fillRect(0, 0, W, H);
    }

    // Very soft studio edge falloff
    const vig = ctx.createRadialGradient(W * 0.5, H * 0.5, Math.min(W, H) * 0.38, W * 0.5, H * 0.5, Math.max(W, H) * 0.78);
    vig.addColorStop(0, 'rgba(0,0,0,0)');
    vig.addColorStop(1, 'rgba(30,41,59,0.08)');
    ctx.fillStyle = vig;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  /**
   * Draw a crisp beveled Real-Photo Cutaway Window (Animagraffs x Vox style).
   * Renders a real photo or cutaway interior inside a machined recessed frame with realistic cast shadow.
   */
  function drawCutawayPanel(ctx, x, y, w, h, opts = {}) {
    const {
      radius = 22,
      bgColor = '#F7F4EE',
      borderColor = '#CBD5E1',
      innerBgImg = null,
      innerBgAlpha = 0.28,
      innerShadow = true,
      drawInside = null,
    } = opts;

    ctx.save();
    // Soft grounded outer studio shadow
    ctx.shadowColor = 'rgba(15, 23, 42, 0.22)';
    ctx.shadowBlur = 28;
    ctx.shadowOffsetY = 12;
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, radius);
    ctx.fillStyle = bgColor;
    ctx.fill();
    ctx.restore();

    // Clip interior
    ctx.save();
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, radius);
    ctx.clip();

    // Soft studio paper/metal cavity gradient (respects darkCavity for night-synced cutaways!)
    const g = ctx.createLinearGradient(x, y, x, y + h);
    if (opts.darkCavity || bgColor.startsWith('#0') || bgColor.startsWith('#1') || bgColor.startsWith('#2')) {
      g.addColorStop(0, '#1E293B');
      g.addColorStop(0.45, bgColor);
      g.addColorStop(1, '#0B111D');
    } else {
      g.addColorStop(0, '#FFFFFF');
      g.addColorStop(0.5, bgColor);
      g.addColorStop(1, '#E9E2D4');
    }
    ctx.fillStyle = g;
    ctx.fillRect(x, y, w, h);

    if (innerBgImg && innerBgImg.naturalWidth > 0) {
      ctx.save();
      ctx.globalAlpha = innerBgAlpha;
      const ir = innerBgImg.naturalWidth / innerBgImg.naturalHeight;
      const cr = w / h;
      let dw, dh;
      if (ir > cr) { dh = h; dw = dh * ir; }
      else { dw = w; dh = dw / ir; }
      ctx.drawImage(innerBgImg, x + (w - dw) / 2, y + (h - dh) / 2, dw, dh);
      ctx.restore();
    }

    if (typeof drawInside === 'function') {
      drawInside(ctx, x, y, w, h);
    }

    if (innerShadow) {
      const topSh = ctx.createLinearGradient(x, y, x, y + 26);
      topSh.addColorStop(0, 'rgba(15, 23, 42, 0.14)');
      topSh.addColorStop(1, 'rgba(15, 23, 42, 0)');
      ctx.fillStyle = topSh;
      ctx.fillRect(x, y, w, 26);
    }
    ctx.restore();

    // Machined metallic bevel rim
    ctx.save();
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, radius);
    ctx.strokeStyle = borderColor;
    ctx.lineWidth = 2.5;
    ctx.stroke();
    ctx.beginPath();
    ctx.roundRect(x + 2, y + 2, w - 4, h - 4, Math.max(2, radius - 2));
    ctx.strokeStyle = 'rgba(255,255,255,0.65)';
    ctx.lineWidth = 1.5;
    ctx.stroke();
    ctx.restore();
  }

  /**
   * Realistic 3D machined hex bolt head.
   */
  function drawHexBolt(ctx, cx, cy, r = 6, metal = 'steel') {
    ctx.save();
    ctx.translate(cx, cy);
    // Drop shadow
    ctx.fillStyle = 'rgba(15,23,42,0.35)';
    ctx.beginPath();
    ctx.arc(1.2, 1.8, r * 1.05, 0, Math.PI * 2);
    ctx.fill();

    // Hex body
    ctx.beginPath();
    for (let i = 0; i < 6; i++) {
      const a = (i * Math.PI) / 3 - Math.PI / 6;
      const px = Math.cos(a) * r;
      const py = Math.sin(a) * r;
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.closePath();
    const g = ctx.createLinearGradient(-r, -r, r, r);
    if (metal === 'brass') {
      g.addColorStop(0, '#FEF08A'); g.addColorStop(0.45, '#CA8A04'); g.addColorStop(1, '#713F12');
    } else {
      g.addColorStop(0, '#F8FAFC'); g.addColorStop(0.45, '#94A3B8'); g.addColorStop(1, '#334155');
    }
    ctx.fillStyle = g;
    ctx.fill();
    ctx.strokeStyle = 'rgba(15,23,42,0.55)';
    ctx.lineWidth = 1;
    ctx.stroke();

    // Inner chamfer ring
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.48, 0, Math.PI * 2);
    ctx.strokeStyle = 'rgba(255,255,255,0.55)';
    ctx.lineWidth = 1;
    ctx.stroke();
    ctx.restore();
  }

  /**
   * Cylindrical PBR-style brushed metal pipe / steel nozzle with specular band, flanges & bolts.
   */
  function drawBrushedMetalCylinder(ctx, x1, y1, x2, y2, thickness, opts = {}) {
    const {
      metal = 'steel', // 'steel' | 'dark_steel' | 'brass' | 'copper' | 'aluminum'
      flangeStart = false,
      flangeEnd = false,
      nozzleTip = false,
      shadow = true,
    } = opts;

    const dx = x2 - x1, dy = y2 - y1;
    const len = Math.hypot(dx, dy);
    const ang = Math.atan2(dy, dx);
    const half = thickness / 2;

    const palettes = {
      steel:      ['#334155', '#94A3B8', '#F8FAFC', '#CBD5E1', '#475569', '#1E293B'],
      dark_steel: ['#1E293B', '#64748B', '#E2E8F0', '#94A3B8', '#334155', '#0F172A'],
      aluminum:   ['#64748B', '#CBD5E1', '#FFFFFF', '#E2E8F0', '#94A3B8', '#475569'],
      brass:      ['#713F12', '#CA8A04', '#FEF9C3', '#EAB308', '#854D0E', '#422006'],
      copper:     ['#7C2D12', '#C2410C', '#FFEDD5', '#EA580C', '#9A3412', '#431407'],
    };
    const pal = palettes[metal] || palettes.steel;

    ctx.save();
    ctx.translate(x1, y1);
    ctx.rotate(ang);

    if (shadow) {
      ctx.save();
      ctx.fillStyle = 'rgba(15, 23, 42, 0.22)';
      ctx.beginPath();
      ctx.roundRect(0, -half + 8, len, thickness, 4);
      ctx.fill();
      ctx.restore();
    }

    // Cylindrical specular gradient across thickness
    const g = ctx.createLinearGradient(0, -half, 0, half);
    g.addColorStop(0.00, pal[0]);
    g.addColorStop(0.18, pal[1]);
    g.addColorStop(0.32, pal[2]); // bright specular highlight
    g.addColorStop(0.52, pal[3]);
    g.addColorStop(0.82, pal[4]);
    g.addColorStop(1.00, pal[5]);

    ctx.beginPath();
    if (nozzleTip) {
      const tipLen = Math.min(len * 0.26, thickness * 1.1);
      const bodyLen = len - tipLen;
      ctx.moveTo(0, -half);
      ctx.lineTo(bodyLen, -half);
      ctx.lineTo(len, -half * 0.46);
      ctx.lineTo(len, half * 0.46);
      ctx.lineTo(bodyLen, half);
      ctx.lineTo(0, half);
      ctx.closePath();
    } else {
      ctx.roundRect(0, -half, len, thickness, 3);
    }
    ctx.fillStyle = g;
    ctx.fill();

    // Subtle brushed longitudinal sheen scratches
    ctx.save();
    ctx.clip();
    ctx.strokeStyle = 'rgba(255,255,255,0.16)';
    ctx.lineWidth = 1;
    for (let i = -3; i <= 3; i++) {
      const yy = (i / 4) * half;
      ctx.beginPath();
      ctx.moveTo(0, yy);
      ctx.lineTo(len, yy);
      ctx.stroke();
    }
    ctx.restore();

    // Crisp mechanical outline
    ctx.strokeStyle = 'rgba(15,23,42,0.55)';
    ctx.lineWidth = 1.5;
    ctx.stroke();

    // Machined flange collars
    const drawFlange = (fx) => {
      const fw = Math.max(12, thickness * 0.34);
      const fh = thickness * 1.48;
      const fg = ctx.createLinearGradient(0, -fh / 2, 0, fh / 2);
      fg.addColorStop(0, pal[0]); fg.addColorStop(0.3, pal[2]); fg.addColorStop(0.75, pal[4]); fg.addColorStop(1, pal[5]);
      ctx.fillStyle = fg;
      ctx.beginPath();
      ctx.roundRect(fx - fw / 2, -fh / 2, fw, fh, 3);
      ctx.fill();
      ctx.strokeStyle = 'rgba(15,23,42,0.65)';
      ctx.lineWidth = 1.4;
      ctx.stroke();
      drawHexBolt(ctx, fx, -fh * 0.34, Math.max(3.5, thickness * 0.11), metal);
      drawHexBolt(ctx, fx, fh * 0.34, Math.max(3.5, thickness * 0.11), metal);
    };
    if (flangeStart) drawFlange(10);
    if (flangeEnd) drawFlange(nozzleTip ? len - Math.min(len * 0.26, thickness * 1.1) : len - 10);

    // Recessed dark bore at nozzle tip
    if (nozzleTip) {
      ctx.fillStyle = '#0F172A';
      ctx.beginPath();
      ctx.ellipse(len, 0, 4, half * 0.38, 0, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  }

  /**
   * Pressurized 3D cutaway tank with metallic domed shell, cutaway glass window, animated liquid & bubbles.
   */
  function drawRealisticTank(ctx, x, y, w, h, opts = {}) {
    const {
      shell = 'steel', // 'steel' | 'blue_industrial' | 'amber_fuel'
      fillLevel = 0.72,
      liquidColors = ['#38BDF8', '#0284C7', '#0369A1'],
      t = 0,
      label = '',
      sublabel = '',
      bubbles = true,
    } = opts;

    ctx.save();
    // Grounded ambient occlusion shadow
    const sh = ctx.createRadialGradient(x + w * 0.5, y + h + 10, 8, x + w * 0.5, y + h + 10, w * 0.58);
    sh.addColorStop(0, 'rgba(15,23,42,0.34)');
    sh.addColorStop(1, 'rgba(15,23,42,0)');
    ctx.fillStyle = sh;
    ctx.fillRect(x - 20, y + h - 4, w + 40, 28);

    // Outer metallic cylindrical body
    const shellGrad = ctx.createLinearGradient(x, y, x + w, y);
    if (shell === 'blue_industrial') {
      shellGrad.addColorStop(0, '#0C4A6E'); shellGrad.addColorStop(0.24, '#38BDF8');
      shellGrad.addColorStop(0.42, '#BAE6FD'); shellGrad.addColorStop(0.75, '#0369A1'); shellGrad.addColorStop(1, '#082F49');
    } else if (shell === 'amber_fuel') {
      shellGrad.addColorStop(0, '#78350F'); shellGrad.addColorStop(0.24, '#F59E0B');
      shellGrad.addColorStop(0.42, '#FEF08A'); shellGrad.addColorStop(0.75, '#B45309'); shellGrad.addColorStop(1, '#451A03');
    } else {
      shellGrad.addColorStop(0, '#334155'); shellGrad.addColorStop(0.24, '#CBD5E1');
      shellGrad.addColorStop(0.40, '#F8FAFC'); shellGrad.addColorStop(0.76, '#64748B'); shellGrad.addColorStop(1, '#1E293B');
    }
    const rad = Math.min(w * 0.24, 34);
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, rad);
    ctx.fillStyle = shellGrad;
    ctx.fill();
    ctx.strokeStyle = 'rgba(15,23,42,0.65)';
    ctx.lineWidth = 2;
    ctx.stroke();

    // Recessed glass cutaway window inside tank
    const pad = Math.max(12, w * 0.11);
    const wx = x + pad, wy = y + pad * 1.1, ww = w - pad * 2, wh = h - pad * 2.2;
    ctx.save();
    ctx.beginPath();
    ctx.roundRect(wx, wy, ww, wh, 12);
    ctx.clip();

    // Dark recessed cavity
    const cav = ctx.createLinearGradient(wx, wy, wx + ww, wy);
    cav.addColorStop(0, '#0F172A'); cav.addColorStop(0.5, '#1E293B'); cav.addColorStop(1, '#0F172A');
    ctx.fillStyle = cav;
    ctx.fillRect(wx, wy, ww, wh);

    // Animated translucent liquid with wavy meniscus
    const liqTop = wy + wh * (1 - clamp(fillLevel, 0, 1));
    ctx.beginPath();
    ctx.moveTo(wx, wy + wh);
    ctx.lineTo(wx, liqTop);
    for (let px = 0; px <= ww; px += 6) {
      const wave = Math.sin(px * 0.08 + t * 5.2) * 3.2 + Math.cos(px * 0.14 - t * 3.1) * 1.8;
      ctx.lineTo(wx + px, liqTop + wave);
    }
    ctx.lineTo(wx + ww, wy + wh);
    ctx.closePath();
    const lg = ctx.createLinearGradient(wx, liqTop, wx, wy + wh);
    lg.addColorStop(0, liquidColors[0]);
    lg.addColorStop(0.45, liquidColors[1]);
    lg.addColorStop(1, liquidColors[2]);
    ctx.fillStyle = lg;
    ctx.fill();

    // Bright surface meniscus rim
    ctx.beginPath();
    for (let px = 0; px <= ww; px += 6) {
      const wave = Math.sin(px * 0.08 + t * 5.2) * 3.2 + Math.cos(px * 0.14 - t * 3.1) * 1.8;
      if (px === 0) ctx.moveTo(wx + px, liqTop + wave); else ctx.lineTo(wx + px, liqTop + wave);
    }
    ctx.strokeStyle = 'rgba(255,255,255,0.75)';
    ctx.lineWidth = 2.5;
    ctx.stroke();

    // Rising micro-bubbles
    if (bubbles) {
      for (let i = 0; i < 18; i++) {
        const bx = wx + 8 + hash1(i * 3.7) * (ww - 16);
        const speed = 0.25 + hash1(i * 9.1) * 0.45;
        const frac = (hash1(i * 5.3) + t * speed) % 1;
        const by = wy + wh - frac * (wy + wh - liqTop - 6);
        if (by > liqTop + 4) {
          const br = 2 + hash1(i * 11.3) * 3.5;
          ctx.fillStyle = 'rgba(255,255,255,0.42)';
          ctx.beginPath();
          ctx.arc(bx + Math.sin(t * 4 + i) * 2.5, by, br, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    }

    // Curved vertical glass specular reflection bar
    const gl = ctx.createLinearGradient(wx, wy, wx + ww * 0.38, wy);
    gl.addColorStop(0, 'rgba(255,255,255,0.05)');
    gl.addColorStop(0.45, 'rgba(255,255,255,0.28)');
    gl.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = gl;
    ctx.fillRect(wx + 6, wy, ww * 0.34, wh);
    ctx.restore();

    // Cutaway bevel border
    ctx.strokeStyle = 'rgba(255,255,255,0.55)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.roundRect(wx, wy, ww, wh, 12);
    ctx.stroke();

    // Corner rivets
    drawHexBolt(ctx, x + 12, y + 14, 3.6, 'steel');
    drawHexBolt(ctx, x + w - 12, y + 14, 3.6, 'steel');
    drawHexBolt(ctx, x + 12, y + h - 14, 3.6, 'steel');
    drawHexBolt(ctx, x + w - 12, y + h - 14, 3.6, 'steel');

    // Crisp engraved badge inside/above
    if (label) {
      ctx.fillStyle = '#FFFFFF';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.font = '800 22px BeVietnamPro, sans-serif';
      ctx.shadowColor = 'rgba(15,23,42,0.75)';
      ctx.shadowBlur = 6;
      ctx.fillText(label, x + w / 2, wy + wh * 0.55);
      if (sublabel) {
        ctx.font = '600 15px BeVietnamPro, sans-serif';
        ctx.fillStyle = '#E2E8F0';
        ctx.fillText(sublabel, x + w / 2, wy + wh * 0.74);
      }
    }
    ctx.restore();
  }

  /**
   * Machined stainless-steel analog pressure/temperature gauge with curved glass reflection.
   */
  function drawAnalogPressureGauge(ctx, cx, cy, r, value01, opts = {}) {
    const { unit = 'kg/cm²', reading = '', dangerStart = 0.72 } = opts;
    ctx.save();
    ctx.translate(cx, cy);

    // Grounded drop shadow
    ctx.shadowColor = 'rgba(15,23,42,0.32)';
    ctx.shadowBlur = 16;
    ctx.shadowOffsetY = 6;
    const bezel = ctx.createLinearGradient(-r, -r, r, r);
    bezel.addColorStop(0, '#F8FAFC'); bezel.addColorStop(0.35, '#94A3B8');
    bezel.addColorStop(0.7, '#475569'); bezel.addColorStop(1, '#1E293B');
    ctx.fillStyle = bezel;
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowColor = 'transparent';

    // Recessed ivory dial face
    const face = ctx.createRadialGradient(-r * 0.15, -r * 0.15, r * 0.1, 0, 0, r * 0.86);
    face.addColorStop(0, '#FFFFFF');
    face.addColorStop(0.82, '#F1F5F9');
    face.addColorStop(1, '#CBD5E1');
    ctx.fillStyle = face;
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.85, 0, Math.PI * 2);
    ctx.fill();

    // Scale arc (from 135 deg to 405 deg)
    const a0 = Math.PI * 0.75;
    const sweep = Math.PI * 1.5;
    ctx.strokeStyle = '#DC2626';
    ctx.lineWidth = r * 0.09;
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.68, a0 + sweep * dangerStart, a0 + sweep);
    ctx.stroke();

    // Tick marks
    for (let i = 0; i <= 20; i++) {
      const a = a0 + (i / 20) * sweep;
      const major = i % 5 === 0;
      const rIn = r * (major ? 0.56 : 0.65);
      const rOut = r * 0.76;
      ctx.strokeStyle = i / 20 >= dangerStart ? '#B91C1C' : '#1E293B';
      ctx.lineWidth = major ? 2.4 : 1.2;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * rIn, Math.sin(a) * rIn);
      ctx.lineTo(Math.cos(a) * rOut, Math.sin(a) * rOut);
      ctx.stroke();
    }

    // Digital/printed readout
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    if (reading) {
      ctx.fillStyle = '#0F172A';
      ctx.font = `800 ${Math.round(r * 0.25)}px BeVietnamPro, sans-serif`;
      ctx.fillText(reading, 0, r * 0.34);
    }
    ctx.fillStyle = '#475569';
    ctx.font = `600 ${Math.round(r * 0.16)}px BeVietnamPro, sans-serif`;
    ctx.fillText(unit, 0, r * 0.55);

    // Machined needle
    const na = a0 + clamp(value01, 0, 1.04) * sweep;
    ctx.save();
    ctx.rotate(na);
    ctx.fillStyle = '#DC2626';
    ctx.beginPath();
    ctx.moveTo(-r * 0.18, -3);
    ctx.lineTo(r * 0.66, 0);
    ctx.lineTo(-r * 0.18, 3);
    ctx.closePath();
    ctx.fill();
    ctx.restore();

    // Brass center pivot cap
    const cap = ctx.createRadialGradient(-2, -2, 1, 0, 0, r * 0.12);
    cap.addColorStop(0, '#FEF08A'); cap.addColorStop(0.6, '#CA8A04'); cap.addColorStop(1, '#713F12');
    ctx.fillStyle = cap;
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.12, 0, Math.PI * 2);
    ctx.fill();

    // Curved glass specular glare
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.80, -Math.PI * 0.88, -Math.PI * 0.12);
    ctx.quadraticCurveTo(0, -r * 0.1, -Math.cos(Math.PI * 0.12) * r * 0.80, -Math.sin(Math.PI * 0.12) * r * 0.80);
    ctx.closePath();
    const glare = ctx.createLinearGradient(0, -r * 0.8, 0, 0);
    glare.addColorStop(0, 'rgba(255,255,255,0.46)');
    glare.addColorStop(1, 'rgba(255,255,255,0.0)');
    ctx.fillStyle = glare;
    ctx.fill();
    ctx.restore();
  }

  /**
   * Turbulent multi-layer volumetric flame plume + glowing incandescent core + rising sparks.
   * ZERO flat concentric ovals!
   */
  function drawVolumetricFlame(ctx, x, y, angleRad, length, width, t, opts = {}) {
    const { intensity = 1.0, sparks = 34 } = opts;
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angleRad);

    // 1. Subtle warm outer heat-haze / smoke puffs near tip
    for (let i = 0; i < 14; i++) {
      const f = (hash1(i * 4.3) + t * 0.85) % 1;
      const px = length * (0.45 + f * 0.72);
      const py = (hash1(i * 7.1) - 0.5) * width * (0.6 + f * 1.1) - f * 18;
      const pr = width * (0.22 + f * 0.38);
      const sg = ctx.createRadialGradient(px, py, 2, px, py, pr);
      sg.addColorStop(0, `rgba(120, 53, 15, ${(1 - f) * 0.18 * intensity})`);
      sg.addColorStop(1, 'rgba(120, 53, 15, 0)');
      ctx.fillStyle = sg;
      ctx.beginPath();
      ctx.arc(px, py, pr, 0, Math.PI * 2);
      ctx.fill();
    }

    // 2. Layered turbulent volumetric fire puffs (outer crimson -> mid amber -> inner white-gold)
    const layers = [
      { count: 28, lenMul: 1.00, widMul: 0.95, c0: 'rgba(234,88,12,0.68)', c1: 'rgba(185,28,28,0.28)', c2: 'rgba(185,28,28,0)' },
      { count: 24, lenMul: 0.78, widMul: 0.66, c0: 'rgba(251,146,60,0.82)', c1: 'rgba(245,158,11,0.34)', c2: 'rgba(245,158,11,0)' },
      { count: 18, lenMul: 0.52, widMul: 0.38, c0: 'rgba(255,251,235,0.95)', c1: 'rgba(253,224,71,0.55)', c2: 'rgba(253,224,71,0)' },
    ];
    for (let L = 0; L < layers.length; L++) {
      const lay = layers[L];
      for (let i = 0; i < lay.count; i++) {
        const seed = hash1(i * 13.7 + L * 53.1);
        const phase = (seed + t * (2.6 + L * 0.7)) % 1;
        const px = phase * length * lay.lenMul;
        const env = Math.sin(Math.pow(phase, 0.72) * Math.PI);
        const turb = Math.sin(t * 14 + i * 2.1 + phase * 8) * width * 0.18 * phase;
        const py = (hash1(i * 19.3 + L * 11) - 0.5) * width * lay.widMul * env + turb;
        const pr = Math.max(6, width * (0.28 + 0.36 * env) * (1 - L * 0.22));
        const g = ctx.createRadialGradient(px, py, 1, px, py, pr);
        g.addColorStop(0, lay.c0);
        g.addColorStop(0.55, lay.c1);
        g.addColorStop(1, lay.c2);
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(px, py, pr, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // 3. Swirling velocity-stretched incandescent sparks
    for (let i = 0; i < sparks; i++) {
      const phase = (hash1(i * 23.9) + t * (1.4 + hash1(i * 6.7) * 1.4)) % 1;
      const sx = phase * length * 1.24;
      const spread = (hash1(i * 31.1) - 0.5) * width * (0.35 + phase * 1.45);
      const sy = spread + Math.sin(t * 12 + i) * 6;
      const alpha = (1 - phase) * 0.92 * intensity;
      ctx.strokeStyle = phase < 0.4 ? `rgba(255,251,235,${alpha})` : `rgba(251,146,60,${alpha})`;
      ctx.lineWidth = 1.4 + hash1(i * 4.1) * 2.2;
      ctx.lineCap = 'round';
      ctx.beginPath();
      ctx.moveTo(sx, sy);
      ctx.lineTo(sx - (6 + hash1(i * 8.9) * 12), sy - spread * 0.04);
      ctx.stroke();
    }
    ctx.restore();
  }

  /**
   * Uncorrelated high-pressure volumetric mist / atomized spray cone (0 vertical banding!).
   */
  function drawVolumetricMistSpray(ctx, x, y, angleRad, length, spreadRad, t, opts = {}) {
    const {
      puffColor = 'rgba(224, 242, 254, 0.34)',
      dropletColor = 'rgba(2, 132, 199, 0.82)',
      highlightColor = 'rgba(255, 255, 255, 0.85)',
      count = 110,
      speed = 1.65,
    } = opts;

    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angleRad);

    // 1. Soft volumetric mist body puffs
    for (let i = 0; i < 26; i++) {
      const p = (hash1(i * 17.3) + t * speed * 0.72) % 1;
      const ang = (hash1(i * 29.7) - 0.5) * spreadRad;
      const dist = p * length;
      const px = Math.cos(ang) * dist;
      const py = Math.sin(ang) * dist;
      const r = 14 + p * 54;
      const g = ctx.createRadialGradient(px, py, 2, px, py, r);
      g.addColorStop(0, puffColor);
      g.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.globalAlpha = Math.sin(p * Math.PI) * 0.9;
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(px, py, r, 0, Math.PI * 2);
      ctx.fill();
    }

    // 2. Uncorrelated multi-size velocity-stretched droplets
    ctx.globalAlpha = 1;
    for (let i = 0; i < count; i++) {
      const p = (hash1(i * 41.3 + 0.19) + t * (speed * (0.75 + hash1(i * 13.1) * 0.6))) % 1;
      const ang = (hash1(i * 73.7 + 0.37) - 0.5) * spreadRad;
      const dist = 6 + Math.pow(p, 0.88) * length;
      const px = Math.cos(ang) * dist;
      const py = Math.sin(ang) * dist;
      const sz = 1.4 + hash1(i * 11.9) * 3.2;
      const fade = Math.sin(Math.pow(p, 0.65) * Math.PI);
      ctx.save();
      ctx.globalAlpha = fade * 0.92;
      ctx.translate(px, py);
      ctx.rotate(ang);
      ctx.fillStyle = i % 3 === 0 ? highlightColor : dropletColor;
      ctx.beginPath();
      ctx.ellipse(0, 0, sz * (1.8 - p * 0.7), sz * 0.75, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }
    ctx.restore();
  }

  /**
   * Precision studio editorial leader line + ringed anchor pin (Apple / Animagraffs / Vox style).
   */
  function drawEditorialCalloutPin(ctx, ax, ay, lx, ly, title, subtitle = '', opts = {}) {
    const { accent = '#0F172A', align = 'left', subColor = '#475569', lineColor = 'rgba(15,23,42,0.68)' } = opts;
    ctx.save();
    // Leader elbow line
    const elbowX = lx + (align === 'left' ? -16 : 16);
    ctx.strokeStyle = lineColor;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(ax, ay);
    ctx.lineTo(elbowX, ly);
    ctx.lineTo(lx, ly);
    ctx.stroke();

    // Target anchor pin
    ctx.fillStyle = '#FFFFFF';
    ctx.beginPath();
    ctx.arc(ax, ay, 7, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = accent;
    ctx.lineWidth = 2.5;
    ctx.stroke();
    ctx.fillStyle = accent;
    ctx.beginPath();
    ctx.arc(ax, ay, 2.8, 0, Math.PI * 2);
    ctx.fill();

    // Clean editorial text
    ctx.textAlign = align;
    ctx.textBaseline = 'middle';
    ctx.fillStyle = accent;
    ctx.font = '800 22px BeVietnamPro, sans-serif';
    ctx.fillText(title, lx + (align === 'left' ? 8 : -8), subtitle ? ly - 10 : ly);
    if (subtitle) {
      ctx.fillStyle = subColor;
      ctx.font = '600 16px BeVietnamPro, sans-serif';
      ctx.fillText(subtitle, lx + (align === 'left' ? 8 : -8), ly + 14);
    }
    ctx.restore();
  }

  /**
   * V11.0 Night/Evening Real-Photo Synced Backdrop (for night footage like Dragon Bridge / nocturnal scenes!).
   * Uses the ACTUAL night photograph softly depth-of-field blurred + deep cinematic warm-charcoal wash
   * (ZERO AI neon cyan grid, ZERO luminance flash into blinding white paper!).
   */
  function drawNightPhotoBackdrop(ctx, bgImg, W, H, opts = {}) {
    const { zoom = 1.06, focalX = 0.5, focalY = 0.45, blurPx = 10, dimAlpha = 0.56 } = opts;
    ctx.save();
    ctx.fillStyle = '#0F141E';
    ctx.fillRect(0, 0, W, H);
    if (bgImg && bgImg.naturalWidth > 0) {
      ctx.save();
      ctx.filter = `blur(${blurPx}px) contrast(1.08) saturate(1.12)`;
      const ir = bgImg.naturalWidth / bgImg.naturalHeight;
      const cr = W / H;
      let dw, dh;
      if (ir > cr) { dh = H * zoom; dw = dh * ir; }
      else { dw = W * zoom; dh = dw / ir; }
      const dx = (W - dw) * focalX;
      const dy = (H - dh) * focalY;
      ctx.drawImage(bgImg, dx, dy, dw, dh);
      ctx.restore();
    }
    // Warm architectural vignette wash (photographic depth, NOT cyberpunk navy neon!)
    const g = ctx.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, `rgba(14, 18, 26, ${(dimAlpha + 0.16).toFixed(2)})`);
    g.addColorStop(0.45, `rgba(18, 22, 30, ${dimAlpha.toFixed(2)})`);
    g.addColorStop(1, `rgba(12, 16, 22, ${(dimAlpha + 0.22).toFixed(2)})`);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  /**
   * Realistic animated water / river surface with shimmering specular night or daylight reflections.
   */
  function drawRealisticWaterSurface(ctx, x, y, w, h, t, opts = {}) {
    const { night = true, reflectionColor = 'rgba(251, 191, 36, 0.28)' } = opts;
    ctx.save();
    ctx.beginPath();
    ctx.rect(x, y, w, h);
    ctx.clip();

    const g = ctx.createLinearGradient(x, y, x, y + h);
    if (night) {
      g.addColorStop(0, '#172538');
      g.addColorStop(0.45, '#0F1C2E');
      g.addColorStop(1, '#09111D');
    } else {
      g.addColorStop(0, '#38BDF8');
      g.addColorStop(0.5, '#0284C7');
      g.addColorStop(1, '#075985');
    }
    ctx.fillStyle = g;
    ctx.fillRect(x, y, w, h);

    // Animated horizontal specular ripple bands
    for (let i = 0; i < 28; i++) {
      const f = i / 28;
      const ry = y + 6 + Math.pow(f, 1.35) * (h - 12);
      const rw = (36 + hash1(i * 7.3) * 140) * (0.6 + f * 0.8);
      const rx = x + hash1(i * 19.1) * (w - rw) + Math.sin(t * (2.2 + hash1(i * 3.1) * 2) + i) * 14;
      const rh = 1.6 + f * 2.8;
      ctx.fillStyle = i % 3 === 0 ? reflectionColor : 'rgba(226, 232, 240, 0.14)';
      ctx.beginPath();
      ctx.roundRect(rx, ry, rw, rh, 2);
      ctx.fill();
    }
    ctx.restore();
  }

  /**
   * Realistic machined optical sensor lens (glass dome + iris reflection + LED indicator).
   */
  function drawOpticalSensorLens(ctx, cx, cy, r, active, t = 0) {
    ctx.save();
    ctx.translate(cx, cy);
    // Machined dark steel housing
    const housing = ctx.createLinearGradient(-r, -r, r, r);
    housing.addColorStop(0, '#CBD5E1'); housing.addColorStop(0.4, '#64748B'); housing.addColorStop(1, '#1E293B');
    ctx.fillStyle = housing;
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#0F172A'; ctx.lineWidth = 2; ctx.stroke();

    // Multi-coated optical dark sapphire glass lens
    const lens = ctx.createRadialGradient(-r * 0.25, -r * 0.25, r * 0.08, 0, 0, r * 0.72);
    lens.addColorStop(0, active ? '#38BDF8' : '#334155');
    lens.addColorStop(0.5, active ? '#0369A1' : '#1E293B');
    lens.addColorStop(1, '#020617');
    ctx.fillStyle = lens;
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.72, 0, Math.PI * 2);
    ctx.fill();

    // Inner diaphragm ring
    ctx.strokeStyle = active ? 'rgba(186, 230, 253, 0.65)' : 'rgba(148, 163, 184, 0.25)';
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.42, 0, Math.PI * 2);
    ctx.stroke();

    // Crisp specular glass reflection arc
    ctx.fillStyle = 'rgba(255,255,255,0.65)';
    ctx.beginPath();
    ctx.ellipse(-r * 0.26, -r * 0.28, r * 0.22, r * 0.11, -Math.PI * 0.25, 0, Math.PI * 2);
    ctx.fill();

    // Subtle status indicator dot (real physical LED, NO neon glow halo!)
    const pulse = active ? (0.75 + 0.25 * Math.sin(t * 9)) : 0.4;
    ctx.fillStyle = active ? `rgba(34, 197, 94, ${pulse})` : 'rgba(239, 68, 68, 0.85)';
    ctx.beginPath();
    ctx.arc(r * 0.65, -r * 0.65, r * 0.14, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#0F172A'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.restore();
  }

  /**
   * Realistic machined industrial rotary solenoid valve (open/closed animated gate).
   */
  function drawMachinedValve(ctx, cx, cy, size, open01 = 1) {
    ctx.save();
    ctx.translate(cx, cy);
    const w = size, h = size * 0.72;
    const body = ctx.createLinearGradient(0, -h * 0.5, 0, h * 0.5);
    body.addColorStop(0, '#94A3B8'); body.addColorStop(0.32, '#F1F5F9');
    body.addColorStop(0.75, '#475569'); body.addColorStop(1, '#1E293B');
    ctx.fillStyle = body;
    ctx.beginPath();
    ctx.roundRect(-w * 0.5, -h * 0.5, w, h, 8);
    ctx.fill();
    ctx.strokeStyle = '#0F172A'; ctx.lineWidth = 2; ctx.stroke();

    // Valve actuator wheel / lever rotating with open01 (0=closed red, 1=open green)
    ctx.save();
    ctx.rotate((1 - open01) * (Math.PI * 0.5));
    const barCol = open01 > 0.5 ? '#16A34A' : '#DC2626';
    ctx.fillStyle = barCol;
    ctx.beginPath();
    ctx.roundRect(-w * 0.58, -7, w * 1.16, 14, 7);
    ctx.fill();
    ctx.strokeStyle = 'rgba(15,23,42,0.75)'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.restore();

    drawHexBolt(ctx, 0, 0, 8, 'brass');
    ctx.restore();
  }

  global.PhotoModelV106 = {
    drawStudioBackdrop,
    drawNightPhotoBackdrop,
    drawCutawayPanel,
    drawHexBolt,
    drawBrushedMetalCylinder,
    drawRealisticTank,
    drawAnalogPressureGauge,
    drawVolumetricFlame,
    drawVolumetricMistSpray,
    drawRealisticWaterSurface,
    drawOpticalSensorLens,
    drawMachinedValve,
    drawEditorialCalloutPin,
    hash1,
  };
})(typeof window !== 'undefined' ? window : globalThis);
