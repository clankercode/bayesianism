const std = @import("std");
const fs = std.fs;
const os = std.os;
const time = std.time;

const EXIT_TIMEOUT = 124;
const EXIT_ERROR = 1;

// Parse simple glob pattern (only supports * and ? wildcards, not full regex)
fn matchPattern(filename: []const u8, pattern: []const u8) bool {
    var p: usize = 0;
    var f: usize = 0;

    while (p < pattern.len) {
        if (pattern[p] == '*') {
            // Handle * wildcard
            p += 1;
            if (p >= pattern.len) return true; // * at end matches everything
            // Find next non-wildcard char in pattern
            const next_char = pattern[p];
            while (f < filename.len and filename[f] != next_char) {
                f += 1;
            }
        } else if (pattern[p] == '?') {
            // Handle ? wildcard (matches any single char)
            if (f >= filename.len) return false;
            p += 1;
            f += 1;
        } else {
            if (f >= filename.len or filename[f] != pattern[p]) return false;
            p += 1;
            f += 1;
        }
    }

    return f == filename.len;
}

// Extract 3-digit sequence from filename like "001-epistgame-biss.md"
fn extractSeq(filename: []const u8) ?u32 {
    if (filename.len < 3) return null;
    const seq_str = filename[0..3];
    return std.fmt.parseInt(u32, seq_str, 10) catch null;
}

// Read SCHOOL from RUN-CONFIG.env
fn readSchoolFromConfig(allocator: std.mem.Allocator, dir: []const u8) !?[]u8 {
    const config_path = try fs.path.join(allocator, &[_][]const u8{ dir, "RUN-CONFIG.env" });
    defer allocator.free(config_path);

    const content = fs.cwd().readFileAlloc(allocator, config_path, 4096) catch |err| {
        if (err == error.FileNotFound) return null;
        return err;
    };
    defer allocator.free(content);

    var lines = std.mem.splitScalar(u8, content, '\n');
    while (lines.next()) |line| {
        const trimmed = std.mem.trim(u8, line, " \t\r");
        if (std.mem.startsWith(u8, trimmed, "SCHOOL=")) {
            const value = trimmed[7..];
            // Remove quotes if present
            if (value.len >= 2 and ((value[0] == '"' and value[value.len - 1] == '"') or
                (value[0] == '\'' and value[value.len - 1] == '\'')))
            {
                return try allocator.dupe(u8, value[1 .. value.len - 1]);
            }
            return try allocator.dupe(u8, value);
        }
    }

    return null;
}


fn scanForMatchingFiles(
    allocator: std.mem.Allocator,
    dir_path: []const u8,
    school: []const u8,
    after: u32,
) !?struct { path: []u8, seq: u32 } {
    var dir = try fs.cwd().openDir(dir_path, .{ .iterate = true });
    defer dir.close();

    var best_match: ?struct { path: []u8, seq: u32 } = null;

    var it = dir.iterate();
    while (try it.next()) |entry| {
        if (entry.kind != .file) continue;

        // Check pattern: DDD-epistgame-<school>.md
        const expected_suffix = try std.fmt.allocPrint(allocator, "-epistgame-{s}.md", .{school});
        defer allocator.free(expected_suffix);

        if (!std.mem.endsWith(u8, entry.name, expected_suffix)) continue;

        const seq = extractSeq(entry.name) orelse continue;
        if (seq <= after) continue;

        // Found a match - keep the lowest seq
        if (best_match == null or seq < best_match.?.seq) {
            if (best_match) |*m| allocator.free(m.path);
            const full_path = try fs.path.join(allocator, &[_][]const u8{ dir_path, entry.name });
            best_match = .{ .path = full_path, .seq = seq };
        }
    }

    return best_match;
}

pub fn waitFile(allocator: std.mem.Allocator, args: []const []const u8) !void {
    _ = allocator;
    _ = args;
    try std.io.getStdErr().writer().print("wait-file: Not yet implemented in Zig version\n", .{});
    try std.io.getStdOut().writer().print("Use 'wait-turn' for epist-game runs, or use the Rust version for full functionality.\n", .{});
    std.process.exit(EXIT_ERROR);
}

