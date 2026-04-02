"use strict";

/* ============================================================
   App — Interactive demos for The Catch-All Collapse
   ============================================================ */

// ---- Colors (keep in sync with CSS vars) ----
const C = {
  h1: '#c25450',
  h2: '#3b82f6',
  h3: '#8b5cf6',
  hc: '#64748b',
  agent1: '#10b981',
  agent2: '#f59e0b',
  grid: '#e2e8f0',
  gridDark: '#334155',
  text: '#1a1a2e',
  textDark: '#e2e8f0',
  muted: '#94a3b8',
};

const HYP_COLORS = [C.h1, C.h2, C.h3, C.hc];

function isDark() {
  return document.documentElement.classList.contains('dark');
}

function gridColor() { return isDark() ? C.gridDark : C.grid; }
function textColor() { return isDark() ? C.textDark : C.text; }

// ---- Utility ----
function pct(v) { return (v * 100).toFixed(1) + '%'; }
function pct0(v) { return (v * 100).toFixed(0) + '%'; }

function clearCanvas(ctx) {
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
}

function setupCanvas(canvas, w, h) {
  const dpr = window.devicePixelRatio || 1;
  canvas.width = w * dpr;
  canvas.height = h * dpr;
  canvas.style.width = w + 'px';
  canvas.style.height = h + 'px';
  const ctx = canvas.getContext('2d');
  ctx.scale(dpr, dpr);
  return ctx;
}

/* ============================================================
   DEMO 1 — Posterior Sensitivity
   ============================================================ */
function initDemo1() {
  const s = BayesEngine.SCENARIOS.theoryComparison;
  const sliderPc = document.getElementById('demo1-pc');
  const sliderLc = document.getElementById('demo1-lc');
  const valPc = document.getElementById('demo1-pc-val');
  const valLc = document.getElementById('demo1-lc-val');
  const canvas = document.getElementById('demo1-chart');
  const statMin = document.getElementById('demo1-stat-min');
  const statMax = document.getElementById('demo1-stat-max');
  const statRange = document.getElementById('demo1-stat-range');

  function draw() {
    const pc = parseFloat(sliderPc.value);
    const lc = parseFloat(sliderLc.value);
    valPc.textContent = pc.toFixed(2);
    valLc.textContent = lc.toFixed(2);

    // Rescale named priors so sum = 1 - pc
    const origSum = s.priorsNamed.reduce((a, b) => a + b, 0);
    const scale = (1 - pc) / origSum;
    const priors = s.priorsNamed.map(p => p * scale);

    const result = BayesEngine.posteriorWithCatchall(priors, pc, s.likelihoodsNamed, lc);
    const posteriors = [...result.named, result.catchall];
    const labels = [...s.names, 'Catch-all (Hc)'];

    // Sensitivity range for H1
    const range = BayesEngine.posteriorSensitivityRange(priors, pc, s.likelihoodsNamed, 0);
    statMin.textContent = pct(range.min);
    statMax.textContent = pct(range.max);
    statRange.textContent = (range.width * 100).toFixed(1) + 'pp';

    drawBarChart(canvas, posteriors, labels, HYP_COLORS, range);
  }

  sliderPc.addEventListener('input', draw);
  sliderLc.addEventListener('input', draw);
  draw();
}

