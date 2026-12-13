// Canvas 2D animations for abstract meanings: charts, particles and relationship diagrams.
export interface Palette {
  ink: string;
  muted: string;
  accent: string;
  paper: string;
  good: string;
  bad: string;
  warn: string;
}
type Draw = (ctx: CanvasRenderingContext2D, o: { w: number; h: number; t: number; bt: number; beat: number; labels: Record<string, string>; c: Palette }) => void;

const clamp = (x: number) => Math.max(0, Math.min(1, x));
const ease = (x: number) => { x = clamp(x); return x * x * (3 - 2 * x); };
function text(ctx: CanvasRenderingContext2D, s: string, x: number, y: number, color: string, size = 15, align: CanvasTextAlign = "center", weight = "600") {
  ctx.fillStyle = color;
  ctx.font = `${weight} ${size}px "Segoe UI", "Microsoft YaHei", sans-serif`;
  ctx.textAlign = align;
  ctx.textBaseline = "middle";
  ctx.fillText(s, x, y);
}
function dot(ctx: CanvasRenderingContext2D, x: number, y: number, r: number, color: string) {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.arc(x, y, r, 0, Math.PI * 2);
  ctx.fill();
}
function personIcon(ctx: CanvasRenderingContext2D, x: number, y: number, s: number, color: string) {
  dot(ctx, x, y - s * 0.9, s * 0.35, color);
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.ellipse(x, y, s * 0.5, s * 0.45, 0, Math.PI, 0);
  ctx.fill();
}
function axes(ctx: CanvasRenderingContext2D, x0: number, y0: number, x1: number, y1: number, c: Palette, label: string) {
  ctx.strokeStyle = c.muted;
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.moveTo(x0, y1);
  ctx.lineTo(x0, y0);
  ctx.lineTo(x1, y0);
  ctx.stroke();
  text(ctx, label, x0 + 6, y1 - 12, c.muted, 13, "left");
}