pub fn waitTurn(allocator: std.mem.Allocator, args: []const []const u8) !void {
    var dir_path: ?[]const u8 = null;
    var after: u32 = 0;
    var timeout_sec: u64 = 240;
    var poll_interval_ms: u64 = 100;
    var output_mode: enum { path, seq, basename, json } = .path;
    var school_override: ?[]const u8 = null;

    // Parse arguments
    var i: usize = 0;
    while (i < args.len) : (i += 1) {
        const arg = args[i];
        if (std.mem.eql(u8, arg, "--help") or std.mem.eql(u8, arg, "-h")) {
            try printWaitTurnUsage();
            return;
        } else if (std.mem.eql(u8, arg, "--after") or std.mem.eql(u8, arg, "-a")) {
            i += 1;
            if (i >= args.len) {
                try std.io.getStdErr().writer().print("Error: --after requires a value\n", .{});
                std.process.exit(EXIT_ERROR);
            }
            after = std.fmt.parseInt(u32, args[i], 10) catch {
                try std.io.getStdErr().writer().print("Error: Invalid --after value: {s}\n", .{args[i]});
                std.process.exit(EXIT_ERROR);
            };
        } else if (std.mem.eql(u8, arg, "--school") or std.mem.eql(u8, arg, "-s")) {
            i += 1;
            if (i >= args.len) {
                try std.io.getStdErr().writer().print("Error: --school requires a value\n", .{});
                std.process.exit(EXIT_ERROR);
            }
            school_override = args[i];
        } else if (std.mem.eql(u8, arg, "--timeout") or std.mem.eql(u8, arg, "-t")) {
            i += 1;
            if (i >= args.len) {
                try std.io.getStdErr().writer().print("Error: --timeout requires a value\n", .{});
                std.process.exit(EXIT_ERROR);
            }
            timeout_sec = std.fmt.parseInt(u64, args[i], 10) catch {
                try std.io.getStdErr().writer().print("Error: Invalid --timeout value: {s}\n", .{args[i]});
                std.process.exit(EXIT_ERROR);
            };
        } else if (std.mem.eql(u8, arg, "--output") or std.mem.eql(u8, arg, "-o")) {
            i += 1;
            if (i >= args.len) {
                try std.io.getStdErr().writer().print("Error: --output requires a value\n", .{});
                std.process.exit(EXIT_ERROR);
            }
            const out = args[i];
            if (std.mem.eql(u8, out, "seq")) {
                output_mode = .seq;
            } else if (std.mem.eql(u8, out, "basename")) {
                output_mode = .basename;
            } else if (std.mem.eql(u8, out, "json")) {
                output_mode = .json;
            } else if (std.mem.eql(u8, out, "path")) {
                output_mode = .path;
            } else {
                try std.io.getStdErr().writer().print("Error: Unknown output mode: {s}\n", .{out});
                std.process.exit(EXIT_ERROR);
            }
        } else if (std.mem.eql(u8, arg, "--poll-interval")) {
            i += 1;
            if (i >= args.len) {
                try std.io.getStdErr().writer().print("Error: --poll-interval requires a value\n", .{});
                std.process.exit(EXIT_ERROR);
            }
            poll_interval_ms = std.fmt.parseInt(u64, args[i], 10) catch {
                try std.io.getStdErr().writer().print("Error: Invalid --poll-interval value: {s}\n", .{args[i]});
                std.process.exit(EXIT_ERROR);
            };
        } else if (!std.mem.startsWith(u8, arg, "-")) {
            dir_path = arg;
        }
    }

    if (dir_path == null) {
        try std.io.getStdErr().writer().print("Error: RUN-DIR is required\n", .{});
        try printWaitTurnUsage();
        std.process.exit(EXIT_ERROR);
    }

    // Verify directory exists
    fs.cwd().access(dir_path.?, .{}) catch {
        try std.io.getStdErr().writer().print("Error: Not a directory: {s}\n", .{dir_path.?});
        std.process.exit(EXIT_ERROR);
    };

    // Get school
    const school = blk: {
        if (school_override) |s| break :blk s;
        const s = readSchoolFromConfig(allocator, dir_path.?) catch |err| {
            try std.io.getStdErr().writer().print("Error reading RUN-CONFIG.env: {}\n", .{err});
            std.process.exit(EXIT_ERROR);
        };
        if (s == null) {
            try std.io.getStdErr().writer().print("Error: Could not auto-detect school from RUN-CONFIG.env\n", .{});
            try std.io.getStdErr().writer().print("Provide --school or ensure RUN-CONFIG.env exists with SCHOOL=...\n", .{});
            std.process.exit(EXIT_ERROR);
        }
        break :blk s.?;
    };
    defer if (school_override == null) allocator.free(@constCast(school));

    const timeout_ms = if (timeout_sec == 0) std.math.maxInt(u64) else timeout_sec * 1000;
    const start_time = time.milliTimestamp();

    // Main loop
    while (true) {
        // Check for matching files
        if (try scanForMatchingFiles(allocator, dir_path.?, school, after)) |match| {
            defer allocator.free(match.path);

            const stdout = std.io.getStdOut().writer();
            switch (output_mode) {
                .seq => try stdout.print("{d}\n", .{match.seq}),
                .basename => {
                    const basename = std.fs.path.basename(match.path);
                    try stdout.print("{s}\n", .{basename});
                },
                .json => {
                    const basename = std.fs.path.basename(match.path);
                    try stdout.print("{{\"path\":\"{s}\",\"seq\":{d},\"basename\":\"{s}\"}}\n", .{ match.path, match.seq, basename });
                },
                .path => try stdout.print("{s}\n", .{match.path}),
            }
            return;
        }

        // Check timeout
        const elapsed = @as(u64, @intCast(time.milliTimestamp() - start_time));
        if (elapsed >= timeout_ms) {
            std.process.exit(EXIT_TIMEOUT);
        }

        // Sleep before next poll
        const remaining = timeout_ms - elapsed;
        const sleep_time = @min(poll_interval_ms, remaining);
        std.time.sleep(sleep_time * time.ns_per_ms);
    }
}

