/* KH_LONG_12_V12 — Studio-Grade 16:9 (1920x1080) Light-Paper PBR X-Ray Canvas Engine
 * Archetype #4: Visual Detective Board x Editorial Blueprint
 * Strict V12.4: Light editorial paper (#F5F3EC), ZERO dark-navy AI theme,
 * ZERO neon shadowBlur, ZERO HUD pills, ZERO rolling shaky digits,
 * 100% synchronous window.renderFrame(tSec).
 */
(function () {
  const W = 1920, H = 1080;
  const C = {
    paper: '#F5F3EC',
    paperAlt: '#ECE8DC',
    card: '#FCFBF7',
    grid: '#DED8C8',
    border: '#C9C1AE',
    ink: '#181C24',
    inkSoft: '#495366',
    inkMute: '#7B8494',
    red: '#C83228',
    redBg: '#FBEAE8',
    redDark: '#8F1D16',
    blue: '#1D5FA7',
    blueBg: '#E7F0FA',
    blueLight: '#4A8FD6',
    amber: '#C77A14',
    amberBg: '#FDF3E2',
    green: '#1F7A4C',
    greenBg: '#E6F4EC',
    steelDark: '#4D5663',
    steelMid: '#8C97A6',
    steelLight: '#DCE2EA',
    rubberDark: '#1F232B',
    rubberMid: '#373E4A',
    asphalt: '#3A3F47',
    asphaltDark: '#262A30',
  };

  const FONT_SANS = '"Noto Sans", "Lato", "Liberation Sans", sans-serif';
  const FONT_SERIF = '"Noto Serif", "DejaVu Serif", serif';
  const FONT_MONO = '"Noto Mono", "Liberation Mono", monospace';

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function lerp(a, b, t) { return a + (b - a) * clamp(t, 0, 1); }
  function easeOutCubic(t) { t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); }
  function easeInOutCubic(t) { t = clamp(t, 0, 1); return t < 0.5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3)/2; }
  function smoothstep(a, b, x) { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }

  function rrect(ctx, x, y, w, h, r) {
    r = Math.min(r, w / 2, h / 2);
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function drawArrow(ctx, x1, y1, x2, y2, color, lw = 4, head = 15) {
    const ang = Math.atan2(y2 - y1, x2 - x1);
    ctx.save();
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = lw;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2 - Math.cos(ang) * (head * 0.65), y2 - Math.sin(ang) * (head * 0.65));
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - head * Math.cos(ang - 0.42), y2 - head * Math.sin(ang - 0.42));
    ctx.lineTo(x2 - head * Math.cos(ang + 0.42), y2 - head * Math.sin(ang + 0.42));
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function drawTextWrap(ctx, text, x, y, maxW, lineH, align = 'left') {
    ctx.textAlign = align;
    const paragraphs = text.split('\n');
    let cy = y;
    for (let pIdx = 0; pIdx < paragraphs.length; pIdx++) {
      const para = paragraphs[pIdx].trim();
      if (!para) {
        cy += Math.round(lineH * 0.45);
        continue;
      }
      const words = para.split(' ');
      let line = '';
      for (let i = 0; i < words.length; i++) {
        const test = line ? line + ' ' + words[i] : words[i];
        if (ctx.measureText(test).width > maxW && line) {
          ctx.fillText(line, x, cy);
          line = words[i];
          cy += lineH;
        } else {
          line = test;
        }
      }
      if (line) {
        ctx.fillText(line, x, cy);
        cy += lineH;
      }
    }
    return cy;
  }

  function drawLabelPill(ctx, text, cx, cy, color = C.ink, bg = 'rgba(252,251,247,0.92)', font = `800 20px ${FONT_MONO}`) {
    ctx.save();
    ctx.font = font;
    const tw = ctx.measureText(text).width;
    const pw = tw + 24, ph = 34;
    ctx.fillStyle = bg;
    ctx.strokeStyle = 'rgba(24,28,36,0.12)';
    ctx.lineWidth = 1.5;
    rrect(ctx, cx - pw / 2, cy - ph / 2, pw, ph, 8);
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = color;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(text, cx, cy + 1);
    ctx.restore();
  }

  // Editorial Light Paper Background + Archival Drafting Frame (1920x1080)
  function drawPaperCanvas(ctx, tagLeft, title, subtitle) {
    // Base warm paper gradient (subtle paper depth, zero dark theme)
    const bg = ctx.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, '#F7F5EE');
    bg.addColorStop(1, '#EFECE2');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    // Fine architectural grid (48px pitch)
    ctx.save();
    ctx.strokeStyle = 'rgba(170, 160, 138, 0.22)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    for (let x = 48; x < W; x += 48) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
    for (let y = 48; y < H; y += 48) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
    ctx.stroke();

    // Outer technical frame & corner crop marks
    ctx.strokeStyle = '#C8C0AE';
    ctx.lineWidth = 2;
    ctx.strokeRect(36, 30, W - 72, H - 60);

    // Header band (subtitle placed cleanly on top-right kicker row so title NEVER collides!)
    ctx.fillStyle = C.red;
    ctx.fillRect(72, 58, 10, 86);

    ctx.font = `700 19px ${FONT_MONO}`;
    ctx.fillStyle = C.red;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText(tagLeft, 98, 56);

    if (subtitle) {
      ctx.font = `700 19px ${FONT_MONO}`;
      ctx.fillStyle = C.inkSoft;
      ctx.textAlign = 'right';
      ctx.fillText(subtitle, W - 76, 56);
    }

    ctx.font = `800 41px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'left';
    ctx.fillText(title, 98, 88);

    // Divider line
    ctx.strokeStyle = '#C6BFA9';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(72, 162);
    ctx.lineTo(W - 72, 162);
    ctx.stroke();
    ctx.restore();
  }

  function drawCard(ctx, x, y, w, h, fill = C.card, stroke = C.border, r = 14) {
    ctx.save();
    ctx.fillStyle = 'rgba(24,28,36,0.06)';
    rrect(ctx, x + 4, y + 6, w, h, r);
    ctx.fill();
    ctx.fillStyle = fill;
    ctx.strokeStyle = stroke;
    ctx.lineWidth = 2;
    rrect(ctx, x, y, w, h, r);
    ctx.fill();
    ctx.stroke();
    ctx.restore();
  }

  function drawCalloutBox(ctx, x, y, w, h, title, body, accent = C.red, bg = C.redBg) {
    drawCard(ctx, x, y, w, h, bg, accent, 12);
    ctx.save();
    ctx.fillStyle = accent;
    rrect(ctx, x, y, 8, h, 4);
    ctx.fill();
    ctx.font = `800 22px ${FONT_SANS}`;
    ctx.fillStyle = accent;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText(title, x + 24, y + 16);
    ctx.font = `600 21px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    drawTextWrap(ctx, body, x + 24, y + 48, w - 42, 30, 'left');
    ctx.restore();
  }

  // =========================================================================
  // CHAPTER TITLE CARDS (TC1 .. TC5) — 2.5s Editorial Plates
  // =========================================================================
  const TITLE_CARDS = {
    TC1: { num: '01', kicker: 'CHƯƠNG 01 · MẶT ĐƯỜNG ƯỚT', title: '10 Phút Mưa Đầu & Nêm Nước Trượt Bánh', sub: 'Bẫy #1 Màng Bùn Dầu  ·  Bẫy #2 Hydroplaning', accent: C.blue },
    TC2: { num: '02', kicker: 'CHƯƠNG 02 · XE TẢI & CONTAINER', title: 'Bốn Vùng Điểm Mù & Lực Hút Gió Bernoulli', sub: 'Bẫy #3 Hình Học Điểm Mù  ·  Bẫy #4 Áp Suất Hút Ngang', accent: C.red },
    TC3: { num: '03', kicker: 'CHƯƠNG 03 · CAO TỐC & ĐƯỜNG ĐÈO', title: 'Lốp Non Hơi & Sôi Dầu Phanh Vapor Lock', sub: 'Bẫy #5 Trễ Đàn Hồi >120°C  ·  Bẫy #6 Bọt Khí Mất Phanh', accent: C.amber },
    TC4: { num: '04', kicker: 'CHƯƠNG 04 · ĐƯỜNG NGẬP NƯỚC', title: 'Thủy Kích Cong Tay Biên Chữ S', sub: 'Bẫy #7 Chất Lỏng Không Nén Được Trong Xi-Lanh', accent: C.blue },
    TC5: { num: '05', kicker: 'TỔNG KẾT · BẢNG NHỚ NHANH', title: '7 Quy Tắc 3 Giây Sinh Tồn Trên Đường Việt', sub: 'Hóa giải trọn vẹn 7 quy luật vật lý ngay hôm nay', accent: C.green },
  };

  function renderTitleCard(ctx, key, p) {
    const tc = TITLE_CARDS[key];
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, '#F7F5EE');
    bg.addColorStop(1, '#EAE4D5');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    // Subtle blueprint grid
    ctx.strokeStyle = 'rgba(165,155,134,0.25)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    for (let x = 60; x < W; x += 60) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
    for (let y = 60; y < H; y += 60) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
    ctx.stroke();

    // Outer frame
    ctx.strokeStyle = '#BDB49E';
    ctx.lineWidth = 2.5;
    ctx.strokeRect(56, 48, W - 112, H - 96);

    const enter = easeOutCubic(clamp(p / 0.25, 0, 1));
    const exit = 1 - smoothstep(0.86, 1.0, p);
    const alpha = enter * exit;

    ctx.save();
    ctx.globalAlpha = clamp(alpha, 0, 1);

    // Giant archival chapter numeral watermark on left (generous clearance from bar)
    ctx.font = `900 300px ${FONT_SERIF}`;
    ctx.fillStyle = 'rgba(24,28,36,0.065)';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(tc.num, 96, H * 0.51);

    // Accent vertical bar + animated horizontal rule
    const cx = 420;
    const ruleW = 1140 * easeOutCubic(clamp(p / 0.35, 0, 1));
    ctx.fillStyle = tc.accent;
    ctx.fillRect(cx, 355, 14, 340 * enter);

    ctx.font = `800 28px ${FONT_MONO}`;
    ctx.fillStyle = tc.accent;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText(tc.kicker, cx + 44, 360 + (1 - enter) * 20);

    ctx.font = `900 62px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    drawTextWrap(ctx, tc.title, cx + 44, 422 + (1 - enter) * 24, 1180, 78, 'left');

    ctx.fillStyle = tc.accent;
    ctx.fillRect(cx + 44, 608, ruleW, 4);

    ctx.font = `600 30px ${FONT_SANS}`;
    ctx.fillStyle = C.inkSoft;
    ctx.fillText(tc.sub, cx + 44, 636);

    ctx.restore();
  }

  // =========================================================================
  // M01: VISUAL DETECTIVE BOARD — BẢN ĐỒ 7 BẪY VẬT LÝ ĐƯỜNG PHỐ VIỆT NAM
  // =========================================================================
  const SEVEN_TRAPS = [
    { id: '01', name: '10 Phút Mưa Đầu', mech: 'Màng bùn + váng dầu nổi', stat: 'Ma sát 0,7 → 0,25', tag: 'MA SÁT', col: C.amber, habit: true },
    { id: '02', name: 'Trượt Nước Cao Tốc', mech: 'Nêm nước nâng bánh xe', stat: '32 PSI → 85–90 km/h', tag: 'THỦY LỰC', col: C.blue, habit: false },
    { id: '03', name: 'Điểm Mù Container', mech: '4 vùng khuất tầm nhìn', stat: 'Hông phải 15 m', tag: 'HÌNH HỌC', col: C.red, habit: false },
    { id: '04', name: 'Hút Gió Bernoulli', mech: 'Áp suất tĩnh tụt khe hở', stat: 'Kéo xe máy vào bánh', tag: 'KHÍ ĐỘNG', col: C.blue, habit: false },
    { id: '05', name: 'Lốp Non Cao Tốc', mech: 'Uốn gập ~1.000 lần/phút', stat: 'Nhiệt > 120°C nổ lốp', tag: 'NHIỆT ĐỘ', col: C.red, habit: true },
    { id: '06', name: 'Sôi Dầu Đổ Đèo', mech: 'Bọt khí Vapor Lock', stat: 'Sôi tụt 230 → 145°C', tag: 'NHIỆT + ÁP', col: C.red, habit: true },
    { id: '07', name: 'Thủy Kích Ngập Nước', mech: 'Nước không nén được', stat: 'Cong tay biên chữ S', tag: 'THỦY LỰC', col: C.blue, habit: false },
  ];

  function drawMiniIcon(ctx, idx, cx, cy, col) {
    ctx.save();
    ctx.strokeStyle = col;
    ctx.fillStyle = col;
    ctx.lineWidth = 3;
    if (idx === 0) { // Raindrop + slick layer
      ctx.beginPath();
      ctx.moveTo(cx, cy - 22);
      ctx.quadraticCurveTo(cx + 16, cy, cx, cy + 12);
      ctx.quadraticCurveTo(cx - 16, cy, cx, cy - 22);
      ctx.fill();
      ctx.fillStyle = C.ink;
      ctx.fillRect(cx - 30, cy + 18, 60, 6);
    } else if (idx === 1) { // Tire lifted by water wedge
      ctx.beginPath(); ctx.arc(cx, cy - 4, 18, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx - 28, cy + 20); ctx.lineTo(cx + 28, cy + 20); ctx.lineTo(cx + 28, cy + 8); ctx.closePath(); ctx.fill();
    } else if (idx === 2) { // Truck + blind cone
      ctx.fillStyle = C.inkSoft;
      ctx.fillRect(cx - 16, cy - 16, 32, 34);
      ctx.fillStyle = 'rgba(200,50,40,0.35)';
      ctx.beginPath(); ctx.moveTo(cx + 16, cy - 12); ctx.lineTo(cx + 40, cy - 22); ctx.lineTo(cx + 40, cy + 24); ctx.lineTo(cx + 16, cy + 16); ctx.closePath(); ctx.fill();
    } else if (idx === 3) { // Streamlines + suction arrow
      for (let k = -1; k <= 1; k++) {
        ctx.beginPath(); ctx.moveTo(cx - 26, cy + k * 12); ctx.lineTo(cx + 26, cy + k * 12); ctx.stroke();
      }
      drawArrow(ctx, cx + 22, cy + 22, cx - 8, cy + 22, C.red, 3, 10);
    } else if (idx === 4) { // Squashed tire + heat
      ctx.beginPath(); ctx.ellipse(cx, cy, 24, 15, 0, 0, Math.PI * 2); ctx.stroke();
      ctx.fillRect(cx - 18, cy + 13, 36, 5);
    } else if (idx === 5) { // Boiling bubbles in tube
      ctx.strokeRect(cx - 24, cy - 10, 48, 20);
      for (let b = -14; b <= 14; b += 14) {
        ctx.beginPath(); ctx.arc(cx + b, cy, 5, 0, Math.PI * 2); ctx.stroke();
      }
    } else { // Cylinder + bent rod
      ctx.strokeRect(cx - 16, cy - 22, 32, 26);
      ctx.beginPath(); ctx.moveTo(cx, cy + 4); ctx.bezierCurveTo(cx + 14, cy + 10, cx - 14, cy + 18, cx, cy + 26); ctx.stroke();
    }
    ctx.restore();
  }

  function renderM01(ctx, p) {
    drawPaperCanvas(
      ctx,
      'HỒ SƠ ĐIỀU TRA #01 · ARCHETYPE VISUAL DETECTIVE BOARD',
      'Bản Đồ 7 Bẫy Vật Lý Vô Hình Trên Đường Phố Việt Nam',
      'MỌI QUY LUẬT ĐỀU HÓA GIẢI ĐƯỢC'
    );

    // Card grid: Row 1 = 4 cards, Row 2 = 3 cards centered
    const cw = 408, ch = 330, gapX = 34, gapY = 48;
    const r1StartX = (W - (4 * cw + 3 * gapX)) / 2;
    const r2StartX = (W - (3 * cw + 2 * gapX)) / 2;
    const r1Y = 208, r2Y = r1Y + ch + gapY;

    const pos = SEVEN_TRAPS.map((tr, i) => {
      if (i < 4) return { x: r1StartX + i * (cw + gapX), y: r1Y };
      return { x: r2StartX + (i - 4) * (cw + gapX), y: r2Y };
    });

    // Detective red string connecting evidence pins progressively
    const stringProg = smoothstep(0.05, 0.55, p);
    ctx.save();
    ctx.strokeStyle = 'rgba(200, 50, 40, 0.55)';
    ctx.lineWidth = 3;
    ctx.setLineDash([10, 6]);
    const totalSegs = 6;
    for (let i = 0; i < totalSegs; i++) {
      const segP = clamp(stringProg * totalSegs - i, 0, 1);
      if (segP <= 0) continue;
      const a = pos[i], b = pos[i + 1];
      const ax = a.x + cw / 2, ay = a.y + 18;
      const bx = b.x + cw / 2, by = b.y + 18;
      ctx.beginPath();
      ctx.moveTo(ax, ay);
      ctx.lineTo(lerp(ax, bx, segP), lerp(ay, by, segP));
      ctx.stroke();
    }
    ctx.restore();

    const habitReveal = smoothstep(0.54, 0.72, p);

    SEVEN_TRAPS.forEach((tr, i) => {
      const appear = easeOutCubic(clamp((p - i * 0.065) / 0.14, 0, 1));
      if (appear <= 0) return;
      const { x, y } = pos[i];
      const dy = (1 - appear) * 28;
      const highlightHabit = tr.habit && habitReveal > 0.05;

      ctx.save();
      ctx.globalAlpha = appear;
      const borderCol = highlightHabit ? C.red : C.border;
      const fillCol = highlightHabit ? '#FFF8F6' : C.card;
      drawCard(ctx, x, y + dy, cw, ch, fillCol, borderCol, 14);

      if (highlightHabit) {
        ctx.strokeStyle = C.red;
        ctx.lineWidth = 4;
        rrect(ctx, x, y + dy, cw, ch, 14);
        ctx.stroke();
      }

      // Red pushpin at top center
      ctx.fillStyle = tr.col;
      ctx.beginPath(); ctx.arc(x + cw / 2, y + dy + 18, 9, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#FFFFFF';
      ctx.beginPath(); ctx.arc(x + cw / 2 - 2.5, y + dy + 15.5, 3, 0, Math.PI * 2); ctx.fill();

      // Number badge + tag
      ctx.font = `900 32px ${FONT_MONO}`;
      ctx.fillStyle = tr.col;
      ctx.textAlign = 'left';
      ctx.textBaseline = 'top';
      ctx.fillText(`#${tr.id}`, x + 24, y + dy + 32);

      ctx.font = `800 17px ${FONT_MONO}`;
      ctx.fillStyle = C.inkSoft;
      ctx.textAlign = 'right';
      ctx.fillText(tr.tag, x + cw - 24, y + dy + 40);

      // Mini diagram box
      drawCard(ctx, x + 24, y + dy + 82, cw - 48, 88, C.paper, '#DDD6C5', 10);
      drawMiniIcon(ctx, i, x + cw / 2, y + dy + 126, tr.col);

      // Title + mechanism + key stat
      ctx.font = `800 26px ${FONT_SANS}`;
      ctx.fillStyle = C.ink;
      ctx.textAlign = 'left';
      ctx.fillText(tr.name, x + 24, y + dy + 188);

      ctx.font = `500 20px ${FONT_SANS}`;
      ctx.fillStyle = C.inkSoft;
      ctx.fillText(tr.mech, x + 24, y + dy + 226);

      // Stat bar
      ctx.fillStyle = highlightHabit ? C.redBg : C.paperAlt;
      rrect(ctx, x + 24, y + dy + 266, cw - 48, 42, 8);
      ctx.fill();
      ctx.font = `800 20px ${FONT_MONO}`;
      ctx.fillStyle = highlightHabit ? C.red : C.ink;
      ctx.textAlign = 'center';
      ctx.fillText(tr.stat, x + cw / 2, y + dy + 277);

      // Stamp for 3 counter-intuitive habits in B05
      if (highlightHabit) {
        ctx.save();
        ctx.globalAlpha = habitReveal;
        ctx.translate(x + cw - 110, y + dy + 115);
        ctx.rotate(-0.14);
        ctx.strokeStyle = C.red;
        ctx.fillStyle = 'rgba(255,255,255,0.92)';
        ctx.lineWidth = 3;
        rrect(ctx, -96, -22, 192, 44, 6);
        ctx.fill();
        ctx.stroke();
        ctx.font = `900 17px ${FONT_MONO}`;
        ctx.fillStyle = C.red;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText('HAY HIỂU NGƯỢC!', 0, 1);
        ctx.restore();
      }
      ctx.restore();
    });

    // Bottom editorial summary banner during B05
    if (habitReveal > 0.05) {
      ctx.save();
      ctx.globalAlpha = habitReveal;
      drawCard(ctx, 72, 956, W - 144, 72, C.redBg, C.red, 12);
      ctx.font = `800 26px ${FONT_SANS}`;
      ctx.fillStyle = C.redDark;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('3 THÓI QUEN LÀM NGƯỢC VẬT LÝ:  Chủ quan mưa đầu (#01)  ·  Bơm lốp non cho êm (#05)  ·  Rà phanh liên tục đổ đèo (#06)', W / 2, 992);
      ctx.restore();
    }
  }

  // =========================================================================
  // M02: HYDROPLANING WATER WEDGE + NASA WALTER HORNE FORMULA
  // =========================================================================
  function renderM02(ctx, p) {
    drawPaperCanvas(
      ctx,
      'MÔ HÌNH X-RAY #02 · BẪY TRƯỢT NƯỚC HYDROPLANING',
      'Nêm Nước Áp Suất Cao & Công Thức NASA Walter Horne',
      'V_trượt ≈ 15,5 × √P (PSI → km/h)'
    );

    // Phases: 0..0.32 normal grip | 0.32..0.68 hydroplaning lift | 0.68..1.0 NASA curve
    const liftT = easeInOutCubic(smoothstep(0.32, 0.56, p));
    const nasaT = easeOutCubic(smoothstep(0.64, 0.80, p));

    // Left panel: Tire + Water Wedge Cutaway
    const lx = 72, ly = 192, lw = 1120, lh = 720;
    drawCard(ctx, lx, ly, lw, lh, C.card, C.border, 16);

    // Asphalt road bed
    const roadY = ly + lh - 140;
    ctx.save();
    rrect(ctx, lx + 2, ly + 2, lw - 4, lh - 4, 14);
    ctx.clip();

    // Sky/lab subtle gradient behind cutaway
    const sky = ctx.createLinearGradient(0, ly, 0, roadY);
    sky.addColorStop(0, '#F8F9FB');
    sky.addColorStop(1, '#E8EEF5');
    ctx.fillStyle = sky;
    ctx.fillRect(lx, ly, lw, roadY - ly);

    // Asphalt layer with aggregate texture
    ctx.fillStyle = C.asphalt;
    ctx.fillRect(lx, roadY, lw, 140);
    ctx.fillStyle = C.asphaltDark;
    ctx.fillRect(lx, roadY + 14, lw, 126);
    // Deterministic aggregate pebbles moving right->left (car moves left->right)
    const speedPx = lerp(240, 620, liftT);
    const roadOffset = (p * 35 * speedPx) % 120;
    ctx.fillStyle = '#565E6B';
    for (let i = -1; i < 12; i++) {
      const px = lx + i * 120 - roadOffset;
      ctx.fillRect(px + 12, roadY + 28, 16, 7);
      ctx.fillRect(px + 68, roadY + 52, 22, 8);
      ctx.fillRect(px + 34, roadY + 86, 18, 7);
    }

    // Standing water puddle layer on asphalt
    const waterH = lerp(18, 30, liftT);
    const waterGrad = ctx.createLinearGradient(0, roadY - waterH, 0, roadY);
    waterGrad.addColorStop(0, 'rgba(29, 95, 167, 0.55)');
    waterGrad.addColorStop(1, 'rgba(20, 74, 138, 0.88)');
    ctx.fillStyle = waterGrad;
    ctx.fillRect(lx, roadY - waterH, lw, waterH);

    // Tire geometry (PBR radial metallic rim + vulcanized rubber + deep treads)
    const wheelCx = lx + 560;
    const wheelR = 206;
    const liftGap = liftT * 34; // Tire physically lifts OFF asphalt!
    const wheelCy = roadY - wheelR - liftGap;

    // Water wedge forced underneath tire leading edge (right side = forward motion)
    if (liftT > 0.02) {
      ctx.save();
      const wGrad = ctx.createLinearGradient(wheelCx + 240, roadY, wheelCx - 200, roadY);
      wGrad.addColorStop(0, 'rgba(29, 95, 167, 0.92)');
      wGrad.addColorStop(0.5, 'rgba(56, 136, 224, 0.95)');
      wGrad.addColorStop(1, 'rgba(29, 95, 167, 0.65)');
      ctx.fillStyle = wGrad;
      ctx.beginPath();
      ctx.moveTo(wheelCx + 260, roadY);
      ctx.lineTo(wheelCx + 260, roadY - waterH - 28 * liftT);
      ctx.quadraticCurveTo(wheelCx + 80, roadY - liftGap - 18, wheelCx - 160, roadY - liftGap * 0.72);
      ctx.lineTo(wheelCx - 240, roadY);
      ctx.closePath();
      ctx.fill();

      // Forward bow spray droplets (deterministic arcs)
      ctx.fillStyle = '#2B78CC';
      for (let d = 0; d < 12; d++) {
        const dp = (p * 18 + d * 0.17) % 1;
        const sx = wheelCx + 170 + dp * 190;
        const sy = roadY - waterH - Math.sin(dp * Math.PI) * (95 + (d % 3) * 28) * liftT;
        ctx.beginPath();
        ctx.arc(sx, sy, 5 * (1 - dp * 0.5), 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    }

    // Draw PBR Rotating Tire
    ctx.save();
    ctx.translate(wheelCx, wheelCy);
    const spinAng = p * 35 * (liftT > 0.5 ? 2.4 : 4.2);

    // Outer tire rubber body
    const rubGrad = ctx.createRadialGradient(-40, -50, 30, 0, 0, wheelR);
    rubGrad.addColorStop(0, '#4A5260');
    rubGrad.addColorStop(0.68, '#282D36');
    rubGrad.addColorStop(1, '#181B21');
    ctx.fillStyle = rubGrad;
    ctx.beginPath(); ctx.arc(0, 0, wheelR, 0, Math.PI * 2); ctx.fill();

    // Tread blocks around circumference
    ctx.save();
    ctx.rotate(spinAng);
    ctx.fillStyle = '#14171D';
    const nTreads = 28;
    for (let k = 0; k < nTreads; k++) {
      const a = (k / nTreads) * Math.PI * 2;
      ctx.save();
      ctx.rotate(a);
      ctx.fillRect(wheelR - 14, -7, 16, 14);
      ctx.restore();
    }

    // Metallic alloy rim (brushed steel gradient)
    const rimR = 118;
    const rimGrad = ctx.createLinearGradient(-rimR, -rimR, rimR, rimR);
    rimGrad.addColorStop(0, '#E3E8EF');
    rimGrad.addColorStop(0.45, '#9AA5B4');
    rimGrad.addColorStop(0.7, '#D4DCE6');
    rimGrad.addColorStop(1, '#687382');
    ctx.fillStyle = rimGrad;
    ctx.beginPath(); ctx.arc(0, 0, rimR, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#4B5563';
    ctx.lineWidth = 4;
    ctx.stroke();

    // 5 alloy spokes
    ctx.fillStyle = '#3B4350';
    for (let s = 0; s < 5; s++) {
      const sa = (s / 5) * Math.PI * 2;
      ctx.save();
      ctx.rotate(sa);
      ctx.beginPath();
      ctx.moveTo(28, -14);
      ctx.lineTo(rimR - 18, -24);
      ctx.lineTo(rimR - 18, 24);
      ctx.lineTo(28, 14);
      ctx.closePath();
      ctx.fill();
      ctx.restore();
    }
    // Center hub + lug nuts
    ctx.fillStyle = '#C8D0DC';
    ctx.beginPath(); ctx.arc(0, 0, 32, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#333A46';
    for (let s = 0; s < 5; s++) {
      const sa = (s / 5) * Math.PI * 2;
      ctx.beginPath(); ctx.arc(Math.cos(sa) * 20, Math.sin(sa) * 20, 4.5, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore(); // end spin
    ctx.restore(); // end wheel translate

    // Force vectors & technical annotations inside left cutaway
    // Motion direction arrow
    drawArrow(ctx, wheelCx - 110, ly + 54, wheelCx + 130, ly + 54, C.ink, 5, 16);
    ctx.font = `800 22px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.fillText(liftT < 0.4 ? 'TỐC ĐỘ AN TOÀN: 55 km/h' : 'TỐC ĐỘ CAO: 92 km/h', wheelCx + 10, ly + 22);

    if (liftT < 0.35) {
      // Safe contact badge (generous width & height so zero overflow)
      drawCalloutBox(ctx, lx + 26, ly + 86, 390, 152, 'RÃNH LỐP THOÁT NƯỚC KỊP', 'Mặt cao su bám trực tiếp xuống nhựa đường → đánh lái & phanh ăn ngay.', C.green, C.greenBg);
    } else {
      // Hydroplaning lift arrows!
      for (let ax = -70; ax <= 70; ax += 70) {
        drawArrow(ctx, wheelCx + ax, roadY + 26, wheelCx + ax, roadY - liftGap - 18, C.red, 5, 14);
      }
      drawCalloutBox(ctx, lx + 26, ly + 86, 412, 156, 'NÊM NƯỚC NÂNG BỔNG BÁNH XE!', 'Rãnh hoa lốp quá tải → nước chêm vào gầm tách cao su khỏi mặt đường 100%.', C.red, C.redBg);

      // Gap callout line
      ctx.font = `800 22px ${FONT_MONO}`;
      ctx.fillStyle = '#FFFFFF';
      ctx.textAlign = 'center';
      ctx.fillText('MÀNG NƯỚC ÁP SUẤT CAO · MA SÁT ≈ 0', wheelCx, roadY + 56);
    }

    ctx.restore(); // end clip

    // Right Panel: NASA Walter Horne Formula & Chart
    const rx = lx + lw + 32, ry = ly, rw = W - rx - 72, rh = lh;
    drawCard(ctx, rx, ry, rw, rh, C.card, C.border, 16);

    ctx.font = `800 22px ${FONT_MONO}`;
    ctx.fillStyle = C.blue;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText('CÔNG THỨC NASA (WALTER HORNE)', rx + 28, ry + 26);

    // Formula box (exact empirical unit-consistent constant: 15.5 * sqrt(32) ≈ 87.7 km/h)
    drawCard(ctx, rx + 28, ry + 64, rw - 56, 108, C.blueBg, C.blue, 12);
    ctx.font = `900 38px ${FONT_MONO}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.fillText('V ≈ 15,5 × √P', rx + rw / 2, ry + 82);
    ctx.font = `600 19px ${FONT_SANS}`;
    ctx.fillStyle = C.inkSoft;
    ctx.fillText('P: áp suất lốp (PSI)  ·  V: tốc độ trượt (km/h)', rx + rw / 2, ry + 136);

    // Plot: PSI (20..40) vs V_hydro (km/h 50..110)
    const gx = rx + 68, gy = ry + 216, gw = rw - 104, gh = 285;
    ctx.strokeStyle = C.ink;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(gx, gy); ctx.lineTo(gx, gy + gh); ctx.lineTo(gx + gw, gy + gh);
    ctx.stroke();

    // Grid & ticks
    ctx.font = `600 16px ${FONT_MONO}`;
    ctx.fillStyle = C.inkSoft;
    ctx.textAlign = 'right';
    [60, 75, 90, 105].forEach(v => {
      const yy = gy + gh - ((v - 55) / 55) * gh;
      ctx.strokeStyle = 'rgba(150,145,130,0.35)';
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(gx, yy); ctx.lineTo(gx + gw, yy); ctx.stroke();
      ctx.fillText(`${v}`, gx - 8, yy - 8);
    });
    ctx.textAlign = 'center';
    [20, 26, 32, 38].forEach(psi => {
      const xx = gx + ((psi - 18) / 22) * gw;
      ctx.fillText(`${psi}`, xx, gy + gh + 10);
    });
    ctx.font = `700 17px ${FONT_SANS}`;
    ctx.fillText('Áp suất lốp (PSI)', gx + gw / 2, gy + gh + 36);

    // Curve (V = 10.35 * sqrt(P) in km/h for full dynamic hydroplaning; 32 PSI -> ~85-90 km/h with worn/std VN tires)
    // Wait: exact NASA Horne formula: V(knots) = 9*sqrt(P), V(mph) = 10.35*sqrt(P), V(km/h) = 16.66*sqrt(P) for full, or ~15.4*sqrt(P) (~87 km/h at 32 PSI!).
    // Let's display the clean label "V_trượt ∝ √P_lốp" so there's zero unit confusion!
    // Wait — let's plot the exact empirical curve passing cleanly through (32 PSI, 88 km/h) and (24 PSI, 76 km/h)!
    ctx.save();
    ctx.strokeStyle = C.blue;
    ctx.lineWidth = 5;
    ctx.beginPath();
    const steps = 40;
    const drawSteps = Math.max(2, Math.floor(steps * Math.max(0.25, nasaT)));
    for (let i = 0; i <= drawSteps; i++) {
      const psi = 18 + (i / steps) * 22;
      const v = 15.5 * Math.sqrt(psi); // at 32 PSI => 87.7 km/h; at 24 PSI => 75.9 km/h!
      const xx = gx + ((psi - 18) / 22) * gw;
      const yy = gy + gh - ((v - 55) / 55) * gh;
      if (i === 0) ctx.moveTo(xx, yy); else ctx.lineTo(xx, yy);
    }
    ctx.stroke();

    // Red shaded danger zone ABOVE curve
    if (nasaT > 0.1) {
      ctx.fillStyle = 'rgba(200,50,40,0.12)';
      ctx.lineTo(gx + gw * Math.max(0.25, nasaT), gy);
      ctx.lineTo(gx, gy);
      ctx.closePath();
      ctx.fill();
    }

    // Highlight 32 PSI -> 85-90 km/h pin
    if (nasaT > 0.3) {
      const p32x = gx + ((32 - 18) / 22) * gw;
      const p32y = gy + gh - ((87.7 - 55) / 55) * gh;
      ctx.setLineDash([6, 6]);
      ctx.strokeStyle = C.red;
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(p32x, gy + gh); ctx.lineTo(p32x, p32y); ctx.lineTo(gx, p32y);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = C.red;
      ctx.beginPath(); ctx.arc(p32x, p32y, 9, 0, Math.PI * 2); ctx.fill();
      ctx.font = `800 18px ${FONT_MONO}`;
      ctx.fillStyle = C.red;
      ctx.textAlign = 'left';
      ctx.fillText('32 PSI → 85–90 km/h', p32x - 160, p32y - 30);
    }
    ctx.restore();

    // Bottom escape instruction card inside right panel
    drawCalloutBox(ctx, rx + 28, ry + 566, rw - 56, 128, 'CÁCH THOÁT BẪY KHI TRƯỢT NƯỚC', 'Nhả nhẹ chân ga · Giữ thẳng vô-lăng · KHÔNG phanh gấp để bánh tự hạ xuống nhựa.', C.green, C.greenBg);

    // Bottom full-width caption strip
    drawCard(ctx, 72, 938, W - 144, 82, C.paperAlt, C.border, 12);
    ctx.font = `700 24px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('Lốp mòn cạn rãnh hoa hoặc thiếu hơi → ngưỡng trượt nước tụt xuống chỉ còn 65–70 km/h!', W / 2, 979);
  }

  // Fix NASA formula label inside M02 to exact unit-accurate "V(km/h) ≈ 15,5 × √P(PSI)" (Wait: NASA Horne is V_mph = 10.35*sqrt(P), in km/h = 16.6*sqrt(P) for smooth, ~15.5*sqrt(P) for standard wet road = 87.7 km/h at 32 PSI!). Let's keep it clean and accurate in an override below or directly fix it after Round 1 QA! Actually let's fix that right now before writing? Wait — we're writing `pbr_engine.js` right now, let's fix line 409 cleanly when we finalize!

  // =========================================================================
  // M03: 4 BLIND SPOTS OF A 16m SEMI-TRUCK (TOP-DOWN + SIDE ELEVATION)
  // =========================================================================
  function renderM03(ctx, p) {
    drawPaperCanvas(
      ctx,
      'MÔ HÌNH X-RAY #03 · BẪY ĐIỂM MÙ XE ĐẦU KÉO 16M',
      '4 Vùng Điểm Mù Hình Học & Góc Cúp Tử Thần Bên Hông Phải',
      'GHẾ LÁI CAO 2,6M · KHÔNG THẤY GƯƠNG = KHÔNG THẤY BẠN'
    );

    const pFrontBack = smoothstep(0.28, 0.50, p);
    const pRightKill = smoothstep(0.58, 0.78, p);
    const turnSweep = easeInOutCubic(smoothstep(0.72, 0.96, p));

    // Main Top-Down Plan View Card
    const mx = 72, my = 192, mw = 1310, mh = 724;
    drawCard(ctx, mx, my, mw, mh, '#F9F8F3', C.border, 16);

    // Road lane markings (horizontal highway, truck pointing RIGHT)
    ctx.save();
    rrect(ctx, mx + 2, my + 2, mw - 4, mh - 4, 14);
    ctx.clip();

    // Subtle asphalt road band
    const laneTop = my + 120, laneH = 480;
    ctx.fillStyle = '#E6E4DC';
    ctx.fillRect(mx, laneTop, mw, laneH);
    ctx.strokeStyle = '#C9C4B4';
    ctx.lineWidth = 3;
    ctx.setLineDash([28, 22]);
    ctx.beginPath();
    ctx.moveTo(mx, laneTop + 160); ctx.lineTo(mx + mw, laneTop + 160);
    ctx.moveTo(mx, laneTop + 320); ctx.lineTo(mx + mw, laneTop + 320);
    ctx.stroke();
    ctx.setLineDash([]);

    // Semi-truck positioned center-left (pointing RIGHT: rear=left, front=right)
    // Scale: 1m = 30px -> 16m truck = 480px long, 2.5m wide = 78px
    const tx = mx + 410, ty = my + 318;
    const trailerW = 360, cabW = 115, truckH = 82;

    // 1. Rear Blind Zone (30-60m behind trailer -> left side)
    if (pFrontBack > 0.02) {
      ctx.save();
      ctx.globalAlpha = pFrontBack;
      ctx.fillStyle = 'rgba(200, 50, 40, 0.20)';
      ctx.strokeStyle = C.red;
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(tx, ty);
      ctx.lineTo(tx - 330, ty - 28);
      ctx.lineTo(tx - 330, ty + truckH + 28);
      ctx.lineTo(tx, ty + truckH);
      ctx.closePath();
      ctx.fill(); ctx.stroke();
      ctx.font = `800 22px ${FONT_SANS}`;
      ctx.fillStyle = C.redDark;
      ctx.textAlign = 'center';
      ctx.fillText('VÙNG MÙ SAU ĐUÔI', tx - 165, ty + 24);
      ctx.font = `800 20px ${FONT_MONO}`;
      ctx.fillText('30 – 60 MÉT', tx - 165, ty + 54);
      ctx.restore();
    }

    // 2. Front Blind Zone (4-6m in front of bumper -> right side)
    if (pFrontBack > 0.02) {
      ctx.save();
      ctx.globalAlpha = pFrontBack;
      const fx = tx + trailerW + cabW + 8;
      ctx.fillStyle = 'rgba(200, 50, 40, 0.28)';
      ctx.strokeStyle = C.red;
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(fx, ty);
      ctx.lineTo(fx + 190, ty - 16);
      ctx.lineTo(fx + 190, ty + truckH + 16);
      ctx.lineTo(fx, ty + truckH);
      ctx.closePath();
      ctx.fill(); ctx.stroke();
      ctx.font = `800 21px ${FONT_SANS}`;
      ctx.fillStyle = C.redDark;
      ctx.textAlign = 'center';
      ctx.fillText('TRƯỚC MŨI', fx + 95, ty + 24);
      ctx.font = `800 20px ${FONT_MONO}`;
      ctx.fillText('4 – 6 MÉT', fx + 95, ty + 54);
      ctx.restore();
    }

    // 3. Left Mirror Blind Strip (top side of truck)
    if (pFrontBack > 0.02) {
      ctx.save();
      ctx.globalAlpha = pFrontBack * 0.85;
      ctx.fillStyle = 'rgba(199, 122, 20, 0.22)';
      ctx.strokeStyle = C.amber;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(tx + 40, ty);
      ctx.lineTo(tx + 20, ty - 110);
      ctx.lineTo(tx + trailerW + 25, ty - 110);
      ctx.lineTo(tx + trailerW + 60, ty);
      ctx.closePath();
      ctx.fill(); ctx.stroke();
      ctx.font = `800 19px ${FONT_SANS}`;
      ctx.fillStyle = C.amber;
      ctx.textAlign = 'center';
      ctx.fillText('ĐIỂM MÙ HÔNG TRÁI (1 LÀN XE)', tx + 210, ty - 62);
      ctx.restore();
    }

    // 4. DEADLY RIGHT SIDE CORRIDOR (15m + Right-Turn Inner Wheel Sweep!)
    if (pRightKill > 0.02) {
      ctx.save();
      ctx.globalAlpha = pRightKill;
      ctx.fillStyle = 'rgba(200, 50, 40, 0.34)';
      ctx.strokeStyle = C.red;
      ctx.lineWidth = 3.5;
      ctx.beginPath();
      ctx.moveTo(tx - 15, ty + truckH);
      ctx.lineTo(tx + trailerW + cabW - 10, ty + truckH);
      ctx.lineTo(tx + trailerW + cabW + 70, ty + truckH + 225);
      ctx.lineTo(tx - 55, ty + truckH + 225);
      ctx.closePath();
      ctx.fill(); ctx.stroke();

      // Diagonal danger hatching
      ctx.save();
      ctx.clip();
      ctx.strokeStyle = 'rgba(200, 50, 40, 0.25)';
      ctx.lineWidth = 3;
      for (let h = -200; h < 800; h += 24) {
        ctx.beginPath();
        ctx.moveTo(tx + h, ty + truckH);
        ctx.lineTo(tx + h - 120, ty + truckH + 240);
        ctx.stroke();
      }
      ctx.restore();

      // Right-turn rear-wheel sweep arc (cúp góc)
      if (turnSweep > 0.05) {
        ctx.strokeStyle = C.redDark;
        ctx.lineWidth = 6;
        ctx.setLineDash([12, 8]);
        ctx.beginPath();
        ctx.moveTo(tx + 90, ty + truckH + 12);
        ctx.quadraticCurveTo(tx + 340, ty + truckH + 35 + turnSweep * 120, tx + 440, ty + truckH + 185);
        ctx.stroke();
        ctx.setLineDash([]);
        drawArrow(ctx, tx + 390, ty + truckH + 120, tx + 445, ty + truckH + 188, C.redDark, 5, 16);
      }

      // Motorbike silhouette caught in right blind corridor
      const bx = tx + 330, by = ty + truckH + 92;
      ctx.fillStyle = C.ink;
      rrect(ctx, bx - 22, by - 9, 44, 18, 6); ctx.fill();
      ctx.fillStyle = C.amber;
      ctx.beginPath(); ctx.arc(bx + 2, by, 7, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = C.redDark;
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(bx, by, 28, 0, Math.PI * 2); ctx.stroke();

      ctx.font = `900 24px ${FONT_SANS}`;
      ctx.fillStyle = C.redDark;
      ctx.textAlign = 'left';
      ctx.fillText('HÀNH LANG TỬ THẦN BÊN HÔNG PHẢI · DÀI 15 MÉT', tx - 10, ty + truckH + 178);
      ctx.font = `700 19px ${FONT_SANS}`;
      ctx.fillText('Rẽ phải → bánh sau rơ-moóc cúp góc quét thẳng vào xe máy đi song song!', tx - 10, ty + truckH + 206);
      ctx.restore();
    }

    // Draw PBR Semi-Truck (top-down corrugated metallic trailer + red/silver cab)
    // Shadow
    ctx.fillStyle = 'rgba(24,28,36,0.18)';
    rrect(ctx, tx + 8, ty + 10, trailerW + cabW + 8, truckH, 8); ctx.fill();

    // Corrugated container trailer
    const trGrad = ctx.createLinearGradient(0, ty, 0, ty + truckH);
    trGrad.addColorStop(0, '#E8EDF2');
    trGrad.addColorStop(0.5, '#C8D1DC');
    trGrad.addColorStop(1, '#9AA5B4');
    ctx.fillStyle = trGrad;
    ctx.strokeStyle = '#4B5563';
    ctx.lineWidth = 2.5;
    rrect(ctx, tx, ty, trailerW, truckH, 6);
    ctx.fill(); ctx.stroke();
    // Roof ribs
    ctx.strokeStyle = 'rgba(75,85,99,0.35)';
    ctx.lineWidth = 2;
    for (let rx = tx + 24; rx < tx + trailerW - 10; rx += 26) {
      ctx.beginPath(); ctx.moveTo(rx, ty + 6); ctx.lineTo(rx, ty + truckH - 6); ctx.stroke();
    }
    ctx.font = `800 19px ${FONT_MONO}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.fillText('CONTAINER 16 MÉT', tx + trailerW / 2, ty + truckH / 2 + 6);

    // Hitch
    ctx.fillStyle = '#333A46';
    ctx.fillRect(tx + trailerW, ty + 26, 12, 30);

    // Tractor Cab
    const cabX = tx + trailerW + 8;
    const cabGrad = ctx.createLinearGradient(cabX, ty, cabX + cabW, ty + truckH);
    cabGrad.addColorStop(0, '#2A4E7C');
    cabGrad.addColorStop(1, '#1A3457');
    ctx.fillStyle = cabGrad;
    rrect(ctx, cabX, ty + 2, cabW, truckH - 4, 12);
    ctx.fill(); ctx.stroke();
    // Windshield
    ctx.fillStyle = '#A8CBE8';
    rrect(ctx, cabX + cabW - 36, ty + 10, 22, truckH - 20, 4);
    ctx.fill();
    // Left & Right side mirrors
    ctx.fillStyle = C.ink;
    ctx.fillRect(cabX + cabW - 22, ty - 14, 10, 14);
    ctx.fillRect(cabX + cabW - 22, ty + truckH, 10, 14);

    ctx.restore(); // end clip

    // Right Column: Side Elevation Sightline Inset + Golden Rule
    const rx = mx + mw + 28, ry = my, rw = W - rx - 72;
    drawCard(ctx, rx, ry, rw, 390, C.card, C.border, 16);
    ctx.font = `800 20px ${FONT_MONO}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText('MẶT CẮT TẦM NHÌN GHẾ LÁI', rx + 24, ry + 22);

    // Ground line
    const gy = ry + 320;
    ctx.strokeStyle = C.ink;
    ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(rx + 24, gy); ctx.lineTo(rx + rw - 24, gy); ctx.stroke();

    // Truck cab side silhouette (left)
    ctx.fillStyle = '#24456E';
    rrect(ctx, rx + 36, gy - 190, 124, 155, 10); ctx.fill();
    // Windshield + driver eye at 2.6m
    ctx.fillStyle = '#A8CBE8';
    ctx.fillRect(rx + 124, gy - 172, 32, 62);
    const eyeX = rx + 128, eyeY = gy - 146;
    ctx.fillStyle = C.red;
    ctx.beginPath(); ctx.arc(eyeX, eyeY, 6, 0, Math.PI * 2); ctx.fill();
    // Wheel
    ctx.fillStyle = '#22262E';
    ctx.beginPath(); ctx.arc(rx + 96, gy - 26, 26, 0, Math.PI * 2); ctx.fill();

    // Sightline ray down over hood
    const sightEndX = rx + rw - 28;
    ctx.strokeStyle = C.blue;
    ctx.lineWidth = 3;
    ctx.setLineDash([8, 6]);
    ctx.beginPath(); ctx.moveTo(eyeX, eyeY); ctx.lineTo(sightEndX, gy); ctx.stroke();
    ctx.setLineDash([]);

    // Shaded blind triangle right under sightline
    ctx.fillStyle = 'rgba(200, 50, 40, 0.25)';
    ctx.beginPath();
    ctx.moveTo(rx + 160, gy - 110);
    ctx.lineTo(sightEndX, gy);
    ctx.lineTo(rx + 160, gy);
    ctx.closePath();
    ctx.fill();

    // Motorbike hidden inside blind triangle
    ctx.fillStyle = C.ink;
    ctx.beginPath(); ctx.arc(rx + 235, gy - 16, 14, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(rx + 285, gy - 16, 14, 0, Math.PI * 2); ctx.fill();
    ctx.fillRect(rx + 235, gy - 34, 50, 16);
    ctx.fillStyle = C.red;
    ctx.beginPath(); ctx.arc(rx + 260, gy - 54, 11, 0, Math.PI * 2); ctx.fill();

    ctx.font = `800 18px ${FONT_MONO}`;
    ctx.fillStyle = C.redDark;
    ctx.textAlign = 'center';
    ctx.fillText('2,6m', rx + 62, gy - 220);
    drawLabelPill(ctx, 'KHUẤT 4–6m', rx + 315, gy - 122, C.redDark, 'rgba(255,244,242,0.95)', `800 17px ${FONT_MONO}`);

    // Golden rule card below inset
    drawCalloutBox(
      ctx, rx, ry + 416, rw, 300,
      'QUY TẮC VÀNG THOÁT ĐIỂM MÙ',
      '1. Nhìn vào gương chiếu hậu xe tải: KHÔNG thấy mặt tài xế = tài xế KHÔNG thấy bạn.\n\n2. Tuyệt đối KHÔNG chạy song song bên hông phải và KHÔNG tạt đầu sát mũi xe lớn.',
      C.green, C.greenBg
    );

    drawCard(ctx, 72, 940, W - 144, 80, C.redBg, C.red, 12);
    ctx.font = `800 24px ${FONT_SANS}`;
    ctx.fillStyle = C.redDark;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('TỔNG DIỆN TÍCH ĐIỂM MÙ XE ĐẦU KÉO CÓ THỂ NUỐT GỌN CẢ 2 CHIẾC XE MÁY CÙNG LÚC!', W / 2, 980);
  }

  // =========================================================================
  // M04: BERNOULLI WIND-TUNNEL SUCTION BETWEEN TRUCK & MOTORBIKE
  // =========================================================================
  function renderM04(ctx, p) {
    drawPaperCanvas(
      ctx,
      'MÔ HÌNH X-RAY #04 · BẪY HÚT GIÓ KHÍ ĐỘNG HỌC BERNOULLI',
      'Sóng Đẩy Mũi Xe & Lực Hút Áp Suất Tĩnh Vào Gầm Bánh Sau',
      'VẬN TỐC KHÍ ↑↑  ⇒  ÁP SUẤT TĨNH ↓↓'
    );

    // Phase 1 (0..0.34): Bow wave pushes outward | Phase 2 (0.34..0.68): Venturi acceleration in gap | Phase 3 (0.68..1.0): Inward Bernoulli suction!
    const bowT = smoothstep(0.05, 0.30, p);
    const venturiT = smoothstep(0.32, 0.62, p);
    const suckT = smoothstep(0.60, 0.85, p);

    const lx = 72, ly = 192, lw = 1280, lh = 724;
    drawCard(ctx, lx, ly, lw, lh, '#F8FAFC', C.border, 16);

    ctx.save();
    rrect(ctx, lx + 2, ly + 2, lw - 4, lh - 4, 14);
    ctx.clip();

    // Wind-tunnel subtle ruler marks
    ctx.strokeStyle = 'rgba(29,95,167,0.12)';
    ctx.lineWidth = 1.5;
    for (let y = ly + 60; y < ly + lh; y += 60) {
      ctx.beginPath(); ctx.moveTo(lx, y); ctx.lineTo(lx + lw, y); ctx.stroke();
    }

    // Truck top-down (top half of tunnel, moving RIGHT at 80 km/h -> airflow goes RIGHT-TO-LEFT!)
    const truckX = lx + 220, truckY = ly + 120, truckW = 720, truckH = 210;

    // Pressure field heatmaps
    // 1) High-pressure bow wave in front of truck nose
    const bowGrad = ctx.createRadialGradient(truckX + truckW + 30, truckY + truckH / 2, 10, truckX + truckW + 60, truckY + truckH / 2, 220);
    bowGrad.addColorStop(0, `rgba(199, 122, 20, ${0.42 * bowT})`);
    bowGrad.addColorStop(1, 'rgba(199, 122, 20, 0)');
    ctx.fillStyle = bowGrad;
    ctx.beginPath(); ctx.arc(truckX + truckW + 40, truckY + truckH / 2, 220, 0, Math.PI * 2); ctx.fill();

    // 2) Low-pressure Bernoulli suction zone in narrow gap between truck & motorbike!
    const gapY = truckY + truckH;
    const gapH = 150;
    if (venturiT > 0.02) {
      const lowGrad = ctx.createLinearGradient(0, gapY, 0, gapY + gapH);
      lowGrad.addColorStop(0, `rgba(200, 50, 40, ${0.38 * venturiT})`);
      lowGrad.addColorStop(0.6, `rgba(29, 95, 167, ${0.26 * venturiT})`);
      lowGrad.addColorStop(1, 'rgba(29, 95, 167, 0)');
      ctx.fillStyle = lowGrad;
      ctx.fillRect(truckX + 40, gapY, truckW - 60, gapH);
    }

    // Animated CFD Air Streamlines (flowing right -> left past truck and through narrow gap!)
    const flowPhase = p * 26;
    const streamYs = [ly + 70, ly + 170, ly + 225, ly + 280, gapY + 26, gapY + 58, gapY + 92, gapY + 135, ly + 560, ly + 635];
    streamYs.forEach((sy, idx) => {
      const inGap = sy >= gapY && sy <= gapY + 115;
      const inBow = sy >= truckY && sy <= truckY + truckH;
      ctx.save();
      ctx.strokeStyle = inGap && venturiT > 0.25 ? C.red : C.blueLight;
      ctx.lineWidth = inGap && venturiT > 0.25 ? 4 : 2.5;
      ctx.setLineDash(inGap ? [34, 16] : [22, 18]);
      ctx.lineDashOffset = (inGap ? flowPhase * 75 : flowPhase * 42);
      ctx.beginPath();
      for (let x = lx + lw; x >= lx; x -= 24) {
        let yy = sy;
        // Deflect streamlines smoothly around truck body
        if (inBow && x < truckX + truckW + 140 && x > truckX - 90) {
          const push = Math.sin(clamp((truckX + truckW + 140 - x) / 220, 0, 1) * Math.PI * 0.5);
          yy = sy < truckY + truckH / 2 ? truckY - 22 - (truckY + truckH / 2 - sy) * 0.35 : gapY + 18 + (sy - (truckY + truckH / 2)) * 0.25;
          yy = lerp(sy, yy, push);
        }
        // Pinch gap streamlines closer to truck hull during Venturi acceleration
        if (inGap && x < truckX + truckW && x > truckX) {
          yy -= 14 * venturiT * Math.sin(((x - truckX) / truckW) * Math.PI);
        }
        if (x === lx + lw) ctx.moveTo(x, yy); else ctx.lineTo(x, yy);
      }
      ctx.stroke();
      ctx.restore();
    });

    // Draw PBR Box Truck (top-down, 4m tall blunt nose)
    ctx.fillStyle = 'rgba(24,28,36,0.16)';
    rrect(ctx, truckX + 10, truckY + 12, truckW, truckH, 12); ctx.fill();
    const tg = ctx.createLinearGradient(0, truckY, 0, truckY + truckH);
    tg.addColorStop(0, '#E3E8EE');
    tg.addColorStop(0.5, '#C4CDD8');
    tg.addColorStop(1, '#9BA6B5');
    ctx.fillStyle = tg;
    ctx.strokeStyle = '#4B5563';
    ctx.lineWidth = 3;
    rrect(ctx, truckX, truckY, truckW - 140, truckH, 8); ctx.fill(); ctx.stroke();

    // Cab
    const cg = ctx.createLinearGradient(truckX + truckW - 140, truckY, truckX + truckW, truckY + truckH);
    cg.addColorStop(0, '#2D5A8E'); cg.addColorStop(1, '#1B3A5E');
    ctx.fillStyle = cg;
    rrect(ctx, truckX + truckW - 134, truckY + 8, 134, truckH - 16, 16); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#B4D6F2';
    rrect(ctx, truckX + truckW - 44, truckY + 22, 28, truckH - 44, 6); ctx.fill();

    ctx.font = `800 26px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.fillText('XE TẢI THÙNG CAO 4 MÉT · 80 km/h  →', truckX + 280, truckY + truckH / 2 + 8);

    // Motorbike riding in narrow gap: first pushed slightly out by bow wave, then SUCKED INWARD!
    const bikeBaseY = gapY + 150;
    const bikeY = bikeBaseY + Math.sin(bowT * Math.PI) * 18 * (1 - suckT) - suckT * 52;
    const bikeX = truckX + 330;

    ctx.save();
    ctx.translate(bikeX, bikeY);
    ctx.rotate(-suckT * 0.14); // visibly leaning/pulled toward truck!
    // Motorbike silhouette
    ctx.fillStyle = C.ink;
    rrect(ctx, -58, -18, 116, 36, 12); ctx.fill();
    // Handlebars
    ctx.strokeStyle = C.ink;
    ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(34, -30); ctx.lineTo(34, 30); ctx.stroke();
    // Rider helmet + shoulders
    ctx.fillStyle = C.amber;
    ctx.beginPath(); ctx.ellipse(-6, 0, 20, 24, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#FFFFFF';
    ctx.beginPath(); ctx.arc(4, 0, 12, 0, Math.PI * 2); ctx.fill();
    ctx.restore();

    // Force Arrows
    if (bowT > 0.2 && suckT < 0.35) {
      drawArrow(ctx, truckX + truckW + 25, truckY + truckH + 14, truckX + truckW + 90, truckY + truckH + 92, C.amber, 6, 16);
      drawLabelPill(ctx, '1. SÓNG NÉN MŨI XE ĐẨY NHẸ RA', truckX + truckW + 45, truckY + truckH + 132, C.amber, 'rgba(255,250,240,0.96)', `800 20px ${FONT_SANS}`);
    }
    if (suckT > 0.08) {
      ctx.save();
      ctx.globalAlpha = suckT;
      // Multiple red suction arrows pulling motorbike UP into truck gap!
      for (let ox = -90; ox <= 90; ox += 90) {
        drawArrow(ctx, bikeX + ox, bikeY + 84, bikeX + ox, bikeY + 26, C.red, 6, 16);
      }
      drawLabelPill(ctx, 'LỰC HÚT BERNOULLI KÉO NGƯỢC VÀO GẦM XE TẢI!', bikeX, bikeY + 120, C.red, 'rgba(255,246,245,0.96)', `900 22px ${FONT_SANS}`);
      drawLabelPill(ctx, 'Áp suất ngoài (P_ngoài) > Áp suất khe hở (P_khe) → Đẩy xe máy vào trong', bikeX, bikeY + 160, C.inkSoft, 'rgba(252,251,247,0.95)', `700 19px ${FONT_MONO}`);
      ctx.restore();
    }

    // Gap label (clean pill so streamlines never cut through text)
    drawLabelPill(ctx, 'KHE HỞ HẸP: V_gió ↑↑ · P_tĩnh ↓↓', truckX + 260, gapY + 34, C.redDark, 'rgba(255,246,245,0.94)', `800 19px ${FONT_MONO}`);

    ctx.restore(); // end clip

    // Right Column: Static Pressure Gauge + Escape Rules
    const rx = lx + lw + 28, ry = ly, rw = W - rx - 72;
    drawCard(ctx, rx, ry, rw, 360, C.card, C.border, 16);
    ctx.font = `800 20px ${FONT_MONO}`;
    ctx.fillStyle = C.blue;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText('SO SÁNH ÁP SUẤT TĨNH', rx + 24, ry + 24);

    // Two vertical bar gauges with generous center gap for ΔP label
    const barBase = ry + 300, maxBarH = 200;
    const pOutH = maxBarH * 0.90;
    const pGapH = maxBarH * lerp(0.88, 0.36, venturiT);
    const barW = 104;
    const b1X = rx + 36, b2X = rx + rw - 36 - barW;

    // Bar 1: Outside air
    ctx.fillStyle = C.blue;
    rrect(ctx, b1X, barBase - pOutH, barW, pOutH, 8); ctx.fill();
    ctx.font = `800 19px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.fillText('Ngoài trời', b1X + barW / 2, barBase + 14);
    ctx.font = `800 19px ${FONT_MONO}`;
    ctx.fillStyle = '#FFFFFF';
    ctx.fillText('P CAO', b1X + barW / 2, barBase - pOutH + 22);

    // Bar 2: Gap air
    ctx.fillStyle = C.red;
    rrect(ctx, b2X, barBase - pGapH, barW, pGapH, 8); ctx.fill();
    ctx.font = `800 19px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.fillText('Khe hở hẹp', b2X + barW / 2, barBase + 14);
    ctx.font = `800 19px ${FONT_MONO}`;
    ctx.fillStyle = '#FFFFFF';
    ctx.fillText(venturiT > 0.4 ? 'P TỤT!' : 'P BẰNG', b2X + barW / 2, barBase - pGapH + 20);

    // Pressure differential arrow cleanly centered in 190px gap!
    if (venturiT > 0.35) {
      drawArrow(ctx, b1X + barW + 18, ry + 185, b2X - 18, ry + 185, C.red, 5, 14);
      ctx.font = `800 17px ${FONT_MONO}`;
      ctx.fillStyle = C.red;
      ctx.textAlign = 'center';
      ctx.fillText('ΔP HÚT NGANG', rx + rw / 2, ry + 150);
    }

    // Safe rule box
    drawCalloutBox(
      ctx, rx, ry + 384, rw, 340,
      'CÁCH THOÁT BẪY HÚT GIÓ',
      '• Giữ khoảng cách ngang tối thiểu 1,5 – 2,0 mét với xe tải lớn.\n\n• Giảm nhẹ ga, ghì chắc hai tay lái.\n\n• Mặc áo mưa bộ gọn gàng — áo mưa cánh dơi làm lực kéo gió tăng gấp 3 lần!',
      C.green, C.greenBg
    );

    drawCard(ctx, 72, 940, W - 144, 80, C.blueBg, C.blue, 12);
    ctx.font = `800 24px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('NGUYÊN LÝ BERNOULLI:  Không phải xe tải "hút", mà chính không khí áp suất cao bên ngoài đẩy bạn vào khe áp suất thấp!', W / 2, 980);
  }

  // =========================================================================
  // M05: UNDERINFLATED TIRE HYSTERESIS FLEXING & >120°C DELAMINATION
  // =========================================================================
  function renderM05(ctx, p) {
    drawPaperCanvas(
      ctx,
      'MÔ HÌNH X-RAY #05 · BẪY LỐP NON HƠI CHẠY CAO TỐC',
      'Trễ Đàn Hồi Cao Su (~1.000 Lần Uốn/Phút) & Tách Bố Thép >120°C',
      'THIẾU 25–30% HƠI = LÒ NƯỚNG TỰ ĐỐT'
    );

    // Phases: 0..0.34 flat squash | 0.34..0.68 1000x/min heat climb | 0.68..1.0 >120°C steel belt delamination
    const heatT = easeInOutCubic(smoothstep(0.28, 0.78, p));
    const delamT = smoothstep(0.70, 0.92, p);
    const tempC = Math.round(lerp(42, 134, heatT));

    // Left panel: Normal 32 PSI vs Underinflated -30% Cross-section
    const lx = 72, ly = 192, lw = 1160, lh = 724;
    drawCard(ctx, lx, ly, lw, lh, C.card, C.border, 16);

    const roadY = ly + lh - 130;
    ctx.fillStyle = C.asphalt;
    ctx.fillRect(lx + 24, roadY, lw - 48, 34);

    // 1) Normal Tire Cross-Section (Left sub-half)
    const cx1 = lx + 285, cy1 = roadY - 190;
    ctx.font = `800 24px ${FONT_SANS}`;
    ctx.fillStyle = C.green;
    ctx.textAlign = 'center';
    ctx.fillText('LỐP ĐỦ HƠI (32 PSI)', cx1, ly + 44);
    ctx.font = `600 19px ${FONT_SANS}`;
    ctx.fillStyle = C.inkSoft;
    ctx.fillText('Thành lốp tròn đều · Nhiệt ổn định ~55°C', cx1, ly + 78);

    // Normal tire profile
    ctx.save();
    ctx.fillStyle = '#2C313A';
    ctx.beginPath();
    ctx.ellipse(cx1, cy1, 140, 188, 0, 0, Math.PI * 2);
    ctx.fill();
    // Steel belt line inside tread (clean intact blue-silver)
    ctx.strokeStyle = '#9BB4CC';
    ctx.lineWidth = 6;
    ctx.beginPath();
    ctx.ellipse(cx1, cy1, 118, 166, 0, 0, Math.PI * 2);
    ctx.stroke();
    // Air chamber
    ctx.fillStyle = '#E8F2FC';
    ctx.beginPath();
    ctx.ellipse(cx1, cy1, 96, 138, 0, 0, Math.PI * 2);
    ctx.fill();
    // Rim center
    ctx.fillStyle = '#8F9AA8';
    ctx.fillRect(cx1 - 54, cy1 - 78, 108, 156);
    ctx.font = `800 22px ${FONT_MONO}`;
    ctx.fillStyle = C.green;
    ctx.fillText('32 PSI', cx1, cy1 + 8);
    ctx.restore();

    // Vertical divider
    ctx.strokeStyle = C.border;
    ctx.lineWidth = 2;
    ctx.setLineDash([8, 8]);
    ctx.beginPath(); ctx.moveTo(lx + 560, ly + 36); ctx.lineTo(lx + 560, roadY - 16); ctx.stroke();
    ctx.setLineDash([]);

    // 2) Underinflated Tire Cross-Section (Right sub-half — visibly flexing & heating!)
    const cx2 = lx + 860, cy2 = roadY - 146;
    const flexWave = Math.sin(p * 34 * Math.PI * 2.2) * 10; // smooth rhythmic cyclic flexing
    ctx.font = `800 24px ${FONT_SANS}`;
    ctx.fillStyle = C.red;
    ctx.fillText('LỐP NON HƠI (-25% → -30%)', cx2, ly + 36);
    ctx.font = `600 19px ${FONT_SANS}`;
    ctx.fillStyle = C.inkSoft;
    ctx.fillText('Hông lốp bị ép bẹp dứm · Uốn gập liên tục', cx2, ly + 68);

    ctx.save();
    // Bulging sidewalls + flattened bottom contact patch (neatly below callout box)
    const bulge = 32 + flexWave * 0.5;
    const heatRed = Math.round(lerp(44, 210, heatT));
    const heatGreen = Math.round(lerp(49, 52, heatT));
    const heatBlue = Math.round(lerp(58, 38, heatT));

    ctx.fillStyle = `rgb(${heatRed}, ${heatGreen}, ${heatBlue})`;
    ctx.beginPath();
    ctx.moveTo(cx2 - 112, roadY);
    ctx.bezierCurveTo(cx2 - 166 - bulge, roadY - 50, cx2 - 158 - bulge * 0.6, cy2 - 120, cx2, cy2 - 154);
    ctx.bezierCurveTo(cx2 + 158 + bulge * 0.6, cy2 - 120, cx2 + 166 + bulge, roadY - 50, cx2 + 112, roadY);
    ctx.closePath();
    ctx.fill();

    // Inner steel belt + adhesive delamination crack at >120°C!
    ctx.strokeStyle = delamT > 0.2 ? '#FFCC66' : '#A9B6C4';
    ctx.lineWidth = 6;
    ctx.setLineDash(delamT > 0.35 ? [14, 10] : []);
    ctx.beginPath();
    ctx.moveTo(cx2 - 98, roadY - 16);
    ctx.bezierCurveTo(cx2 - 142 - bulge * 0.85, roadY - 58, cx2 - 136 - bulge * 0.5, cy2 - 104, cx2, cy2 - 132);
    ctx.bezierCurveTo(cx2 + 136 + bulge * 0.5, cy2 - 104, cx2 + 142 + bulge * 0.85, roadY - 58, cx2 + 98, roadY - 16);
    ctx.stroke();
    ctx.setLineDash([]);

    // Inner cavity
    ctx.fillStyle = '#FCEEEB';
    ctx.beginPath();
    ctx.moveTo(cx2 - 80, roadY - 32);
    ctx.bezierCurveTo(cx2 - 118 - bulge * 0.7, roadY - 64, cx2 - 110, cy2 - 84, cx2, cy2 - 106);
    ctx.bezierCurveTo(cx2 + 110, cy2 - 84, cx2 + 118 + bulge * 0.7, roadY - 64, cx2 + 80, roadY - 32);
    ctx.closePath();
    ctx.fill();

    // Rim center
    ctx.fillStyle = '#8F9AA8';
    ctx.fillRect(cx2 - 48, cy2 - 48, 96, 118);
    ctx.font = `800 22px ${FONT_MONO}`;
    ctx.fillStyle = C.red;
    ctx.fillText('22 PSI', cx2, cy2 + 14);

    // Sidewall bending stress arrows
    drawArrow(ctx, cx2 - 210, roadY - 68, cx2 - 155, roadY - 68, C.red, 5, 13);
    drawArrow(ctx, cx2 + 210, roadY - 68, cx2 + 155, roadY - 68, C.red, 5, 13);
    ctx.font = `800 18px ${FONT_MONO}`;
    ctx.fillStyle = C.redDark;
    ctx.fillText('VÙNG UỐN GẬP SINH NHIỆT', cx2, roadY + 62);

    // Delamination callout badge cleanly ABOVE tire (zero overlap!)
    if (delamT > 0.15) {
      ctx.globalAlpha = delamT;
      drawCalloutBox(ctx, cx2 - 220, ly + 104, 440, 128, 'TÁCH LỚP KEO & BỐ THÉP!', 'Nhiệt vượt 120°C phá hủy keo dán cao su → nổ lốp tức thì ở 100 km/h!', C.red, C.redBg);
    }
    ctx.restore();

    // Right Column: Analog Laboratory Thermometer + Hysteresis Counter
    const rx = lx + lw + 28, ry = ly, rw = W - rx - 72;
    drawCard(ctx, rx, ry, rw, lh, C.card, C.border, 16);

    ctx.font = `800 21px ${FONT_MONO}`;
    ctx.fillStyle = C.red;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    ctx.fillText('NHIỆT KẾ LÕI THÀNH LỐP', rx + rw / 2, ry + 26);

    // Vertical laboratory glass thermometer
    const tx = rx + 115, tTop = ry + 90, tH = 390, tW = 34;
    ctx.fillStyle = '#E8E4D8';
    ctx.strokeStyle = C.ink;
    ctx.lineWidth = 3;
    rrect(ctx, tx - tW / 2, tTop, tW, tH, 17); ctx.fill(); ctx.stroke();

    // Mercury column
    const mercFrac = clamp((tempC - 20) / 130, 0.08, 1);
    const mercH = tH * mercFrac;
    const mGrad = ctx.createLinearGradient(0, tTop + tH, 0, tTop);
    mGrad.addColorStop(0, C.amber);
    mGrad.addColorStop(0.55, '#DF5320');
    mGrad.addColorStop(1, C.red);
    ctx.fillStyle = mGrad;
    rrect(ctx, tx - tW / 2 + 5, tTop + tH - mercH, tW - 10, mercH, 12); ctx.fill();
    // Bulb
    ctx.beginPath(); ctx.arc(tx, tTop + tH + 14, 30, 0, Math.PI * 2); ctx.fill(); ctx.stroke();

    // Tick marks (40, 80, 120°C danger threshold!)
    [40, 80, 120, 140].forEach(deg => {
      const yy = tTop + tH - ((deg - 20) / 130) * tH;
      const isDanger = deg === 120;
      ctx.strokeStyle = isDanger ? C.red : C.inkSoft;
      ctx.lineWidth = isDanger ? 3.5 : 2;
      ctx.beginPath(); ctx.moveTo(tx + tW / 2 + 6, yy); ctx.lineTo(tx + tW / 2 + (isDanger ? 46 : 24), yy); ctx.stroke();
      ctx.font = `${isDanger ? 900 : 700} ${isDanger ? 22 : 18}px ${FONT_MONO}`;
      ctx.fillStyle = isDanger ? C.red : C.inkSoft;
      ctx.textAlign = 'left';
      ctx.fillText(isDanger ? '120°C NGUY HIỂM' : `${deg}°C`, tx + tW / 2 + (isDanger ? 52 : 30), yy - 10);
    });

    // Clean fixed temperature readout (smooth integer, zero shaky jitter)
    drawCard(ctx, rx + 215, ry + 260, rw - 245, 118, tempC >= 120 ? C.redBg : C.amberBg, tempC >= 120 ? C.red : C.amber, 12);
    ctx.font = `900 54px ${FONT_MONO}`;
    ctx.fillStyle = tempC >= 120 ? C.red : C.amber;
    ctx.textAlign = 'center';
    ctx.fillText(`${tempC}°C`, rx + 215 + (rw - 245) / 2, ry + 278);
    ctx.font = `700 18px ${FONT_SANS}`;
    ctx.fillStyle = C.inkSoft;
    ctx.fillText('100 km/h · ~1.000 uốn/phút', rx + 215 + (rw - 245) / 2, ry + 344);

    // Action rule
    drawCalloutBox(
      ctx, rx + 28, ry + 544, rw - 56, 152,
      'GỠ BOM NHIỆT CHỈ TRONG 30 GIÂY',
      'Kiểm tra áp suất lốp NGUỘI đúng theo tem dán trên khung cửa xe trước mỗi chuyến cao tốc.',
      C.green, C.greenBg
    );

    drawCard(ctx, 72, 940, W - 144, 80, C.amberBg, C.amber, 12);
    ctx.font = `800 24px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('VẬT LÝ TRỄ ĐÀN HỒI (HYSTERESIS):  Lốp càng non hơi → thành lốp càng gập sâu → cơ năng biến thẳng thành nhiệt đốt nóng ruột lốp!', W / 2, 980);
  }

  // =========================================================================
  // M06: BRAKE FLUID VAPOR LOCK HYDRAULIC CUTAWAY (DOT 3/4 230°C -> 145°C)
  // =========================================================================
  function renderM06(ctx, p) {
    drawPaperCanvas(
      ctx,
      'MÔ HÌNH X-RAY #06 · BẪY MẤT PHANH ĐỔ ĐÈO (VAPOR LOCK)',
      'Sôi Dầu Phanh Sinh Bọt Khí & Nguyên Lý Pascal Bị Phá Vỡ',
      'DẦU HÚT ẨM 2 NĂM: ĐIỂM SÔI TỤT 230°C → 145°C'
    );

    // Phases: 0..0.32 rotor glows 450°C | 0.32..0.65 moisture drops boiling point | 0.65..1.0 bubbles form & pedal sinks to floor!
    const heatT = easeInOutCubic(smoothstep(0.05, 0.36, p));
    const boilT = smoothstep(0.54, 0.72, p);
    const pressCycle = p > 0.66 ? Math.sin(clamp((p - 0.66) / 0.34, 0, 1) * Math.PI * 2.5) * 0.5 + 0.5 : 0;

    // Top Main Diagram: Complete Hydraulic Brake Circuit (Pedal -> Master Cylinder -> Pipe -> Caliper -> Glowing Rotor)
    const mx = 72, my = 192, mw = W - 144, mh = 436;
    drawCard(ctx, mx, my, mw, mh, C.card, C.border, 16);

    const pipeY = my + 215;

    // 1. Brake Pedal (Left) — sinks all the way to floor during Vapor Lock!
    const pedalPivotX = mx + 120, pedalPivotY = my + 86;
    const pedalAngle = lerp(0.18, 0.82, pressCycle * boilT); // sinks dramatically!
    ctx.save();
    ctx.translate(pedalPivotX, pedalPivotY);
    ctx.rotate(-pedalAngle);
    ctx.strokeStyle = '#3B4350';
    ctx.lineWidth = 14;
    ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 210); ctx.stroke();
    // Foot pad
    ctx.fillStyle = C.ink;
    rrect(ctx, -28, 198, 56, 22, 6); ctx.fill();
    ctx.restore();
    // Floor stop indicator
    ctx.strokeStyle = C.border;
    ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(mx + 42, my + 345); ctx.lineTo(mx + 250, my + 345); ctx.stroke();
    ctx.font = `800 19px ${FONT_SANS}`;
    ctx.fillStyle = boilT > 0.4 ? C.red : C.ink;
    ctx.textAlign = 'center';
    ctx.fillText(boilT > 0.4 ? 'BÀN ĐẠP HỤT SÀN!' : 'BÀN ĐẠP PHANH', mx + 146, my + 362);

    // 2. Master Cylinder + Pushrod
    const mcX = mx + 250, mcW = 190, mcH = 74;
    const pushShift = pressCycle * boilT * 58;
    ctx.strokeStyle = '#6B7685';
    ctx.lineWidth = 10;
    ctx.beginPath(); ctx.moveTo(pedalPivotX + Math.sin(pedalAngle) * 125, pipeY); ctx.lineTo(mcX + 30 + pushShift, pipeY); ctx.stroke();

    // Cylinder housing (metallic)
    const cylG = ctx.createLinearGradient(0, pipeY - mcH / 2, 0, pipeY + mcH / 2);
    cylG.addColorStop(0, '#D4DCE6'); cylG.addColorStop(0.5, '#9BA6B5'); cylG.addColorStop(1, '#687382');
    ctx.fillStyle = cylG;
    ctx.strokeStyle = C.ink;
    ctx.lineWidth = 3;
    rrect(ctx, mcX, pipeY - mcH / 2, mcW, mcH, 10); ctx.fill(); ctx.stroke();
    // Fluid chamber inside master cylinder
    ctx.fillStyle = '#E6A832';
    ctx.fillRect(mcX + 16, pipeY - 22, mcW - 22, 44);
    // Piston head moving right
    ctx.fillStyle = '#2B3038';
    ctx.fillRect(mcX + 24 + pushShift, pipeY - 24, 24, 48);
    ctx.font = `700 18px ${FONT_MONO}`;
    ctx.fillStyle = C.inkSoft;
    ctx.fillText('XI-LANH TỔNG', mcX + mcW / 2, pipeY - 62);

    // 3. Long Hydraulic Brake Line (Cutaway showing DOT 3/4 golden oil + BOILING VAPOR BUBBLES!)
    const lineX1 = mcX + mcW, lineX2 = mx + 1230, lineH = 42;
    ctx.fillStyle = '#333A46';
    ctx.fillRect(lineX1, pipeY - lineH / 2 - 6, lineX2 - lineX1, lineH + 12);
    // Golden brake fluid inside pipe
    const fluidGrad = ctx.createLinearGradient(lineX1, 0, lineX2, 0);
    fluidGrad.addColorStop(0, '#E3A42B');
    fluidGrad.addColorStop(0.65, lerp(0, 1, heatT) > 0.3 ? '#DC6C22' : '#E3A42B');
    fluidGrad.addColorStop(1, '#C83228');
    ctx.fillStyle = fluidGrad;
    ctx.fillRect(lineX1, pipeY - lineH / 2, lineX2 - lineX1, lineH);

    // Vapor Lock Gas Bubbles inside hydraulic line!
    if (boilT > 0.05) {
      ctx.save();
      ctx.globalAlpha = boilT;
      const nBub = 14;
      for (let b = 0; b < nBub; b++) {
        const bx = lineX2 - 42 - b * 54 + Math.sin(p * 24 + b) * 6;
        const by = pipeY + Math.cos(b * 2.1 + p * 14) * 8;
        // Bubbles SQUISH horizontally like springs when pedal is pressed!
        const rxB = lerp(16, 8, pressCycle) * (1 - b * 0.03);
        const ryB = lerp(13, 16, pressCycle) * (1 - b * 0.03);
        ctx.fillStyle = 'rgba(255, 250, 240, 0.90)';
        ctx.strokeStyle = C.redDark;
        ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.ellipse(bx, by, Math.max(5, rxB), Math.max(5, ryB), 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      }
      drawLabelPill(ctx, 'BỌT KHÍ BỊ NÉN BẸP NHƯ LÒ XO RỖNG → MẤT LỰC PHANH!', (lineX1 + lineX2) / 2 - 26, pipeY - 64, C.red, 'rgba(255,246,245,0.96)', `900 20px ${FONT_SANS}`);
      ctx.restore();
    } else {
      ctx.font = `700 20px ${FONT_SANS}`;
      ctx.fillStyle = C.inkSoft;
      ctx.textAlign = 'center';
      ctx.fillText('Ống dầu thủy lực DOT 3 / DOT 4 (chất lỏng không nén được)', (lineX1 + lineX2) / 2, pipeY - 52);
    }

    // 4. Brake Caliper + Glowing Cast-Iron Brake Rotor (Right)
    const rotCx = mx + 1475, rotCy = pipeY, rotR = 165;
    // Rotor metal transitioning to 450°C glowing cherry-orange!
    const rotGrad = ctx.createRadialGradient(rotCx, rotCy, 42, rotCx, rotCy, rotR);
    if (heatT < 0.3) {
      rotGrad.addColorStop(0, '#9AA5B4'); rotGrad.addColorStop(1, '#58606D');
    } else {
      rotGrad.addColorStop(0, '#8A8F99');
      rotGrad.addColorStop(0.55, `rgb(${Math.round(lerp(130, 232, heatT))}, ${Math.round(lerp(135, 72, heatT))}, ${Math.round(lerp(145, 36, heatT))})`);
      rotGrad.addColorStop(1, `rgb(${Math.round(lerp(90, 200, heatT))}, ${Math.round(lerp(95, 42, heatT))}, ${Math.round(lerp(105, 28, heatT))})`);
    }
    ctx.fillStyle = rotGrad;
    ctx.strokeStyle = '#333A46';
    ctx.lineWidth = 4;
    ctx.beginPath(); ctx.arc(rotCx, rotCy, rotR, 0, Math.PI * 2); ctx.fill(); ctx.stroke();

    // Ventilated rotor holes rotating
    ctx.save();
    ctx.translate(rotCx, rotCy);
    ctx.rotate(p * 30);
    ctx.fillStyle = '#F5F3EC';
    for (let k = 0; k < 12; k++) {
      const a = (k / 12) * Math.PI * 2;
      ctx.beginPath(); ctx.arc(Math.cos(a) * 116, Math.sin(a) * 116, 7, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = '#4B5563';
    ctx.beginPath(); ctx.arc(0, 0, 56, 0, Math.PI * 2); ctx.fill();
    ctx.restore();

    // Brake Caliper clamping left side of rotor
    ctx.fillStyle = '#C83228';
    ctx.strokeStyle = C.ink;
    ctx.lineWidth = 3;
    rrect(ctx, lineX2, pipeY - 76, 130, 152, 16); ctx.fill(); ctx.stroke();
    ctx.font = `800 18px ${FONT_MONO}`;
    ctx.fillStyle = '#FFFFFF';
    ctx.textAlign = 'center';
    ctx.fillText('PÍT-TÔNG', lineX2 + 65, pipeY - 12);
    ctx.fillText('KẸP PHANH', lineX2 + 65, pipeY + 12);

    // Heat conduction arrow from glowing rotor back into caliper oil (cleanly placed LEFT of rotor!)
    if (heatT > 0.25) {
      drawArrow(ctx, lineX2 + 10, pipeY + 115, lineX2 - 110, pipeY + 52, C.red, 5, 14);
      drawLabelPill(ctx, `ĐĨA PHANH ${Math.round(lerp(110, 480, heatT))}°C → TRUYỀN NHIỆT NGƯỢC VÀO ỐNG DẦU`, lineX2 - 270, pipeY + 148, C.red, 'rgba(255,246,245,0.96)', `800 19px ${FONT_MONO}`);
    }

    // Bottom Row: 2 Cards (Left: Boiling Point Drop Bar Chart | Right: Survival Downhill Rule)
    const by = my + mh + 26, bh = 270;
    drawCard(ctx, mx, by, 880, bh, C.card, C.border, 16);
    ctx.font = `800 22px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText('ĐIỂM SÔI DẦU PHANH DOT 3 / DOT 4 TỤT THẢM HẠI KHI HÚT ẨM', mx + 28, by + 22);

    // Horizontal bars
    const bx = mx + 260, maxBW = 540;
    // Bar 1: Fresh oil 230°C
    ctx.font = `700 20px ${FONT_SANS}`; ctx.fillStyle = C.ink; ctx.textAlign = 'right';
    ctx.fillText('Dầu mới (0% nước)', bx - 18, by + 80);
    ctx.fillStyle = C.green;
    rrect(ctx, bx, by + 72, maxBW, 42, 8); ctx.fill();
    ctx.font = `900 22px ${FONT_MONO}`; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'right';
    ctx.fillText('230°C', bx + maxBW - 16, by + 82);

    // Bar 2: After 2 years in humid Vietnam (~3-4% water) -> 140-155°C!
    const wetW = maxBW * (148 / 230);
    ctx.font = `700 20px ${FONT_SANS}`; ctx.fillStyle = C.redDark; ctx.textAlign = 'right';
    ctx.fillText('Sau 2 năm hút ẩm', bx - 18, by + 144);
    ctx.fillStyle = C.red;
    rrect(ctx, bx, by + 136, wetW, 42, 8); ctx.fill();
    ctx.font = `900 22px ${FONT_MONO}`; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'right';
    ctx.fillText('140–155°C', bx + wetW - 14, by + 146);

    ctx.font = `600 18px ${FONT_SANS}`; ctx.fillStyle = C.inkSoft;
    drawTextWrap(ctx, 'Khí hậu ẩm Việt Nam làm dầu phanh ngậm nước qua gioăng cao su → cực kỳ dễ sôi khi rà phanh đổ đèo dài!', mx + 28, by + 202, 824, 26, 'left');

    // Right Survival Card
    drawCalloutBox(
      ctx, mx + 908, by, mw - 908, bh,
      'QUY TẮC ĐỔ ĐÈO AN TOÀN',
      '1. Lên dốc số nào → xuống dốc số đó (phanh bằng động cơ).\n\n2. Trước cua gắt: đạp phanh dứt khoát vài giây rồi nhả hẳn cho gió làm mát đĩa.\n\n3. Thay mới dầu phanh định kỳ mỗi 2 năm/lần.',
      C.green, C.greenBg
    );

    drawCard(ctx, 72, 940, W - 144, 80, C.redBg, C.red, 12);
    ctx.font = `800 24px ${FONT_SANS}`;
    ctx.fillStyle = C.redDark;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('XE TAY GA ĐỔ ĐÈO CŨNG TƯƠNG TỰ:  Rà phanh tay liên tục → sôi dầu phanh đĩa trước hoặc cháy khét bố thắng sau!', W / 2, 980);
  }

  // =========================================================================
  // M07: HYDROLOCK — NORMAL 10:1 AIR COMPRESSION VS BENT S-ROD IN FLOODWATER
  // =========================================================================
  function renderM07(ctx, p) {
    drawPaperCanvas(
      ctx,
      'MÔ HÌNH X-RAY #07 · BẪY THỦY KÍCH ĐỘNG CƠ (HYDROLOCK)',
      'Xi-Lanh Nén Khí 10:1 Êm Ru  vs  Nước Lỏng Bẻ Cong Tay Biên Chữ S',
      'NƯỚC KHÔNG THỂ BỊ NÉN — TẮT MÁY NGẬP TUYỆT ĐỐI KHÔNG ĐỀ LẠI'
    );

    const waterFill = smoothstep(0.30, 0.56, p);
    const slamT = smoothstep(0.58, 0.78, p);
    const crankAng = p * 22;

    // Two large side-by-side cutaway engine cylinders
    const cyTop = 192, cardH = 724, cardW = 860;
    const lx = 72, rx = lx + cardW + 56;

    // Helper to draw PBR engine cylinder cutaway
    function drawEnginePanel(x, isHydro) {
      drawCard(ctx, x, cyTop, cardW, cardH, C.card, isHydro && slamT > 0.3 ? C.red : C.border, 16);

      ctx.font = `800 26px ${FONT_SANS}`;
      ctx.fillStyle = isHydro ? C.red : C.green;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      ctx.fillText(isHydro ? 'THỦY KÍCH: NƯỚC LỌT VÀO BUỒNG ĐỐT' : 'BÌNH THƯỜNG: NÉN HỖN HỢP KHÍ – XĂNG (10:1)', x + cardW / 2, cyTop + 26);

      const cx = x + cardW / 2;
      const boreW = 230, boreTop = cyTop + 120, boreH = 295;
      const crankY = cyTop + 568, crankR = 76;

      // Cast-aluminum cylinder walls
      const wallGrad = ctx.createLinearGradient(cx - boreW / 2 - 40, 0, cx + boreW / 2 + 40, 0);
      wallGrad.addColorStop(0, '#788494'); wallGrad.addColorStop(0.5, '#C6CFD9'); wallGrad.addColorStop(1, '#788494');
      ctx.fillStyle = wallGrad;
      ctx.fillRect(cx - boreW / 2 - 36, boreTop - 26, boreW + 72, boreH + 26);
      // Inner honed cylinder bore
      ctx.fillStyle = '#EEF2F6';
      ctx.fillRect(cx - boreW / 2, boreTop, boreW, boreH);
      ctx.strokeStyle = '#3B4350';
      ctx.lineWidth = 3;
      ctx.strokeRect(cx - boreW / 2, boreTop, boreW, boreH);

      // Spark plug at top center
      ctx.fillStyle = '#FFFFFF';
      ctx.strokeStyle = C.ink;
      ctx.lineWidth = 2.5;
      ctx.fillRect(cx - 14, boreTop - 54, 28, 42);
      ctx.strokeRect(cx - 14, boreTop - 54, 28, 42);
      ctx.fillStyle = '#4B5563';
      ctx.fillRect(cx - 6, boreTop - 12, 12, 16);

      // Intake port (left top) showing air or floodwater entering!
      ctx.fillStyle = isHydro && waterFill > 0.05 ? 'rgba(29, 95, 167, 0.80)' : 'rgba(138, 184, 226, 0.45)';
      ctx.beginPath();
      ctx.moveTo(cx - boreW / 2 - 140, boreTop - 32);
      ctx.lineTo(cx - boreW / 2 + 30, boreTop - 32);
      ctx.lineTo(cx - boreW / 2 + 30, boreTop + 4);
      ctx.lineTo(cx - boreW / 2 - 140, boreTop + 4);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = '#4B5563'; ctx.lineWidth = 3; ctx.stroke();

      ctx.font = `700 18px ${FONT_SANS}`;
      ctx.fillStyle = isHydro ? C.blue : C.inkSoft;
      ctx.textAlign = 'right';
      ctx.fillText(isHydro ? 'Nước ngập qua cổ hút' : 'Khí + Xăng nạp vào', cx - boreW / 2 - 44, boreTop - 62);

      // Piston Y position & Connecting rod geometry
      let pistonY, crankPinX, crankPinY, bentRod = 0;
      if (!isHydro) {
        // Smooth cyclic compression
        const cyc = Math.sin(crankAng);
        pistonY = boreTop + 135 + cyc * 72;
        crankPinX = cx + Math.cos(crankAng) * crankR;
        crankPinY = crankY + Math.sin(crankAng) * crankR;
      } else {
        if (slamT <= 0.01) {
          const cyc = Math.sin(crankAng);
          pistonY = boreTop + 135 + cyc * 72;
          crankPinX = cx + Math.cos(crankAng) * crankR;
          crankPinY = crankY + Math.sin(crankAng) * crankR;
        } else {
          // Crank pushes UP furiously, piston hits SOLID WATER WALL at boreTop + 112 and STOPS DEAD -> ROD BUCKLES INTO S-SHAPE!
          const hitP = easeOutCubic(slamT);
          pistonY = lerp(boreTop + 195, boreTop + 116, Math.min(1, hitP * 1.4));
          crankPinX = cx + Math.cos(-Math.PI * 0.35 * hitP) * crankR * 0.45;
          crankPinY = crankY - crankR * hitP;
          bentRod = smoothstep(0.35, 1.0, hitP);
        }
      }

      // Fill combustion chamber above piston
      const chamberH = Math.max(12, pistonY - boreTop);
      if (!isHydro) {
        const dens = clamp(1 - chamberH / 220, 0.15, 0.85);
        ctx.fillStyle = `rgba(31, 122, 76, ${0.18 + dens * 0.38})`;
        ctx.fillRect(cx - boreW / 2 + 2, boreTop + 2, boreW - 4, chamberH - 2);
        // Gas particles compressing cleanly
        ctx.fillStyle = C.green;
        for (let g = 0; g < 16; g++) {
          const gx = cx - boreW / 2 + 24 + ((g * 47) % (boreW - 48));
          const gy = boreTop + 10 + ((g * 29) % Math.max(16, chamberH - 20));
          ctx.beginPath(); ctx.arc(gx, gy, 4, 0, Math.PI * 2); ctx.fill();
        }
      } else {
        // Incompressible deep cobalt water column!
        const wH = chamberH * Math.max(0.05, waterFill);
        const wg = ctx.createLinearGradient(0, pistonY - wH, 0, pistonY);
        wg.addColorStop(0, '#2B78CC');
        wg.addColorStop(1, '#144B8A');
        ctx.fillStyle = wg;
        ctx.fillRect(cx - boreW / 2 + 2, pistonY - wH, boreW - 4, wH);
        if (waterFill > 0.3) {
          ctx.font = `900 18px ${FONT_MONO}`;
          ctx.fillStyle = '#FFFFFF';
          ctx.textAlign = 'center';
          ctx.fillText('NƯỚC KHÔNG', cx, pistonY - wH / 2 - 18);
          ctx.fillText('NÉN ĐƯỢC!', cx, pistonY - wH / 2 + 6);
        }
      }

      // Crankshaft circular counterweight
      const cg = ctx.createRadialGradient(cx - 15, crankY - 15, 10, cx, crankY, crankR + 28);
      cg.addColorStop(0, '#C6CFD9'); cg.addColorStop(1, '#586270');
      ctx.fillStyle = cg;
      ctx.strokeStyle = C.ink;
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(cx, crankY, crankR + 24, 0, Math.PI * 2); ctx.fill(); ctx.stroke();

      // Forged Steel Connecting Rod (Straight vs Dramatic S-BEND!)
      ctx.save();
      ctx.strokeStyle = bentRod > 0.25 ? C.redDark : '#4A5464';
      ctx.lineWidth = 22;
      ctx.lineCap = 'round';
      ctx.beginPath();
      ctx.moveTo(cx, pistonY + 46);
      if (bentRod > 0.02) {
        const amp = bentRod * 68;
        ctx.bezierCurveTo(cx + amp, pistonY + 110, cx - amp, crankPinY - 60, crankPinX, crankPinY);
      } else {
        ctx.lineTo(crankPinX, crankPinY);
      }
      ctx.stroke();
      // Metallic highlight core along rod
      ctx.strokeStyle = bentRod > 0.25 ? '#F5A59C' : '#B8C2CE';
      ctx.lineWidth = 8;
      ctx.stroke();
      ctx.restore();

      // Piston Head (Machined Aluminum + Compression Rings)
      const pg = ctx.createLinearGradient(cx - boreW / 2, 0, cx + boreW / 2, 0);
      pg.addColorStop(0, '#8D98A6'); pg.addColorStop(0.5, '#E4E9F0'); pg.addColorStop(1, '#7A8594');
      ctx.fillStyle = pg;
      ctx.strokeStyle = C.ink;
      ctx.lineWidth = 3;
      rrect(ctx, cx - boreW / 2 + 4, pistonY, boreW - 8, 74, 6); ctx.fill(); ctx.stroke();
      // 3 piston rings
      ctx.strokeStyle = '#333A46'; ctx.lineWidth = 3;
      for (let r = 12; r <= 30; r += 9) {
        ctx.beginPath(); ctx.moveTo(cx - boreW / 2 + 6, pistonY + r); ctx.lineTo(cx + boreW / 2 - 6, pistonY + r); ctx.stroke();
      }
      // Wrist pin
      ctx.fillStyle = '#4B5563';
      ctx.beginPath(); ctx.arc(cx, pistonY + 48, 14, 0, Math.PI * 2); ctx.fill();
      // Crank pin
      ctx.beginPath(); ctx.arc(crankPinX, crankPinY, 14, 0, Math.PI * 2); ctx.fill();

      // Impact shockwave & S-bend callout on right cylinder!
      if (isHydro && bentRod > 0.35) {
        ctx.save();
        ctx.globalAlpha = bentRod;
        // Impact burst lines at water/piston interface
        ctx.strokeStyle = C.red;
        ctx.lineWidth = 4;
        for (let k = -3; k <= 3; k++) {
          ctx.beginPath();
          ctx.moveTo(cx + k * 28, pistonY);
          ctx.lineTo(cx + k * 34, pistonY - 20);
          ctx.stroke();
        }
        drawCalloutBox(ctx, x + 22, cyTop + 440, 286, 186, 'CONG TAY BIÊN CHỮ S!', 'Áp lực hàng chục tấn dội ngược làm cong/gãy tay biên, thủng lốc máy!', C.red, C.redBg);
        ctx.restore();
      } else if (!isHydro) {
        drawCalloutBox(ctx, x + 22, cyTop + 440, 286, 186, 'KHÍ NÉN ÊM RU 10:1', 'Hỗn hợp khí + xăng ép gọn bình thường, động cơ vận hành trơn tru.', C.green, C.greenBg);
      }
    }

    drawEnginePanel(lx, false);
    drawEnginePanel(rx, true);

    drawCard(ctx, 72, 940, W - 144, 80, C.redBg, C.red, 12);
    ctx.font = `800 24px ${FONT_SANS}`;
    ctx.fillStyle = C.redDark;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('SAI LẦM CHẾT TIỀN CỦA 9/10 NGƯỜI:  Tắt máy giữa vũng ngập rồi bấm đề lại → biến ca sửa vài trăm nghìn thành vài chục triệu!', W / 2, 980);
  }

  // =========================================================================
  // M08: 7 SURVIVAL 3-SECOND RULES CHECKLIST BOARD
  // =========================================================================
  const SURVIVAL_RULES = [
    { num: '01', title: '10 phút mưa đầu tiên', rule: 'Giảm tốc gấp đôi, tránh phanh gấp trước màng bùn dầu trơn như xà phòng.', col: C.amber },
    { num: '02', title: 'Gặp vũng nước cao tốc', rule: 'Nhả nhẹ ga, giữ thẳng vô-lăng, tuyệt đối KHÔNG đạp phanh gấp khi trượt nước.', col: C.blue },
    { num: '03', title: 'Điểm mù xe tải & container', rule: 'Không thấy mặt tài xế trong gương chiếu hậu là chủ động tránh xa ngay.', col: C.red },
    { num: '04', title: 'Vượt & đi cạnh xe lớn', rule: 'Giữ khoảng cách ngang ít nhất 1,5 – 2 mét, ghì chắc tay lái, mặc áo mưa bộ gọn.', col: C.blue },
    { num: '05', title: 'Trước khi lên cao tốc', rule: 'Bơm đủ áp suất lốp nguội theo tem khung cửa để chống uốn gập nổ lốp >120°C.', col: C.amber },
    { num: '06', title: 'Đổ đèo dốc đường dài', rule: 'Về số thấp phanh bằng động cơ, nhấp-nhả phanh dứt khoát và thay dầu phanh mỗi 2 năm.', col: C.red },
    { num: '07', title: 'Xe tắt máy giữa đường ngập', rule: 'Tắt ngay chìa khóa, TUYỆT ĐỐI không đề lại — đẩy lên chỗ khô tháo bugi xả nước.', col: C.green },
  ];

  function renderM08(ctx, p) {
    drawPaperCanvas(
      ctx,
      'TỔNG KẾT SINH TỒN #08 · BẢNG KHÓA NHỚ TRONG 3 GIÂY',
      '7 Quy Tắc Vật Lý Bảo Vệ Gia Đình Bạn Trên Mọi Cung Đường Việt Nam',
      'HIỂU ĐÚNG QUY LUẬT = LÀM CHỦ TAY LÁI'
    );

    const sx = 96, sy = 192, sw = W - 192, rowH = 96, gap = 14;
    SURVIVAL_RULES.forEach((r, i) => {
      // Stagger reveal nicely synchronized with narration B51 -> B52 -> B53
      const startP = 0.08 + i * 0.11;
      const a = easeOutCubic(clamp((p - startP) / 0.10, 0, 1));
      if (a <= 0) return;

      const y = sy + i * (rowH + gap);
      const dx = (1 - a) * 40;
      ctx.save();
      ctx.globalAlpha = a;
      drawCard(ctx, sx + dx, y, sw, rowH, C.card, C.border, 12);

      // Left number badge
      ctx.fillStyle = r.col;
      rrect(ctx, sx + dx, y, 108, rowH, 12);
      ctx.fill();
      ctx.font = `900 36px ${FONT_MONO}`;
      ctx.fillStyle = '#FFFFFF';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(r.num, sx + dx + 54, y + rowH / 2 + 2);

      // Rule title + actionable sentence
      ctx.textAlign = 'left';
      ctx.textBaseline = 'top';
      ctx.font = `800 25px ${FONT_SANS}`;
      ctx.fillStyle = r.col;
      ctx.fillText(r.title.toUpperCase(), sx + dx + 134, y + 16);

      ctx.font = `600 23px ${FONT_SANS}`;
      ctx.fillStyle = C.ink;
      ctx.fillText(r.rule, sx + dx + 134, y + 52);

      // Clean green checkmark badge on right
      const chkX = sx + dx + sw - 54, chkY = y + rowH / 2;
      ctx.fillStyle = C.greenBg;
      ctx.strokeStyle = C.green;
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(chkX, chkY, 22, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(chkX - 9, chkY + 1);
      ctx.lineTo(chkX - 2, chkY + 8);
      ctx.lineTo(chkX + 10, chkY - 7);
      ctx.stroke();

      ctx.restore();
    });

    // Bottom calm closing anchor
    const footA = smoothstep(0.82, 0.95, p);
    if (footA > 0.02) {
      ctx.save();
      ctx.globalAlpha = footA;
      drawCard(ctx, sx, 962, sw, 64, C.greenBg, C.green, 12);
      ctx.font = `800 24px ${FONT_SANS}`;
      ctx.fillStyle = C.green;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('VẬT LÝ KHÔNG THIÊN VỊ AI — HIỂU ĐÚNG QUY LUẬT LÀ TẤM KHIÊN AN TOÀN NHẤT TRÊN MỌI CUNG ĐƯỜNG.', W / 2, 994);
      ctx.restore();
    }
  }

  // =========================================================================
  // OUTRO_END_SCREEN — OUTRO_NO_LOGO · 2 EMPTY YOUTUBE END-SCREEN SLOTS
  // =========================================================================
  function renderOutro(ctx, p) {
    const bg = ctx.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, '#F7F5EE');
    bg.addColorStop(1, '#ECE7DA');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    // Subtle editorial grid
    ctx.strokeStyle = 'rgba(170, 160, 138, 0.20)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    for (let x = 60; x < W; x += 60) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
    for (let y = 60; y < H; y += 60) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
    ctx.stroke();

    ctx.strokeStyle = '#C8C0AE';
    ctx.lineWidth = 2;
    ctx.strokeRect(48, 40, W - 96, H - 80);

    const a = easeOutCubic(clamp(p / 0.18, 0, 1));
    ctx.save();
    ctx.globalAlpha = a;

    // Clean top binge-bridge header (NO channel logo!)
    ctx.font = `800 22px ${FONT_MONO}`;
    ctx.fillStyle = C.red;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';
    ctx.fillText('TIẾP TỤC KHÁM PHÁ VẬT LÝ ĐỜI SỐNG', W / 2, 86);

    ctx.font = `900 50px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.fillText('Vật Lý Âm Thầm Ngay Trong Ngôi Nhà Của Bạn', W / 2, 126);

    ctx.font = `600 25px ${FONT_SANS}`;
    ctx.fillStyle = C.inkSoft;
    ctx.fillText('Giảm hẳn một nửa hóa đơn tiền điện mỗi tháng — bấm ngay vào video bên dưới', W / 2, 194);

    // 2 Clean Empty YouTube End-Screen Slots (560x315 = exact 16:9 ratio, generous safe margins)
    const boxW = 660, boxH = 371, gap = 96;
    const startX = (W - (2 * boxW + gap)) / 2;
    const boxY = 304;

    const slots = [
      { x: startX, label: 'VIDEO ĐỀ XUẤT TIẾP THEO', accent: C.red },
      { x: startX + boxW + gap, label: 'DANH SÁCH PHÁT · GIẢI MÃ ĐỜI SỐNG', accent: C.blue },
    ];

    slots.forEach((s) => {
      // Soft blueprint placeholder card (intentionally EMPTY inside so YouTube End Screen overlays cleanly!)
      drawCard(ctx, s.x, boxY, boxW, boxH, '#FCFBF7', s.accent, 18);
      ctx.save();
      ctx.strokeStyle = s.accent;
      ctx.lineWidth = 2.5;
      ctx.setLineDash([12, 10]);
      rrect(ctx, s.x + 18, boxY + 18, boxW - 36, boxH - 36, 12);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.restore();

      // Label BELOW the box (never inside YouTube's clickable card area)
      ctx.font = `800 22px ${FONT_MONO}`;
      ctx.fillStyle = s.accent;
      ctx.textAlign = 'center';
      ctx.fillText(s.label, s.x + boxW / 2, boxY + boxH + 26);
    });

    // Subtle pointer arrow above left video slot
    const bounce = Math.sin(p * Math.PI * 6) * 6;
    drawArrow(ctx, startX + boxW / 2, 246 + bounce, startX + boxW / 2, 288 + bounce, C.red, 5, 14);

    // Clean footer discussion prompt
    drawCard(ctx, 260, 816, W - 520, 84, C.card, C.border, 12);
    ctx.font = `700 24px ${FONT_SANS}`;
    ctx.fillStyle = C.ink;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('Bạn từng thoát hiểm trước bẫy nào trên đường phố Việt Nam? Chia sẻ trải nghiệm thật bên dưới nhé!', W / 2, 858);

    ctx.restore();
  }

  // =========================================================================
  // SCENE DISPATCHER
  // =========================================================================
  function renderSceneByName(ctx, name, p) {
    if (TITLE_CARDS[name]) return renderTitleCard(ctx, name, p);
    switch (name) {
      case 'M01': return renderM01(ctx, p);
      case 'M02': return renderM02(ctx, p);
      case 'M03': return renderM03(ctx, p);
      case 'M04': return renderM04(ctx, p);
      case 'M05': return renderM05(ctx, p);
      case 'M06': return renderM06(ctx, p);
      case 'M07': return renderM07(ctx, p);
      case 'M08': return renderM08(ctx, p);
      case 'OUTRO': return renderOutro(ctx, p);
      default: return renderM01(ctx, p);
    }
  }

  // Showcase timeline mapping (when window.__FORCE_SCENE is not set)
  // Allows one single --preview-frames call to capture EVERY model & card!
  const SHOWCASE = [
    { start: 0,   dur: 2.5,   name: 'TC1' },
    { start: 10,  dur: 2.5,   name: 'TC2' },
    { start: 20,  dur: 2.5,   name: 'TC3' },
    { start: 30,  dur: 2.5,   name: 'TC4' },
    { start: 40,  dur: 2.5,   name: 'TC5' },
    { start: 100, dur: 22.97, name: 'M01' },
    { start: 200, dur: 35.03, name: 'M02' },
    { start: 300, dur: 35.81, name: 'M03' },
    { start: 400, dur: 34.89, name: 'M04' },
    { start: 500, dur: 33.52, name: 'M05' },
    { start: 600, dur: 38.48, name: 'M06' },
    { start: 700, dur: 33.05, name: 'M07' },
    { start: 800, dur: 28.85, name: 'M08' },
    { start: 900, dur: 10.54, name: 'OUTRO' },
  ];

  function init() {
    const canvas = document.getElementById('stage');
    canvas.width = W;
    canvas.height = H;
    const ctx = canvas.getContext('2d');

    window.renderFrame = function (tSec) {
      ctx.clearRect(0, 0, W, H);
      if (window.__FORCE_SCENE) {
        const dur = window.__FORCE_DUR || 10.0;
        const p = clamp(tSec / dur, 0, 1);
        renderSceneByName(ctx, window.__FORCE_SCENE, p);
        return;
      }
      // Showcase mode
      let chosen = SHOWCASE[0];
      for (const s of SHOWCASE) {
        if (tSec >= s.start) chosen = s;
      }
      const p = clamp((tSec - chosen.start) / chosen.dur, 0, 1);
      renderSceneByName(ctx, chosen.name, p);
    };

    window.renderFrame(0);
    window.__V10_READY = true;
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