function drawBarChart(canvas, values, labels, colors, range) {
  const w = canvas.parentElement.clientWidth;
  const h = 280;
  const ctx = setupCanvas(canvas, w, h);
  clearCanvas(ctx);

  const pad = { top: 30, right: 20, bottom: 50, left: 50 };
  const chartW = w - pad.left - pad.right;
  const chartH = h - pad.top - pad.bottom;
  const n = values.length;
  const barW = Math.min(80, (chartW / n) * 0.6);
  const gap = (chartW - barW * n) / (n + 1);

  // Grid
  ctx.strokeStyle = gridColor();
  ctx.lineWidth = 0.5;
  ctx.font = `11px Inter, sans-serif`;
  ctx.fillStyle = C.muted;
  ctx.textAlign = 'right';
  for (let tick = 0; tick <= 1; tick += 0.2) {
    const y = pad.top + chartH * (1 - tick);
    ctx.beginPath();
    ctx.moveTo(pad.left, y);
    ctx.lineTo(w - pad.right, y);
    ctx.stroke();
    ctx.fillText(pct0(tick), pad.left - 6, y + 4);
  }

  // Range band for H1 (first bar)
  if (range) {
    const x0 = pad.left + gap;
    const yMin = pad.top + chartH * (1 - range.max);
    const yMax = pad.top + chartH * (1 - range.min);
    ctx.fillStyle = 'rgba(245, 158, 11, 0.15)';
    ctx.fillRect(x0 - 4, yMin, barW + 8, yMax - yMin);
    // Dashed lines
    ctx.setLineDash([4, 3]);
    ctx.strokeStyle = 'rgba(245, 158, 11, 0.6)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(x0 - 4, yMin);
    ctx.lineTo(x0 + barW + 4, yMin);
    ctx.moveTo(x0 - 4, yMax);
    ctx.lineTo(x0 + barW + 4, yMax);
    ctx.stroke();
    ctx.setLineDash([]);
  }

  // Bars
  for (let i = 0; i < n; i++) {
    const x = pad.left + gap * (i + 1) + barW * i;
    const barH = chartH * Math.max(values[i], 0);
    const y = pad.top + chartH - barH;

    ctx.fillStyle = colors[i];
    ctx.beginPath();
    const r = 3;
    ctx.moveTo(x + r, y);
    ctx.lineTo(x + barW - r, y);
    ctx.quadraticCurveTo(x + barW, y, x + barW, y + r);
    ctx.lineTo(x + barW, pad.top + chartH);
    ctx.lineTo(x, pad.top + chartH);
    ctx.lineTo(x, y + r);
    ctx.quadraticCurveTo(x, y, x + r, y);
    ctx.fill();

    // Value label
    ctx.fillStyle = textColor();
    ctx.font = `bold 12px "JetBrains Mono", monospace`;
    ctx.textAlign = 'center';
    ctx.fillText(pct(values[i]), x + barW / 2, y - 6);

    // Label
    ctx.fillStyle = C.muted;
    ctx.font = `11px Inter, sans-serif`;
    const lbl = labels[i].length > 14 ? labels[i].slice(0, 14) + '..' : labels[i];
    ctx.fillText(lbl, x + barW / 2, pad.top + chartH + 16);
  }

  // Baseline
  ctx.strokeStyle = gridColor();
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(pad.left, pad.top + chartH);
  ctx.lineTo(w - pad.right, pad.top + chartH);
  ctx.stroke();
}

/* ============================================================
   DEMO 2 — Divergent Agents
   ============================================================ */
function initDemo2() {
  const s = BayesEngine.SCENARIOS.divergentAgents;
  const numSteps = s.evidenceSequence.length;
  let currentStep = 0;

  const btnPrev = document.getElementById('demo2-prev');
  const btnNext = document.getElementById('demo2-next');
  const btnReset = document.getElementById('demo2-reset');
  const btnAll = document.getElementById('demo2-all');
  const stepLabel = document.getElementById('demo2-step');
  const canvas = document.getElementById('demo2-chart');
  const gapDisplay = document.getElementById('demo2-gap');

  // Pre-compute all histories
  const hist1 = BayesEngine.sequentialUpdateWithCatchall(
    s.priorsNamed, s.priorCatchall, s.evidenceSequence, new Array(numSteps).fill(s.agent1CatchallLikelihood)
  );
  const hist2 = BayesEngine.sequentialUpdateWithCatchall(
    s.priorsNamed, s.priorCatchall, s.evidenceSequence, new Array(numSteps).fill(s.agent2CatchallLikelihood)
  );

  // Add initial state
  const init = { named: [...s.priorsNamed], catchall: s.priorCatchall };
  const full1 = [init, ...hist1];
  const full2 = [init, ...hist2];

  function draw() {
    stepLabel.textContent = currentStep === 0
      ? 'Prior (no evidence)'
      : `After evidence ${currentStep} of ${numSteps}`;

    btnPrev.disabled = currentStep === 0;
    btnNext.disabled = currentStep >= numSteps;

    const gap = Math.abs(full1[currentStep].named[0] - full2[currentStep].named[0]);
    gapDisplay.textContent = (gap * 100).toFixed(1) + 'pp';

    drawDivergenceChart(canvas, full1, full2, currentStep, s, numSteps);
  }

  btnNext.addEventListener('click', () => { if (currentStep < numSteps) { currentStep++; draw(); } });
  btnPrev.addEventListener('click', () => { if (currentStep > 0) { currentStep--; draw(); } });
  btnReset.addEventListener('click', () => { currentStep = 0; draw(); });
  btnAll.addEventListener('click', () => { currentStep = numSteps; draw(); });

  draw();
}