pub fn checkTurn(allocator: std.mem.Allocator, args: []const []const u8) !void {
    var dir_path: ?[]const u8 = null;
    var output_json = false;
    var school_override: ?[]const u8 = null;

    var i: usize = 0;
    while (i < args.len) : (i += 1) {
        const arg = args[i];
        if (std.mem.eql(u8, arg, "--help") or std.mem.eql(u8, arg, "-h")) {
            try printCheckTurnUsage();
            return;
        } else if (std.mem.eql(u8, arg, "--output") or std.mem.eql(u8, arg, "-o")) {
            i += 1;
            if (i >= args.len) {
                try std.io.getStdErr().writer().print("Error: --output requires a value\n", .{});
                std.process.exit(EXIT_ERROR);
            }
            output_json = std.mem.eql(u8, args[i], "json");
        } else if (std.mem.eql(u8, arg, "--school") or std.mem.eql(u8, arg, "-s")) {
            i += 1;
            if (i >= args.len) {
                try std.io.getStdErr().writer().print("Error: --school requires a value\n", .{});
                std.process.exit(EXIT_ERROR);
            }
            school_override = args[i];
        } else if (!std.mem.startsWith(u8, arg, "-")) {
            dir_path = arg;
        }
    }

    if (dir_path == null) {
        try std.io.getStdErr().writer().print("Error: RUN-DIR is required\n", .{});
        try printCheckTurnUsage();
        std.process.exit(EXIT_ERROR);
    }

    // Verify directory exists
    fs.cwd().access(dir_path.?, .{}) catch {
        try std.io.getStdErr().writer().print("Error: Not a directory: {s}\n", .{dir_path.?});
        std.process.exit(EXIT_ERROR);
    };

    // Get school
    const school = blk: {
        if (school_override) |s| break :blk s;
        const s = readSchoolFromConfig(allocator, dir_path.?) catch |err| {
            try std.io.getStdErr().writer().print("Error reading RUN-CONFIG.env: {}\n", .{err});
            std.process.exit(EXIT_ERROR);
        };
        if (s == null) {
            try std.io.getStdErr().writer().print("Error: Could not auto-detect school from RUN-CONFIG.env\n", .{});
            std.process.exit(EXIT_ERROR);
        }
        break :blk s.?;
    };
    defer if (school_override == null) allocator.free(@constCast(school));

    // Scan all turns
    var turn_count: u32 = 0;
    var latest_seq: u32 = 0;
    var latest_filename: ?[]u8 = null;
    defer if (latest_filename) |f| allocator.free(f);

    var dir = fs.cwd().openDir(dir_path.?, .{ .iterate = true }) catch |err| {
        try std.io.getStdErr().writer().print("Error opening directory: {}\n", .{err});
        std.process.exit(EXIT_ERROR);
    };
    defer dir.close();

    const expected_suffix = try std.fmt.allocPrint(allocator, "-epistgame-{s}.md", .{school});
    defer allocator.free(expected_suffix);

    var it = dir.iterate();
    while (try it.next()) |entry| {
        if (entry.kind != .file) continue;
        if (!std.mem.endsWith(u8, entry.name, expected_suffix)) continue;

        const seq = extractSeq(entry.name) orelse continue;
        turn_count += 1;
        if (seq > latest_seq) {
            latest_seq = seq;
            if (latest_filename) |f| allocator.free(f);
            latest_filename = try allocator.dupe(u8, entry.name);
        }
    }

    const stdout = std.io.getStdOut().writer();
    if (output_json) {
        if (turn_count == 0) {
            try stdout.print("{{\"status\":\"empty\",\"latest_turn\":null,\"turn_count\":0}}\n", .{});
        } else {
            try stdout.print("{{\"status\":\"active\",\"latest_turn\":{{\"seq\":{d},\"filename\":\"{s}\"}},\"turn_count\":{d}}}\n", .{ latest_seq, latest_filename.?, turn_count });
        }
    } else {
        try stdout.print("Run: {s}\n", .{dir_path.?});
        try stdout.print("School: {s}\n", .{school});
        if (turn_count == 0) {
            try stdout.print("Status: No turns found\n", .{});
        } else {
            try stdout.print("Turn count: {d}\n", .{turn_count});
            try stdout.print("Latest turn: {d} ({s})\n", .{ latest_seq, latest_filename.? });
            try stdout.print("Status: Active\n", .{});
        }
    }
}