const kinds: Record<string, Draw> = {
  luck: (ctx, { w, h, bt, labels, c }) => {
    const r = Math.min(w, h) * 0.28, x = w / 2, y = h / 2 + 10;
    const k = ease(bt / 2.5);
    ctx.fillStyle = c.paper;
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = c.good;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * k); ctx.fill();
    for (let i = 0; i < 4; i++) dot(ctx, x + Math.cos(i * 1.57 + Math.PI / 4) * r * 0.18, y + Math.sin(i * 1.57 + Math.PI / 4) * r * 0.18, r * 0.16, "#ffffffcc");
    text(ctx, `${labels.part ?? ""}`.replace("100", String(Math.round(k * 100))), x, y + r + 26, c.ink, 18);
    if (k >= 1) text(ctx, labels.whole ?? "", x, y - r - 22, c.accent, 18);
  },
  burn: (ctx, { w, h, t, bt, beat, labels, c }) => {
    const barX = w / 2 - 30, barW = 60, top = h * 0.18, bottom = h * 0.85;
    const intake = beat === 0 ? ease(bt / 3) : 1;
    const burned = beat >= 1 ? ease((bt - 0.5) / 4) * 0.6 : 0;
    const level = intake - burned;
    ctx.strokeStyle = c.muted; ctx.lineWidth = 2; ctx.strokeRect(barX, top, barW, bottom - top);
    const grad = ctx.createLinearGradient(0, bottom, 0, top);
    grad.addColorStop(0, "#ffb703"); grad.addColorStop(1, "#fb5607");
    ctx.fillStyle = grad;
    ctx.fillRect(barX + 2, bottom - (bottom - top) * level, barW - 4, (bottom - top) * level - 2);
    text(ctx, "kcal", barX + barW / 2, bottom + 18, c.muted, 13);
    for (let i = 0; i < 5; i++) {
      const k = (t * 0.5 + i / 5) % 1;
      if (beat === 0 || intake < 1) dot(ctx, w * 0.15 + k * (barX - w * 0.15), top + 40 + i * 22, 9, ["#e76f51", "#f4a261", "#e9c46a", "#90be6d", "#d4a373"][i]);
    }
    text(ctx, labels.in ?? "", w * 0.2, top - 6, c.ink, 14);
    if (beat >= 1) {
      const rx = w * 0.82 + Math.sin(t * 4) * 6;
      personIcon(ctx, rx, h * 0.6, 22, c.accent);
      for (let i = 0; i < 8; i++) { const k = (t * 0.8 + i / 8) % 1; dot(ctx, barX + barW + k * (rx - barX - barW - 30), top + 30 + Math.sin(i * 3 + t) * 20, 5 * (1 - k) + 2, "#fb5607"); }
      text(ctx, labels.out ?? "", w * 0.8, top - 6, c.ink, 14);
    }
  },
  minimum: (ctx, { w, h, bt, labels, c }) => {
    const base = h * 0.82, line = h * 0.6;
    const heights = [0.55, 0.45, 0.62, 0.5];
    heights.forEach((v, i) => {
      const x = w * 0.2 + i * w * 0.17;
      const target = base - line;
      const k = ease(bt / 3 - i * 0.15);
      const height = (h * v) * (1 - k) + (base - line) * k;
      ctx.fillStyle = k >= 1 ? c.accent : c.muted;
      ctx.fillRect(x, base - Math.max(height, target * k), w * 0.1, Math.max(height, target * k));
    });
    ctx.setLineDash([8, 6]); ctx.strokeStyle = c.bad; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(w * 0.12, line); ctx.lineTo(w * 0.9, line); ctx.stroke(); ctx.setLineDash([]);
    text(ctx, labels.line ?? "", w * 0.88, line - 14, c.bad, 14, "right");
  },
  sour: (ctx, { w, h, t, bt, beat, labels, c }) => {
    const ax = w * 0.25, bx = w * 0.75, y = h * 0.55;
    const k = beat >= 1 ? ease(bt / 4) : 0;
    const col = `rgb(${Math.round(76 + (192 - 76) * k)},${Math.round(175 - (175 - 57) * k)},${Math.round(80 - (80 - 43) * k)})`;
    ctx.strokeStyle = col; ctx.lineWidth = 8 - k * 4; ctx.lineCap = "round";
    const gap = k > 0.7 ? (k - 0.7) * 60 : 0;
    ctx.beginPath();
    for (let x = ax + 40; x <= w / 2 - gap; x += 4) ctx.lineTo(x, y + Math.sin(x / 12 + t * 5) * 8 * k);
    ctx.stroke();
    ctx.beginPath();
    for (let x = w / 2 + gap; x <= bx - 40; x += 4) ctx.lineTo(x, y + Math.sin(x / 12 + t * 5) * 8 * k);
    ctx.stroke();
    [ax, bx].forEach((x, i) => {
      dot(ctx, x, y, 38, i ? "#7c8fb0" : c.accent);
      text(ctx, i ? labels.b ?? "B" : labels.a ?? "A", x, y + 60, c.ink, 14);
      const mouth = 1 - 2 * k;
      ctx.strokeStyle = "#fff"; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(x - 12, y + 10); ctx.quadraticCurveTo(x, y + 10 + 10 * mouth, x + 12, y + 10); ctx.stroke();
      dot(ctx, x - 10, y - 8, 3.5, "#fff"); dot(ctx, x + 10, y - 8, 3.5, "#fff");
    });
    text(ctx, k > 0.5 ? labels.bad ?? "" : labels.good ?? "", w / 2, h * 0.22, k > 0.5 ? c.bad : c.good, 17);
  },
  spread: (ctx, { w, h, bt, labels, c }) => {
    const cx = w * 0.2, cy = h * 0.55;
    const team = Array.from({ length: 7 }, (_, i) => ({ x: w * 0.5 + (i % 4) * w * 0.12, y: h * 0.3 + Math.floor(i / 4) * h * 0.32 + (i % 2) * 18 }));
    dot(ctx, cx, cy, 16, c.bad);
    text(ctx, labels.seed ?? "", cx, cy + 34, c.ink, 13);
    team.forEach((p, i) => {
      const arrive = 0.8 + i * 0.45;
      const k = clamp((bt - i * 0.45) / 0.8);
      if (k > 0 && k < 1) text(ctx, "?", cx + (p.x - cx) * k, cy + (p.y - cy) * k - Math.sin(k * Math.PI) * 30, c.warn, 18, "center", "800");
      const doubt = bt > arrive;
      personIcon(ctx, p.x, p.y, 18, doubt ? c.warn : c.good);
      if (doubt) text(ctx, "?", p.x + 16, p.y - 28, c.warn, 16, "center", "800");
    });
    text(ctx, labels.team ?? "", w * 0.68, h * 0.9, c.muted, 13);
  },
  block: (ctx, { w, h, t, bt, labels, c }) => {
    const wall = ease(bt / 1.5);
    const wx = w * 0.55;
    for (let i = 0; i < 60; i++) {
      const k = (t * 0.25 + i / 60) % 1;
      let x = w * 0.08 + k * w * 0.85;
      const y = h * 0.5 + Math.sin(i * 7.3) * h * 0.3 * Math.min(1, k * 2);
      if (wall > 0.8 && x > wx - 8) x = wx - 8 - (i % 5) * 6;
      dot(ctx, x, y, 4, c.bad);
    }
    ctx.fillStyle = c.accent;
    ctx.fillRect(wx, h * 0.5 - h * 0.38 * wall, 12, h * 0.76 * wall);
    text(ctx, labels.spread ?? "", w * 0.22, h * 0.1, c.bad, 14);
    if (wall > 0.5) text(ctx, labels.barrier ?? "", wx + 6, h * 0.94, c.accent, 14);
  },
  filter: (ctx, { w, h, bt, labels, c }) => {
    const scores = [0.9, 0.3, 0.75, 0.2, 0.85, 0.35];
    const phase = bt % 7;
    scores.forEach((s, i) => {
      const x = w * 0.12 + i * w * 0.13, y0 = h * 0.25;
      const poor = s < 0.5;
      const k = poor ? ease((phase - 1.5 - i * 0.2) / 1.2) : 0;
      ctx.globalAlpha = 1 - k * 0.85;
      ctx.fillStyle = c.paper; ctx.strokeStyle = poor && k > 0 ? c.bad : c.muted; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.roundRect(x, y0 + k * h * 0.45, w * 0.1, h * 0.35, 8); ctx.fill(); ctx.stroke();
      ctx.fillStyle = poor ? c.bad : c.good;
      ctx.fillRect(x + 8, y0 + k * h * 0.45 + h * 0.3 - h * 0.25 * s, w * 0.1 - 16, h * 0.25 * s);
      ctx.globalAlpha = 1;
    });
    text(ctx, labels.keep ?? "", w * 0.5, h * 0.12, c.good, 14);
    text(ctx, labels.drop ?? "", w * 0.5, h * 0.94, c.bad, 14);
  },
  wave: (ctx, { w, h, t, beat, labels, c }) => {
    const x0 = w * 0.08, x1 = w * 0.95, mid = h * 0.52;
    axes(ctx, x0, h * 0.88, x1, h * 0.1, c, labels.y ?? "");
    const amp = beat >= 1 ? h * 0.28 : h * 0.12;
    if (beat >= 1) {
      ctx.setLineDash([6, 6]); ctx.strokeStyle = c.muted;
      [mid - amp, mid + amp].forEach((y) => { ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke(); });
      ctx.setLineDash([]);
      text(ctx, labels.between ?? "", x1, mid - amp - 12, c.muted, 13, "right");
      text(ctx, labels.wide ?? "", x0 + 10, h * 0.94, c.accent, 14, "left");
    }
    ctx.strokeStyle = c.accent; ctx.lineWidth = 3; ctx.beginPath();
    for (let x = x0; x <= x1; x += 3) {
      const p = (x - x0) / 40 + t * 1.5;
      ctx.lineTo(x, mid - Math.sin(p) * amp * (0.7 + 0.3 * Math.sin(p * 0.37)));
    }
    ctx.stroke();
  },
  decline: (ctx, { w, h, bt, beat, labels, c }) => {
    const x0 = w * 0.08, x1 = w * 0.95;
    axes(ctx, x0, h * 0.88, x1, h * 0.1, c, labels.activity ?? "");
    const k = ease(bt / 3);
    if (beat >= 1) {
      ctx.fillStyle = "rgba(192,57,43,0.12)";
      ctx.fillRect(x0 + (x1 - x0) * 0.55, h * 0.1, (x1 - x0) * 0.45, h * 0.78);
      text(ctx, labels.zone ?? "", x0 + (x1 - x0) * 0.78, h * 0.16, c.bad, 14);
    }
    ctx.strokeStyle = c.accent; ctx.lineWidth = 3; ctx.beginPath();
    const end = beat === 0 ? k : 1;
    for (let i = 0; i <= 60 * end; i++) {
      const p = i / 60;
      const y = h * 0.3 + (p < 0.5 ? Math.sin(p * 20) * 8 : (p - 0.5) * h * 0.9 + Math.sin(p * 20) * 6);
      ctx.lineTo(x0 + (x1 - x0) * p, y);
    }
    ctx.stroke();
    if (beat >= 2) {
      text(ctx, labels.jobs ?? "", w * 0.2, h * 0.94, c.muted, 13);
      const n = Math.max(1, 6 - Math.floor(bt * 1.2));
      for (let i = 0; i < 6; i++) personIcon(ctx, w * 0.32 + i * 26, h * 0.95, 10, i < n ? c.good : "rgba(128,128,128,0.25)");
    }
  },
  repeat: (ctx, { w, h, t, labels, c }) => {
    const dx = w * 0.22, dy = h * 0.55, hx = w * 0.75, hy = h * 0.5;
    const beatK = (t * 1.6) % 1;
    ctx.fillStyle = "#b5223b"; ctx.fillRect(dx - 45, dy - 25, 90, 55);
    ctx.fillStyle = "#f5f0e6"; ctx.beginPath(); ctx.ellipse(dx, dy - 25, 45, 12, 0, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = c.accent; ctx.lineWidth = 3; ctx.globalAlpha = 1 - beatK;
    ctx.beginPath(); ctx.arc(dx, dy - 25, 50 + beatK * 50, 0, Math.PI * 2); ctx.stroke(); ctx.globalAlpha = 1;
    const fill = Math.min(1, (t % 12) / 9);
    ctx.fillStyle = c.paper; ctx.strokeStyle = c.muted; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(hx, hy, 60, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.save(); ctx.beginPath(); ctx.arc(hx, hy, 58, 0, Math.PI * 2); ctx.clip();
    ctx.fillStyle = c.accent; ctx.globalAlpha = 0.35; ctx.fillRect(hx - 60, hy + 60 - 120 * fill, 120, 120 * fill); ctx.restore(); ctx.globalAlpha = 1;
    text(ctx, labels.message ?? "", dx + (hx - dx) * beatK, hy - 80 + Math.sin(beatK * Math.PI) * -20, c.accent, 14);
    text(ctx, "× " + (1 + Math.floor(t * 1.6)), dx, dy + 55, c.muted, 14);
  },
  longing: (ctx, { w, h, t, labels, c }) => {
    const px = w * 0.2, py = h * 0.62, hx = w * 0.8, hy = h * 0.42;
    ctx.setLineDash([5, 7]); ctx.strokeStyle = c.muted; ctx.beginPath(); ctx.moveTo(px, py - 30); ctx.quadraticCurveTo(w / 2, h * 0.1, hx, hy); ctx.stroke(); ctx.setLineDash([]);
    personIcon(ctx, px, py, 26, c.accent);
    text(ctx, labels.person ?? "", px, py + 26, c.ink, 13);
    ctx.fillStyle = "#c06c3e"; ctx.beginPath(); ctx.moveTo(hx - 34, hy); ctx.lineTo(hx, hy - 30); ctx.lineTo(hx + 34, hy); ctx.fill();
    ctx.fillStyle = "#e9d8b4"; ctx.fillRect(hx - 26, hy, 52, 40);
    text(ctx, labels.home ?? "", hx, hy + 60, c.ink, 13);
    for (let i = 0; i < 6; i++) {
      const k = (t * 0.25 + i / 6) % 1;
      const x = (1 - k) * (1 - k) * px + 2 * (1 - k) * k * (w / 2) + k * k * hx;
      const y = (1 - k) * (1 - k) * (py - 30) + 2 * (1 - k) * k * (h * 0.1) + k * k * hy;
      text(ctx, "♥", x, y, "#ff6b8b", 18 - k * 6);
    }
  },
  inbox: (ctx, { w, h, bt, labels, c }) => {
    text(ctx, labels.inbox ?? "", w * 0.5, h * 0.1, c.muted, 14);
    const n = Math.min(7, 1 + Math.floor(bt * 1.5));
    for (let i = 0; i < n; i++) {
      const junk = i % 3 !== 1;
      ctx.fillStyle = junk ? "rgba(192,57,43,0.12)" : c.paper;
      ctx.fillRect(w * 0.2, h * 0.17 + i * h * 0.1, w * 0.6, h * 0.08);
      text(ctx, junk ? "✉ junk mail" : "✉ mail", w * 0.23, h * 0.21 + i * h * 0.1, junk ? c.bad : c.ink, 13, "left");
    }
  },
};

export function drawAbstract(ctx: CanvasRenderingContext2D, kind: string, o: Parameters<Draw>[1]) {
  ctx.clearRect(0, 0, o.w, o.h);
  (kinds[kind] ?? kinds.wave)(ctx, o);
}
export const drawnKinds = Object.keys(kinds);