function drawDivergenceChart(canvas, full1, full2, step, scenario, numSteps) {
  const w = canvas.parentElement.clientWidth;
  const h = 320;
  const ctx = setupCanvas(canvas, w, h);
  clearCanvas(ctx);

  const pad = { top: 30, right: 20, bottom: 50, left: 50 };
  const chartW = w - pad.left - pad.right;
  const chartH = h - pad.top - pad.bottom;

  // Grid
  ctx.strokeStyle = gridColor();
  ctx.lineWidth = 0.5;
  ctx.font = `11px Inter, sans-serif`;
  ctx.fillStyle = C.muted;
  ctx.textAlign = 'right';
  for (let tick = 0; tick <= 1; tick += 0.2) {
    const y = pad.top + chartH * (1 - tick);
    ctx.beginPath();
    ctx.moveTo(pad.left, y);
    ctx.lineTo(w - pad.right, y);
    ctx.stroke();
    ctx.fillText(pct0(tick), pad.left - 6, y + 4);
  }

  // X labels
  ctx.textAlign = 'center';
  const xStep = chartW / numSteps;
  for (let i = 0; i <= numSteps; i++) {
    const x = pad.left + i * xStep;
    ctx.fillStyle = C.muted;
    ctx.fillText(i === 0 ? 'Prior' : `E${i}`, x, pad.top + chartH + 16);

    // Tick
    ctx.strokeStyle = gridColor();
    ctx.beginPath();
    ctx.moveTo(x, pad.top + chartH);
    ctx.lineTo(x, pad.top + chartH + 4);
    ctx.stroke();
  }

  // Baseline
  ctx.strokeStyle = gridColor();
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(pad.left, pad.top + chartH);
  ctx.lineTo(w - pad.right, pad.top + chartH);
  ctx.stroke();

  // Axis label
  ctx.save();
  ctx.translate(12, pad.top + chartH / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.fillStyle = C.muted;
  ctx.font = '11px Inter, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText('P(H1 | E)', 0, 0);
  ctx.restore();

  // Draw lines up to current step
  function drawLine(fullHist, color, isDashed) {
    if (step < 1) return;
    ctx.strokeStyle = color;
    ctx.lineWidth = 2.5;
    ctx.setLineDash(isDashed ? [6, 3] : []);
    ctx.beginPath();
    for (let i = 0; i <= step; i++) {
      const x = pad.left + i * xStep;
      const y = pad.top + chartH * (1 - fullHist[i].named[0]);
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
    ctx.setLineDash([]);
  }

  // Fill divergence area
  if (step >= 1) {
    ctx.fillStyle = 'rgba(239, 68, 68, 0.08)';
    ctx.beginPath();
    for (let i = 0; i <= step; i++) {
      const x = pad.left + i * xStep;
      const y = pad.top + chartH * (1 - full1[i].named[0]);
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    for (let i = step; i >= 0; i--) {
      const x = pad.left + i * xStep;
      const y = pad.top + chartH * (1 - full2[i].named[0]);
      ctx.lineTo(x, y);
    }
    ctx.closePath();
    ctx.fill();
  }

  drawLine(full1, C.agent1, false);
  drawLine(full2, C.agent2, true);

  // Dots
  for (let i = 0; i <= step; i++) {
    const x = pad.left + i * xStep;
    [full1, full2].forEach((hist, idx) => {
      const y = pad.top + chartH * (1 - hist[i].named[0]);
      ctx.fillStyle = idx === 0 ? C.agent1 : C.agent2;
      ctx.beginPath();
      ctx.arc(x, y, 4, 0, Math.PI * 2);
      ctx.fill();
    });
  }

  // End labels
  if (step >= 1) {
    const xEnd = pad.left + step * xStep;
    ctx.font = 'bold 12px "JetBrains Mono", monospace';
    ctx.textAlign = 'left';
    ctx.fillStyle = C.agent1;
    ctx.fillText(pct(full1[step].named[0]), xEnd + 8, pad.top + chartH * (1 - full1[step].named[0]) + 4);
    ctx.fillStyle = C.agent2;
    ctx.fillText(pct(full2[step].named[0]), xEnd + 8, pad.top + chartH * (1 - full2[step].named[0]) + 4);
  }

  // Prior dots (always visible)
  if (step === 0) {
    const x = pad.left;
    ctx.font = 'bold 12px "JetBrains Mono", monospace';
    ctx.textAlign = 'left';
    ctx.fillStyle = C.agent1;
    ctx.fillText(pct(full1[0].named[0]), x + 8, pad.top + chartH * (1 - full1[0].named[0]) + 4);
  }
}

/* ============================================================
   DEMO 3 — Historical Reconstruction
   ============================================================ */
function initDemo3() {
  const s = BayesEngine.SCENARIOS.preRelativisticPhysics;
  const sliderLc = document.getElementById('demo3-lc');
  const valLc = document.getElementById('demo3-lc-val');
  const canvas = document.getElementById('demo3-chart');
  const tableBody = document.getElementById('demo3-table-body');

  function draw() {
    const lc = parseFloat(sliderLc.value);
    valLc.textContent = lc.toFixed(2);

    const evidenceLiks = s.evidenceSequence.map(e => e.likNamed);
    const catchallLiks = new Array(s.evidenceSequence.length).fill(lc);
    const history = BayesEngine.sequentialUpdateWithCatchall(
      s.priorsNamed, s.priorCatchall, evidenceLiks, catchallLiks
    );

    const init = { named: [...s.priorsNamed], catchall: s.priorCatchall };
    const full = [init, ...history];

    drawHistoricalChart(canvas, full, s);
    updateHistoricalTable(tableBody, full, s);
  }

  sliderLc.addEventListener('input', draw);
  draw();
}

function drawHistoricalChart(canvas, fullHistory, scenario) {
  const w = canvas.parentElement.clientWidth;
  const h = 300;
  const ctx = setupCanvas(canvas, w, h);
  clearCanvas(ctx);

  const pad = { top: 30, right: 100, bottom: 50, left: 50 };
  const chartW = w - pad.left - pad.right;
  const chartH = h - pad.top - pad.bottom;
  const n = fullHistory.length - 1;
  const xStep = chartW / n;

  // Grid
  ctx.strokeStyle = gridColor();
  ctx.lineWidth = 0.5;
  ctx.font = `11px Inter, sans-serif`;
  ctx.fillStyle = C.muted;
  ctx.textAlign = 'right';
  for (let tick = 0; tick <= 1; tick += 0.2) {
    const y = pad.top + chartH * (1 - tick);
    ctx.beginPath();
    ctx.moveTo(pad.left, y);
    ctx.lineTo(w - pad.right, y);
    ctx.stroke();
    ctx.fillText(pct0(tick), pad.left - 6, y + 4);
  }

  // X labels
  ctx.textAlign = 'center';
  for (let i = 0; i <= n; i++) {
    const x = pad.left + i * xStep;
    const label = i === 0 ? 'Prior' : scenario.evidenceSequence[i - 1].desc.split(' ')[0];
    ctx.fillStyle = C.muted;
    ctx.fillText(i === 0 ? 'Prior' : `E${i}`, x, pad.top + chartH + 16);
    if (i > 0) {
      ctx.font = '9px Inter, sans-serif';
      ctx.fillText(scenario.evidenceSequence[i - 1].desc.split('(')[0].trim(), x, pad.top + chartH + 30);
      ctx.font = '11px Inter, sans-serif';
    }
  }

  // Baseline
  ctx.strokeStyle = gridColor();
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(pad.left, pad.top + chartH);
  ctx.lineTo(w - pad.right, pad.top + chartH);
  ctx.stroke();

  // Lines for each hypothesis + catchall
  const series = [
    { key: 0, color: C.h1, label: scenario.names[0] },
    { key: 1, color: C.h2, label: scenario.names[1] },
    { key: 'catchall', color: C.hc, label: 'Catch-all (Hc)' },
  ];

  series.forEach(s => {
    ctx.strokeStyle = s.color;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    for (let i = 0; i <= n; i++) {
      const x = pad.left + i * xStep;
      const val = s.key === 'catchall' ? fullHistory[i].catchall : fullHistory[i].named[s.key];
      const y = pad.top + chartH * (1 - val);
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();

    // Dots
    for (let i = 0; i <= n; i++) {
      const x = pad.left + i * xStep;
      const val = s.key === 'catchall' ? fullHistory[i].catchall : fullHistory[i].named[s.key];
      const y = pad.top + chartH * (1 - val);
      ctx.fillStyle = s.color;
      ctx.beginPath();
      ctx.arc(x, y, 3.5, 0, Math.PI * 2);
      ctx.fill();
    }

    // End label
    const lastVal = s.key === 'catchall' ? fullHistory[n].catchall : fullHistory[n].named[s.key];
    const lastY = pad.top + chartH * (1 - lastVal);
    ctx.fillStyle = s.color;
    ctx.font = 'bold 11px Inter, sans-serif';
    ctx.textAlign = 'left';
    ctx.fillText(`${s.label} ${pct(lastVal)}`, pad.left + n * xStep + 8, lastY + 4);
  });
}

function updateHistoricalTable(tbody, fullHistory, scenario) {
  let html = '';
  for (let i = 0; i <= fullHistory.length - 1; i++) {
    const h = fullHistory[i];
    const label = i === 0 ? 'Prior' : scenario.evidenceSequence[i - 1].desc;
    html += `<tr>
      <td style="text-align:left;font-size:0.78rem;">${i === 0 ? '<strong>Prior</strong>' : `E${i}: ${label}`}</td>
      <td style="color:${C.h1};font-weight:600;">${pct(h.named[0])}</td>
      <td style="color:${C.h2};font-weight:600;">${pct(h.named[1])}</td>
      <td style="color:${C.hc};font-weight:600;">${pct(h.catchall)}</td>
    </tr>`;
  }
  tbody.innerHTML = html;
}

/* ============================================================
   DEMO 4 — Hypothesis Refinement
   ============================================================ */
function initDemo4() {
  const s = BayesEngine.SCENARIOS.refinement;
  const selectStrat = document.getElementById('demo4-strategy');
  const sliderLikH3 = document.getElementById('demo4-lik-h3');
  const valLikH3 = document.getElementById('demo4-lik-h3-val');
  const sliderLc = document.getElementById('demo4-lc');
  const valLc = document.getElementById('demo4-lc-val');
  const canvasBefore = document.getElementById('demo4-before');
  const canvasAfter = document.getElementById('demo4-after');
  const shiftDisplay = document.getElementById('demo4-shift');

  function draw() {
    const stratKey = selectStrat.value;
    const strat = s.strategies[stratKey];
    const likH3 = parseFloat(sliderLikH3.value);
    const lc = parseFloat(sliderLc.value);
    valLikH3.textContent = likH3.toFixed(2);
    valLc.textContent = lc.toFixed(2);

    // Before
    const resBefore = BayesEngine.posteriorWithCatchall(
      s.priorsBefore, s.priorHcBefore, s.liksBefore, lc
    );

    // After: split catch-all
    const priorsAfter = [s.priorsBefore[0], s.priorsBefore[1], strat.fraction * s.priorHcBefore];
    const priorHcAfter = (1 - strat.fraction) * s.priorHcBefore;
    const liksAfter = [s.liksBefore[0], s.liksBefore[1], likH3];
    const resAfter = BayesEngine.posteriorWithCatchall(priorsAfter, priorHcAfter, liksAfter, lc);

    const shift = resAfter.named[0] - resBefore.named[0];
    shiftDisplay.textContent = (shift >= 0 ? '+' : '') + (shift * 100).toFixed(1) + 'pp';
    shiftDisplay.style.color = Math.abs(shift) < 0.01 ? C.muted : (shift > 0 ? '#22c55e' : '#ef4444');

    const labelsBefore = ['H1', 'H2', 'Catch-all'];
    const labelsAfter = ['H1', 'H2', 'H3 (new)', 'Catch-all\''];
    const colorsBefore = [C.h1, C.h2, C.hc];
    const colorsAfter = [C.h1, C.h2, C.h3, C.hc];

    drawBarChart(canvasBefore, [...resBefore.named, resBefore.catchall], labelsBefore, colorsBefore, null);
    drawBarChart(canvasAfter, [...resAfter.named, resAfter.catchall], labelsAfter, colorsAfter, null);
  }

  selectStrat.addEventListener('change', draw);
  sliderLikH3.addEventListener('input', draw);
  sliderLc.addEventListener('input', draw);
  draw();
}

/* ============================================================
   Accordion
   ============================================================ */
function initAccordion() {
  document.querySelectorAll('.accordion-header').forEach(header => {
    header.addEventListener('click', () => {
      const item = header.parentElement;
      const body = item.querySelector('.accordion-body');
      const isOpen = item.classList.contains('open');

      if (isOpen) {
        body.style.maxHeight = '0';
        item.classList.remove('open');
      } else {
        body.style.maxHeight = body.scrollHeight + 'px';
        item.classList.add('open');
      }
    });
  });
}

/* ============================================================
   Navigation highlight
   ============================================================ */
function initNav() {
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.top-nav a[href^="#"]');

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        navLinks.forEach(l => l.classList.remove('active'));
        const active = document.querySelector(`.top-nav a[href="#${entry.target.id}"]`);
        if (active) active.classList.add('active');
      }
    });
  }, { rootMargin: '-20% 0px -80% 0px' });

  sections.forEach(s => observer.observe(s));
}

/* ============================================================
   Theme toggle
   ============================================================ */
function initTheme() {
  const btn = document.getElementById('theme-toggle');
  const stored = localStorage.getItem('theme');
  if (stored === 'dark' || (!stored && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
    document.documentElement.classList.add('dark');
  }
  btn.addEventListener('click', () => {
    document.documentElement.classList.toggle('dark');
    localStorage.setItem('theme', isDark() ? 'dark' : 'light');
    // Redraw all canvases
    initDemo1();
    initDemo2();
    initDemo3();
    initDemo4();
  });
}

/* ============================================================
   Resize handler
   ============================================================ */
function initResize() {
  let debounce;
  window.addEventListener('resize', () => {
    clearTimeout(debounce);
    debounce = setTimeout(() => {
      initDemo1();
      initDemo2();
      initDemo3();
      initDemo4();
    }, 150);
  });
}

/* ============================================================
   Boot
   ============================================================ */
document.addEventListener('DOMContentLoaded', () => {
  // Run engine self-test
  if (typeof BayesEngine !== 'undefined') {
    BayesEngine.selfTest();
  }

  initTheme();
  initNav();
  initAccordion();
  initDemo1();
  initDemo2();
  initDemo3();
  initDemo4();
  initResize();
});