fn printWaitTurnUsage() !void {
    const stdout = std.io.getStdOut().writer();
    try stdout.writeAll(
        "Wait for the next numbered turn file in an epistemology-game run\n" ++
        "\n" ++
        "Usage: agent-comms wait-turn <RUN-DIR> [OPTIONS]\n" ++
        "\n" ++
        "Arguments:\n" ++
        "  <RUN-DIR>    Path to the run directory\n" ++
        "\n" ++
        "Options:\n" ++
        "  -a, --after <N>          Last seen turn number [default: 0]\n" ++
        "  -s, --school <SLUG>      School slug (auto-detected from RUN-CONFIG.env)\n" ++
        "  -t, --timeout <SEC>      Timeout in seconds [default: 240]\n" ++
        "  -o, --output <MODE>      Output: path|seq|basename|json [default: path]\n" ++
        "      --poll-interval <MS> Polling interval [default: 100]\n" ++
        "  -h, --help               Print help\n" ++
        "\n"
    );
}

fn printCheckTurnUsage() !void {
    const stdout = std.io.getStdOut().writer();
    try stdout.writeAll(
        "Check the current state of a run without waiting\n" ++
        "\n" ++
        "Usage: agent-comms check-turn <RUN-DIR> [OPTIONS]\n" ++
        "\n" ++
        "Options:\n" ++
        "  -s, --school <SLUG>      School slug (auto-detected)\n" ++
        "  -o, --output <MODE>      Output: text|json [default: text]\n" ++
        "  -h, --help               Print help\n" ++
        "\n"
    );
}
