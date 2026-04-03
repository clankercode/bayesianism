use std::env;
use std::process;

mod cmd;
mod util;
mod watcher;

const VERSION: &str = "0.1.0";

fn main() {
    let args: Vec<String> = env::args().collect();
    
    if args.len() < 2 {
        print_usage();
        process::exit(1);
    }

    let command = &args[1];
    let cmd_args = &args[2..];

    let result = match command.as_str() {
        "--version" | "-V" => {
            println!("agent-comms {}", VERSION);
            Ok(())
        }
        "--help" | "-h" | "help" => {
            print_usage();
            Ok(())
        }
        "wait-file" => cmd::wait_file::run(cmd_args),
        "wait-turn" => cmd::wait_turn::run(cmd_args),
        "check-turn" => cmd::check_turn::run(cmd_args),
        _ => {
            eprintln!("Unknown command: {}", command);
            print_usage();
            process::exit(1);
        }
    };

    if let Err(e) = result {
        eprintln!("Error: {}", e);
        process::exit(1);
    }
}

fn print_usage() {
    print!(r#"Fast CLI for inter-agent file-based communication

Usage: agent-comms <COMMAND> [OPTIONS]

Commands:
  wait-file   Wait for a file matching pattern and sequence criteria
  wait-turn   Wait for the next numbered turn file (epist-game specialized)
  check-turn  Check the current state of a run without waiting

Options:
  -h, --help     Print help
  -V, --version  Print version

Use 'agent-comms <COMMAND> --help' for more info on a command.
"#);
}
