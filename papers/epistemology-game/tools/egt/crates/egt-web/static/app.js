// EGT Monitor - WebSocket Client
(function () {
    'use strict';

    var ws = null;
    var mode = 'unknown';
    var reconnectTimer = null;

    // DOM references
    var shortcodeEl = document.getElementById('shortcode');
    var modeBadge = document.getElementById('mode-badge');
    var schoolBadge = document.getElementById('school-badge');
    var turnCountEl = document.getElementById('turn-count');
    var configBody = document.getElementById('config-body');
    var turnsList = document.getElementById('turns-list');
    var gameEventsLog = document.getElementById('game-events-log');
    var supervisorLog = document.getElementById('supervisor-log-content');
    var resultPanel = document.getElementById('result-panel');
    var resultBody = document.getElementById('result-body');
    var killBtn = document.getElementById('kill-btn');
    var wsStatus = document.getElementById('ws-status');

    // New log panel DOM references
    var dcDefenderLog = document.getElementById('dc-defender-log');
    var dcChallengerLog = document.getElementById('dc-challenger-log');
    var defenderLogContent = document.getElementById('defender-log-content');
    var challengerLogContent = document.getElementById('challenger-log-content');
    var refereeLogContent = document.getElementById('referee-log-content');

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
            case 'log.line':
                handleLogLine(msg);
                break;
            case 'turn.stream.tool_call':
                handleStreamToolCall(msg);
                break;
            case 'turn.stream.tool_result':
                handleStreamToolResult(msg);
                break;
            case 'turn.stream.start':
                handleStreamStart(msg);
                break;
            case 'turn.stream.chunk':
                handleStreamChunk(msg);
                break;
            case 'turn.stream.end':
                handleStreamEnd(msg);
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

        // Populate supervisor events from hello message buffer
        if (msg.supervisor_events) {
            msg.supervisor_events.forEach(function (evt) {
                addSupervisorEvent(evt);
            });
        }

        // Populate game events from hello message buffer
        if (msg.game_events) {
            msg.game_events.forEach(function (evt) {
                addGameEvent(evt);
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

    // --- Log line coloring and routing ---

    function roleClass(role) {
        if (role === 'defender') return 'role-defender';
        if (role === 'challenger') return 'role-challenger';
        if (role === 'referee') return 'role-referee';
        return '';
    }

    function colorizeLogLine(text, role) {
        var escaped = escapeHtml(text);
        // Wrap timestamp-like prefix (HH:MM:SS or ISO-ish) in .ts span
        var tsMatch = escaped.match(/^(\d{1,2}:\d{2}:\d{2}(?:\.\d+)?)\s/);
        if (tsMatch) {
            escaped = '<span class="ts">' + tsMatch[1] + '</span>' + escaped.slice(tsMatch[0].length);
        }
        // Wrap role prefix if present
        var roleRe = /^(\[(?:defender|challenger|referee)\])\s/i;
        var roleMatch = escaped.match(roleRe);
        if (!roleMatch && !tsMatch) {
            // Check after ts span
            var afterTs = escaped.replace(/^<span class="ts">.*?<\/span>/, '');
            roleMatch = afterTs.match(roleRe);
        }
        if (role) {
            // Wrap the whole line content in role color
            return '<span class="' + roleClass(role) + '">' + escaped + '</span>';
        }
        return escaped;
    }

    function appendToLog(container, html, extraClass) {
        var entry = document.createElement('div');
        entry.className = 'log-entry' + (extraClass ? ' ' + extraClass : '');
        entry.innerHTML = html;
        container.appendChild(entry);
        container.scrollTop = container.scrollHeight;
    }

    function routeToRoleLogs(role, html, extraClass) {
        var cls = extraClass || '';
        // Route to individual role tab
        if (role === 'defender') {
            appendToLog(defenderLogContent, html, cls);
            appendToLog(dcDefenderLog, html, cls);
        } else if (role === 'challenger') {
            appendToLog(challengerLogContent, html, cls);
            appendToLog(dcChallengerLog, html, cls);
        } else if (role === 'referee') {
            appendToLog(refereeLogContent, html, cls);
        }
    }

    function handleLogLine(msg) {
        var role = msg.role || '';
        var text = msg.text || msg.line || msg.detail || '';
        var isError = msg.level === 'error' || /\berror\b/i.test(text);
        var html = colorizeLogLine(text, role);
        var ts = msg.timestamp ? formatTime(msg.timestamp) : now();
        var fullHtml = '<span class="ts">' + ts + '</span>' + html;
        var cls = isError ? 'error' : '';

        // Route to role-specific tabs and D/C split
        routeToRoleLogs(role, fullHtml, cls);

        // Also add to game events
        addGameEvent({ type: 'log.line', timestamp: msg.timestamp, detail: '[' + (role || '?') + '] ' + text });
    }

    function handleStreamToolCall(msg) {
        var role = msg.role || '';
        var ts = msg.timestamp ? formatTime(msg.timestamp) : now();
        var name = escapeHtml(msg.tool_name || msg.name || 'tool');
        var input = msg.input ? escapeHtml(typeof msg.input === 'string' ? msg.input : JSON.stringify(msg.input)) : '';
        var html = '<span class="ts">' + ts + '</span>' +
            '<span class="' + roleClass(role) + '">' + escapeHtml(role || '?') + '</span> ' +
            name + (input ? ': ' + input : '');

        routeToRoleLogs(role, html, 'tool-call');
        addGameEvent({
            type: 'turn.stream.tool_call',
            timestamp: msg.timestamp,
            detail: '[' + (role || '?') + '] tool_call: ' + (msg.tool_name || msg.name || 'tool')
        });
    }

    function handleStreamToolResult(msg) {
        var role = msg.role || '';
        var ts = msg.timestamp ? formatTime(msg.timestamp) : now();
        var output = msg.output || msg.result || '';
        if (typeof output !== 'string') output = JSON.stringify(output);
        // Truncate long results for display
        if (output.length > 200) output = output.slice(0, 200) + '...';
        var html = '<span class="ts">' + ts + '</span>' +
            '<span class="' + roleClass(role) + '">' + escapeHtml(role || '?') + '</span> ' +
            escapeHtml(output);

        routeToRoleLogs(role, html, 'tool-result');
    }

    function handleStreamStart(msg) {
        var role = msg.role || '';
        var ts = msg.timestamp ? formatTime(msg.timestamp) : now();
        var html = '<span class="ts">' + ts + '</span>' +
            '<span class="' + roleClass(role) + '">' + escapeHtml(role || '?') + '</span> ' +
            'stream started';

        routeToRoleLogs(role, html, 'stream-start');
    }

    function handleStreamChunk(msg) {
        var role = msg.role || '';
        var text = msg.text || msg.chunk || msg.delta || '';
        if (!text) return;
        var html = '<span class="' + roleClass(role) + '">' + escapeHtml(text) + '</span>';

        routeToRoleLogs(role, html, 'stream-chunk');
    }

    function handleStreamEnd(msg) {
        var role = msg.role || '';
        var ts = msg.timestamp ? formatTime(msg.timestamp) : now();
        var html = '<span class="ts">' + ts + '</span>' +
            '<span class="' + roleClass(role) + '">' + escapeHtml(role || '?') + '</span> ' +
            'stream ended';

        routeToRoleLogs(role, html, 'stream-end');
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
