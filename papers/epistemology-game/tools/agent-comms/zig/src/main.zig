const std = @import("std");
const cmd = @import("cmd/root.zig");

const VERSION = "0.1.0";

pub fn main() !void {
    var gpa = std.heap.GeneralPurposeAllocator(.{}){};
    defer _ = gpa.deinit();
    const allocator = gpa.allocator();

    const args = try std.process.argsAlloc(allocator);
    defer std.process.argsFree(allocator, args);

    if (args.len < 2) {
        try printUsage();
        std.process.exit(1);
    }

    const command = args[1];

    if (std.mem.eql(u8, command, "--version") or std.mem.eql(u8, command, "-V")) {
        try std.io.getStdOut().writer().print("agent-comms {s}\n", .{VERSION});
        return;
    }

    if (std.mem.eql(u8, command, "--help") or std.mem.eql(u8, command, "-h")) {
        try printUsage();
        return;
    }

    if (std.mem.eql(u8, command, "wait-file")) {
        try cmd.waitFile(allocator, args[2..]);
    } else if (std.mem.eql(u8, command, "wait-turn")) {
        try cmd.waitTurn(allocator, args[2..]);
    } else if (std.mem.eql(u8, command, "check-turn")) {
        try cmd.checkTurn(allocator, args[2..]);
    } else {
        try std.io.getStdErr().writer().print("Unknown command: {s}\n", .{command});
        try printUsage();
        std.process.exit(1);
    }
}

fn printUsage() !void {
    const stdout = std.io.getStdOut().writer();
    try stdout.writeAll(
        "Fast CLI for inter-agent file-based communication\n" ++
        "\n" ++
        "Usage: agent-comms <COMMAND> [OPTIONS]\n" ++
        "\n" ++
        "Commands:\n" ++
        "  wait-file   Wait for a file matching pattern and sequence criteria\n" ++
        "  wait-turn   Wait for the next numbered turn file (epist-game specialized)\n" ++
        "  check-turn  Check the current state of a run without waiting\n" ++
        "  help        Print this message or help for a subcommand\n" ++
        "\n" ++
        "Options:\n" ++
        "  -h, --help     Print help\n" ++
        "  -V, --version  Print version\n" ++
        "\n"
    );
}
