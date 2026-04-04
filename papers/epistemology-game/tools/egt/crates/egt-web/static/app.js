// egt web monitor — WebSocket client + UI

(function() {
  'use strict';

  // ── State ──
  const state = {
    ws: null,
    connected: false,
    shortcode: '',
    school: '',
    config: {},
    result: null,
    turns: [],
    events: [],
    logs: { defender: [], challenger: [], referee: [], watchdog: [], both: [] },
    activeLogTab: 'both',
    streaming: {},       // seq -> { role, chunks, thinking, tools }
    reconnectDelay: 1000,
    reconnectTimer: null,
  };

  // ── DOM refs ──
  const $ = (sel, el) => (el || document).querySelector(sel);
  const $$ = (sel, el) => [...(el || document).querySelectorAll(sel)];

  // ── Init ──
  document.addEventListener('DOMContentLoaded', () => {
    render();
    connect();
  });

  // ── WebSocket ──
  function connect() {
    const proto = location.protocol === 'https:' ? 'wss:' : 'ws:';
    const url = `${proto}//${location.host}/ws/v1`;
    setWsStatus('connecting');

    const ws = new WebSocket(url);
    state.ws = ws;

    ws.onopen = () => {
      state.connected = true;
      state.reconnectDelay = 1000;
      setWsStatus('connected');
    };

    ws.onmessage = (e) => {
      try {
        const msg = JSON.parse(e.data);
        handleMessage(msg);
      } catch (err) {
        console.error('Failed to parse WS message:', err);
      }
    };

    ws.onclose = () => {
      state.connected = false;
      setWsStatus('disconnected');
      scheduleReconnect();
    };

    ws.onerror = () => {
      ws.close();
    };
  }

  function scheduleReconnect() {
    if (state.reconnectTimer) return;
    state.reconnectTimer = setTimeout(() => {
      state.reconnectTimer = null;
      state.reconnectDelay = Math.min(state.reconnectDelay * 2, 30000);
      connect();
    }, state.reconnectDelay);
  }

  function setWsStatus(status) {
    const dot = $('#ws-dot');
    const label = $('#ws-label');
    if (!dot || !label) return;
    dot.className = 'ws-dot ' + (status === 'connected' ? 'connected' : status === 'connecting' ? 'connecting' : '');
    label.textContent = status;
  }

  // ── Message handler ──
  function handleMessage(msg) {
    switch (msg.type) {
      case 'hello':
        state.shortcode = msg.shortcode;
        state.school = msg.school;
        updateHeader();
        break;

      case 'run.config':
        state.config = msg.config || {};
        renderRunInfo();
        break;

      case 'run.result':
        state.result = msg.result;
        updateHeader();
        renderRunInfo();
        break;

      case 'run.status':
        updateStatusBadge(msg);
        break;

      case 'turn.full':
        addOrUpdateTurn(msg);
        break;

      case 'turn.stream.start':
        state.streaming[msg.seq] = {
          role: msg.role,
          agentName: msg.agent_name,
          chunks: '',
          thinking: '',
          tools: [],
        };
        renderStreaming(msg.seq);
        break;

      case 'turn.stream.chunk':
        if (state.streaming[msg.seq]) {
          if (msg.chunk_type === 'thinking') {
            state.streaming[msg.seq].thinking += msg.content;
          } else {
            state.streaming[msg.seq].chunks += msg.content;
          }
          renderStreaming(msg.seq);
        }
        break;

      case 'turn.stream.tool_call':
        if (state.streaming[msg.seq]) {
          state.streaming[msg.seq].tools.push({
            type: 'call',
            name: msg.tool_name,
            input: msg.tool_input,
          });
          renderStreaming(msg.seq);
        }
        break;

      case 'turn.stream.tool_result':
        if (state.streaming[msg.seq]) {
          state.streaming[msg.seq].tools.push({
            type: 'result',
            name: msg.tool_name,
            output: msg.output,
            isError: msg.is_error,
          });
          renderStreaming(msg.seq);
        }
        break;

      case 'turn.stream.end':
        delete state.streaming[msg.seq];
        break;

      case 'log.line':
        addLog(msg);
        break;

      case 'supervisor.action':
        addEvent(msg);
        break;

      case 'supervisor.health':
        updateStatusBadge(msg);
        break;

      default:
        break;
    }
  }

  // ── Turn management ──
  function addOrUpdateTurn(msg) {
    const idx = state.turns.findIndex(t => t.seq === msg.seq);
    const turnData = {
      seq: msg.seq,
      role: msg.role,
      frontmatter: msg.frontmatter,
      body: msg.body,
      filename: msg.filename,
    };
    if (idx >= 0) {
      state.turns[idx] = turnData;
    } else {
      state.turns.push(turnData);
      state.turns.sort((a, b) => a.seq - b.seq);
    }
    renderTurns();
  }

  function addLog(msg) {
    const role = msg.role || 'watchdog';
    if (!state.logs[role]) state.logs[role] = [];
    const entry = { time: msg.timestamp, line: msg.line, role: role };
    state.logs[role].push(entry);
    if (state.logs[role].length > 500) state.logs[role].shift();

    // Also add to "both" if it's defender or challenger
    if (role === 'defender' || role === 'challenger') {
      state.logs.both.push(entry);
      if (state.logs.both.length > 500) state.logs.both.shift();
    }

    if (state.activeLogTab === role || state.activeLogTab === 'both') renderLogs();
  }

  function addEvent(msg) {
    state.events.push({
      time: new Date().toLocaleTimeString(),
      type: msg.action_type,
      role: msg.role,
      message: msg.message,
    });
    if (state.events.length > 200) state.events.shift();
    renderEvents();
  }

  // ── Rendering ──
  function render() {
    const app = $('#app');
    app.innerHTML = `
      <div class="header">
        <div class="header-left">
          <h1><span class="dim">egt</span> <span id="shortcode">...</span></h1>
          <span id="status-badge" class="badge">...</span>
          <span id="school-badge" class="badge"></span>
        </div>
        <div>
          <span id="seq-info" class="badge"></span>
        </div>
      </div>
      <div class="main">
        <div class="panel timeline-panel">
          <div class="panel-header">
            <h2>Transcript</h2>
            <span id="turn-count" class="badge">0 turns</span>
          </div>
          <div class="panel-body">
            <div id="timeline" class="timeline"></div>
          </div>
        </div>
        <div class="sidebar">
          <div class="panel logs-panel">
            <div class="panel-header"><h2>Logs</h2></div>
            <div id="log-tabs" class="log-tabs">
              <button class="log-tab active" data-role="both">D/C</button>
              <button class="log-tab" data-role="defender">Def</button>
              <button class="log-tab" data-role="challenger">Chal</button>
              <button class="log-tab" data-role="referee">Ref</button>
              <button class="log-tab" data-role="watchdog">Sup</button>
            </div>
            <div id="log-output" class="log-output"></div>
          </div>
          <div class="panel">
            <div class="panel-header"><h2>Supervisor</h2></div>
            <div class="panel-body">
              <div id="events" class="event-list"></div>
            </div>
          </div>
          <div class="panel">
            <div class="panel-header collapsible" id="info-header">
              <h2>Run Info</h2>
              <span class="collapse-arrow">▸</span>
            </div>
            <div id="info-body" class="panel-body" style="display:none">
              <div id="run-info"></div>
            </div>
          </div>
        </div>
      </div>
      <div class="footer">
        <span>egt web monitor</span>
        <div class="ws-status">
          <span id="ws-dot" class="ws-dot"></span>
          <span id="ws-label">connecting</span>
        </div>
      </div>
    `;

    // Log tab click handlers
    $$('.log-tab').forEach(tab => {
      tab.addEventListener('click', () => {
        state.activeLogTab = tab.dataset.role;
        $$('.log-tab').forEach(t => t.classList.toggle('active', t === tab));
        renderLogs();
      });
    });

    // Collapsible Run Info
    const infoHeader = $('#info-header');
    if (infoHeader) {
      infoHeader.addEventListener('click', () => {
        const body = $('#info-body');
        const arrow = infoHeader.querySelector('.collapse-arrow');
        if (body.style.display === 'none') {
          body.style.display = '';
          arrow.textContent = '▾';
        } else {
          body.style.display = 'none';
          arrow.textContent = '▸';
        }
      });
    }
  }

  function updateHeader() {
    const sc = $('#shortcode');
    if (sc) sc.textContent = state.shortcode || '...';
    const sb = $('#school-badge');
    if (sb) {
      sb.textContent = state.school;
      sb.style.display = state.school ? '' : 'none';
    }

    const resultStatus = state.result && state.result.status;
    const badge = $('#status-badge');
    if (badge) {
      if (!resultStatus || resultStatus === 'running') {
        badge.className = 'badge live';
        badge.textContent = 'Running';
      } else if (resultStatus === 'stalled') {
        badge.className = 'badge warn';
        badge.textContent = 'Stalled';
      } else {
        badge.className = 'badge ended';
        badge.textContent = resultStatus;
      }
    }
  }

  function updateStatusBadge(msg) {
    const info = $('#seq-info');
    if (info) {
      let text = `Turn ${msg.current_seq}`;
      if (msg.expected_role) text += ` \u2192 ${msg.expected_role}`;
      info.textContent = text;
    }
  }

  function renderRunInfo() {
    const el = $('#run-info');
    if (!el) return;

    // Show a compact summary: key config fields + result status
    const c = state.config;
    const r = state.result || {};

    const configKeys = ['DEFENDER_NAME', 'DEFENDER_LAUNCHER', 'DEFENDER_MODEL',
                        'CHALLENGER_NAME', 'CHALLENGER_LAUNCHER', 'CHALLENGER_MODEL',
                        'REFEREE_ENABLED', 'REFEREE_NAME', 'REFEREE_LAUNCHER', 'REFEREE_MODEL',
                        'FIRST_ROLE', 'NOTES'];

    let html = '<table class="config-table">';
    for (const k of configKeys) {
      const v = c[k];
      if (v === undefined || v === '') continue;
      html += `<tr><th>${esc(k)}</th><td>${esc(v)}</td></tr>`;
    }
    html += '</table>';

    if (r && typeof r === 'object' && Object.keys(r).length > 0) {
      html += '<h3 style="margin:10px 0 4px;font-size:0.72rem;text-transform:uppercase;letter-spacing:0.05em;color:var(--text-sec)">Result</h3>';
      html += '<table class="config-table">';
      for (const [k, v] of Object.entries(r)) {
        html += `<tr><th>${esc(k)}</th><td>${esc(v === null ? '\u2014' : String(v))}</td></tr>`;
      }
      html += '</table>';
    }

    el.innerHTML = html;
  }

  function renderTurns() {
    const timeline = $('#timeline');
    const counter = $('#turn-count');
    if (!timeline) return;
    if (counter) counter.textContent = `${state.turns.length} turns`;

    const existingSeqs = new Set();
    $$('.turn[data-seq]', timeline).forEach(el => {
      existingSeqs.add(parseInt(el.dataset.seq));
    });

    let html = '';
    for (const turn of state.turns) {
      html += renderTurnCard(turn, !existingSeqs.has(turn.seq));
    }

    for (const [seq, data] of Object.entries(state.streaming)) {
      if (!state.turns.find(t => t.seq === parseInt(seq))) {
        html += renderStreamingCard(parseInt(seq), data);
      }
    }

    timeline.innerHTML = html;

    const body = timeline.closest('.panel-body');
    if (body) {
      requestAnimationFrame(() => {
        body.scrollTop = body.scrollHeight;
      });
    }
  }

  function renderTurnCard(turn, isNew) {
    const fm = turn.frontmatter || {};
    const role = turn.role || 'unknown';
    const type = fm.type || '';
    const agent = fm.agent || '';
    const nextRole = fm.next_role || '';
    const control = fm.control || '';

    const chips = [];
    if (type) chips.push(type);
    if (agent) chips.push(agent);
    if (fm.speaker_launcher) chips.push(fm.speaker_launcher);
    if (control && control !== 'agents') chips.push(`ctrl:${control}`);
    if (nextRole) chips.push(`\u2192${nextRole}`);

    const bodyHtml = renderMarkdown(turn.body || '');

    return `<div class="turn role-${esc(role)}${isNew ? ' new-turn' : ''}" data-seq="${turn.seq}">
      <div class="turn-head">
        <span class="turn-title">#${turn.seq} ${esc(role)}</span>
        <div class="turn-meta">
          ${chips.map(c => `<span class="chip">${esc(c)}</span>`).join('')}
        </div>
      </div>
      <div class="turn-body">
        <div class="markdown-body">${bodyHtml}</div>
      </div>
    </div>`;
  }

  function renderStreamingCard(seq, data) {
    const role = data.role || 'unknown';
    let body = '';

    if (data.thinking) {
      body += `<div class="thinking-block open">
        <div class="thinking-header" onclick="this.parentElement.classList.toggle('open')">
          <span class="thinking-arrow">\u25b8</span> Thinking...
        </div>
        <div class="thinking-body">${esc(data.thinking)}</div>
      </div>`;
    }

    for (const tool of data.tools) {
      if (tool.type === 'call') {
        body += `<div class="tool-call">
          <div class="tool-call-header">\u26a1 ${esc(tool.name)}</div>
          <div class="tool-call-body">${esc(typeof tool.input === 'string' ? tool.input : JSON.stringify(tool.input, null, 2))}</div>
        </div>`;
      } else if (tool.type === 'result') {
        body += `<div class="tool-call${tool.isError ? ' error' : ''}">
          <div class="tool-call-header">${tool.isError ? '\u2717' : '\u2713'} ${esc(tool.name)}</div>
          <div class="tool-call-body">${esc(tool.output)}</div>
        </div>`;
      }
    }

    if (data.chunks) {
      body += `<div class="markdown-body">${renderMarkdown(data.chunks)}<span class="streaming-cursor"></span></div>`;
    } else if (!body) {
      body += `<div class="markdown-body"><span class="streaming-cursor"></span></div>`;
    }

    return `<div class="turn role-${esc(role)} new-turn" data-seq="${seq}">
      <div class="turn-head">
        <span class="turn-title">#${seq} ${esc(role)} <span style="color:var(--text-dim)">(streaming)</span></span>
      </div>
      <div class="turn-body">${body}</div>
    </div>`;
  }

  function renderStreaming(seq) {
    renderTurns();
  }

  function renderEvents() {
    const el = $('#events');
    if (!el) return;
    const recent = state.events.slice(-50);
    el.innerHTML = recent.map(ev =>
      `<div class="event">
        <span class="event-time">${esc(ev.time)}</span>
        <span class="event-type">${esc(ev.type)}</span>
        <span class="event-msg">${esc(ev.message)}</span>
      </div>`
    ).join('');
    el.scrollTop = el.scrollHeight;
  }

  function renderLogs() {
    const el = $('#log-output');
    if (!el) return;
    const lines = state.logs[state.activeLogTab] || [];
    const recent = lines.slice(-200);
    const showRole = state.activeLogTab === 'both';
    el.textContent = recent.map(l => {
      const prefix = showRole ? `[${(l.role || '?').substring(0, 3)}] ` : '';
      const ts = l.time ? `${l.time} ` : '';
      return `${ts}${prefix}${l.line}`;
    }).join('\n');
    el.scrollTop = el.scrollHeight;
  }

  // ── Markdown ──
  function renderMarkdown(text) {
    if (!text) return '';

    let html;
    if (typeof marked !== 'undefined') {
      try {
        html = marked.parse(text);
      } catch (e) {
        html = `<pre>${esc(text)}</pre>`;
      }
    } else {
      html = `<pre>${esc(text)}</pre>`;
    }

    if (typeof katex !== 'undefined') {
      html = html.replace(/\$\$([\s\S]+?)\$\$/g, (_, tex) => {
        try {
          return katex.renderToString(tex.trim(), { displayMode: true, throwOnError: false });
        } catch (e) {
          return `<code>${esc(tex)}</code>`;
        }
      });
      html = html.replace(/(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)/g, (_, tex) => {
        try {
          return katex.renderToString(tex.trim(), { displayMode: false, throwOnError: false });
        } catch (e) {
          return `<code>${esc(tex)}</code>`;
        }
      });
    }

    return html;
  }

  // ── Utilities ──
  function esc(str) {
    if (str === null || str === undefined) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

})();
