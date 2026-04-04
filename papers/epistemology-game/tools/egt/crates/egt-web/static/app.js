// EGT Monitor - WebSocket Client
(function () {
    'use strict';

    let ws = null;
    let mode = 'unknown';
    let reconnectTimer = null;

    // DOM references
    const shortcodeEl = document.getElementById('shortcode');
    const modeBadge = document.getElementById('mode-badge');
    const schoolBadge = document.getElementById('school-badge');
    const turnCountEl = document.getElementById('turn-count');
    const configBody = document.getElementById('config-body');
    const turnsList = document.getElementById('turns-list');
    const gameEventsLog = document.getElementById('game-events-log');
    const supervisorLog = document.getElementById('supervisor-log-content');
    const resultPanel = document.getElementById('result-panel');
    const resultBody = document.getElementById('result-body');
    const killBtn = document.getElementById('kill-btn');
    const wsStatus = document.getElementById('ws-status');

    // Tab switching
    document.querySelectorAll('.tab').forEach(function (tab) {
        tab.addEventListener('click', function () {
            var target = this.dataset.tab;
            document.querySelectorAll('.tab').forEach(function (t) {
                t.classList.remove('active');
            });
            document.querySelectorAll('.tab-content').forEach(function (c) {
                c.classList.remove('active');
            });
            this.classList.add('active');
            document.getElementById(target).classList.add('active');
        });
    });

    // Kill button
    killBtn.addEventListener('click', function () {
        if (!ws || ws.readyState !== WebSocket.OPEN) return;
        var reason = prompt('Reason for killing run (optional):');
        if (reason === null) return; // cancelled
        ws.send(JSON.stringify({
            type: 'run.kill',
            reason: reason || undefined
        }));
        killBtn.disabled = true;
        killBtn.textContent = 'Killing...';
    });

    function connect() {
        var proto = location.protocol === 'https:' ? 'wss:' : 'ws:';
        var url = proto + '//' + location.host + '/ws/v1';
        ws = new WebSocket(url);

        ws.onopen = function () {
            wsStatus.textContent = 'connected';
            wsStatus.className = 'badge badge-connected';
            if (reconnectTimer) {
                clearTimeout(reconnectTimer);
                reconnectTimer = null;
            }
        };

        ws.onclose = function () {
            wsStatus.textContent = 'disconnected';
            wsStatus.className = 'badge badge-disconnected';
            // Reconnect after delay
            reconnectTimer = setTimeout(connect, 3000);
        };

        ws.onerror = function () {
            ws.close();
        };

        ws.onmessage = function (event) {
            var msg;
            try {
                msg = JSON.parse(event.data);
            } catch (e) {
                return;
            }
            handleMessage(msg);
        };
    }

    function handleMessage(msg) {
        switch (msg.type) {
            case 'hello':
                handleHello(msg);
                break;
            case 'turn.new':
                addTurn(msg);
                break;
            case 'supervisor.action':
                addSupervisorEvent(msg);
                break;
            case 'run.status':
                addGameEvent(msg);
                break;
            case 'command.result':
                handleCommandResult(msg);
                break;
        }
    }

    function handleHello(msg) {
        mode = msg.mode || 'unknown';

        shortcodeEl.textContent = msg.shortcode || '?';
        document.title = 'EGT - ' + (msg.shortcode || '?');

        modeBadge.textContent = mode;
        modeBadge.className = 'badge badge-' + mode;

        schoolBadge.textContent = msg.school || '?';
        schoolBadge.className = 'badge badge-school';

        turnCountEl.textContent = (msg.turn_count || 0) + ' turns';

        // Show/hide kill button based on mode
        if (mode === 'live') {
            killBtn.classList.remove('hidden');
        } else {
            killBtn.classList.add('hidden');
        }

        // Populate config
        if (msg.config) {
            renderConfig(msg.config);
        }

        // Populate turns
        turnsList.innerHTML = '';
        if (msg.turns) {
            msg.turns.forEach(function (t) {
                addTurn(t);
            });
        }

        // Show result if present
        if (msg.result) {
            resultPanel.classList.remove('hidden');
            resultBody.textContent = JSON.stringify(msg.result, null, 2);
        }
    }

    function renderConfig(cfg) {
        configBody.innerHTML = '';
        var fields = [
            ['shortcode', 'Shortcode'],
            ['school', 'School'],
            ['defender_name', 'Defender'],
            ['defender_launcher', 'Def. Launcher'],
            ['defender_model', 'Def. Model'],
            ['challenger_name', 'Challenger'],
            ['challenger_launcher', 'Chl. Launcher'],
            ['challenger_model', 'Chl. Model'],
            ['referee_enabled', 'Referee'],
            ['referee_name', 'Ref. Name'],
            ['referee_launcher', 'Ref. Launcher'],
            ['referee_model', 'Ref. Model']
        ];
        fields.forEach(function (pair) {
            var key = pair[0];
            var label = pair[1];
            var val = cfg[key];
            if (val != null) {
                var div = document.createElement('div');
                div.className = 'config-item';
                div.innerHTML = '<div class="label">' + label + '</div><div class="value">' + escapeHtml(String(val)) + '</div>';
                configBody.appendChild(div);
            }
        });
    }

    function addTurn(t) {
        var role = t.role || 'unknown';
        var div = document.createElement('div');
        div.className = 'turn-item ' + role;
        div.innerHTML =
            '<span class="turn-seq">#' + (t.seq || '?') + '</span>' +
            '<span class="turn-role">' + escapeHtml(role) + '</span>' +
            '<span class="turn-type">' + escapeHtml(t.type || t['type'] || '') + '</span>' +
            '<span class="turn-summary">' + escapeHtml(t.active_line || '') + '</span>' +
            '<span class="turn-words">' + (t.word_count != null ? t.word_count + 'w' : '') + '</span>';
        turnsList.appendChild(div);

        // Update turn count
        var count = turnsList.children.length;
        turnCountEl.textContent = count + ' turn' + (count !== 1 ? 's' : '');

        // Auto-scroll
        turnsList.scrollTop = turnsList.scrollHeight;

        // Also log as a game event
        addGameEvent({
            type: 'turn.new',
            timestamp: t.timestamp,
            detail: '#' + t.seq + ' ' + role + ' (' + (t.type || t['type'] || '?') + ')'
        });
    }

    function addSupervisorEvent(msg) {
        var entry = document.createElement('div');
        entry.className = 'log-entry action';
        var ts = msg.timestamp ? formatTime(msg.timestamp) : now();
        entry.innerHTML = '<span class="ts">' + ts + '</span>' +
            escapeHtml(msg.action + (msg.detail ? ': ' + msg.detail : ''));
        supervisorLog.appendChild(entry);
        supervisorLog.scrollTop = supervisorLog.scrollHeight;
    }

    function addGameEvent(msg) {
        var entry = document.createElement('div');
        entry.className = 'log-entry ' + (msg.type === 'run.status' ? 'status' : '');
        var ts = msg.timestamp ? formatTime(msg.timestamp) : now();
        var text = msg.detail || msg.status || msg.type || '';
        entry.innerHTML = '<span class="ts">' + ts + '</span>' + escapeHtml(text);
        gameEventsLog.appendChild(entry);
        gameEventsLog.scrollTop = gameEventsLog.scrollHeight;
    }

    function handleCommandResult(msg) {
        var entry = document.createElement('div');
        entry.className = 'log-entry ' + (msg.success ? 'result' : 'error');
        entry.innerHTML = '<span class="ts">' + now() + '</span>' +
            escapeHtml(msg.command + ': ' + msg.message);
        gameEventsLog.appendChild(entry);
        gameEventsLog.scrollTop = gameEventsLog.scrollHeight;

        // Re-enable kill button
        if (msg.command === 'run.kill') {
            killBtn.disabled = false;
            killBtn.textContent = 'Kill Run';
            if (msg.success) {
                killBtn.classList.add('hidden');
            }
        }
    }

    function escapeHtml(str) {
        var div = document.createElement('div');
        div.appendChild(document.createTextNode(str));
        return div.innerHTML;
    }

    function now() {
        return new Date().toLocaleTimeString();
    }

    function formatTime(ts) {
        try {
            return new Date(ts).toLocaleTimeString();
        } catch (e) {
            return ts;
        }
    }

    // Start connection
    connect();
})();
