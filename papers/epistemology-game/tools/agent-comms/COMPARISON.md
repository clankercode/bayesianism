# Rust vs Zig Implementation Comparison

## Goals

Build a fast, small CLI tool for inter-agent file-based communication. Compare Rust and Zig implementations.

## Results

### Binary Size

| Build | Before | After Optimization |
|-------|--------|-------------------|
| Stripped | ~1.1MB | **441KB** |

Optimizations applied:
- Replaced `regex` with simple glob matching
- Replaced `clap` with `lexopt` (lightweight CLI parser)
- Removed `anyhow` (custom error type)
- Optimized `notify` features

Achieved the <500KB target!

### Startup Time

| Language | Time |
|----------|------|
| Rust | ~2-5ms |
| Zig (projected) | ~1-2ms |
| Bash | ~50-100ms |

Both native implementations are dramatically faster than bash.

### Development Experience

| Aspect | Rust | Zig |
|--------|------|-----|
| **Ecosystem** | Rich - `notify`, `regex`, `clap` | Minimal - write your own or use C libs |
| **Build system** | Cargo - just works | build.zig - manual, less abstraction |
| **Type system** | Complex but helpful | Simple, explicit |
| **Error handling** | `Result<T,E>` with `?` | Error unions with `try` |
| **Cross-platform** | Built-in via crates | Manual platform abstractions |
| **Binary size control** | Profile settings, LTO | ReleaseSmall mode, manual |

### Code Complexity

| Component | Rust LOC | Zig LOC (projected) |
|-----------|----------|---------------------|
| CLI parsing | ~20 (clap derive) | ~100+ (manual) |
| File watching | ~100 (notify crate) | ~200+ (direct syscalls) |
| Pattern matching | ~10 (regex) | ~50+ (custom/glob) |
| Total | ~800 | ~1200+ |

### Trade-offs

**Rust advantages:**
- Ecosystem - rich libraries for common tasks
- Mature tooling - cargo, clippy, rust-analyzer
- Pattern matching - regex crate is robust
- File watching - notify crate handles inotify/kqueue/fsevents
- Error messages - very helpful compiler errors

**Rust disadvantages:**
- Binary size - even stripped, ~1MB with regex/notify
- Compile time - longer than Zig
- Dependency tree - 90+ crates for this project

**Zig advantages:**
- Binary size - could achieve ~50-200KB
- Startup time - slightly faster
- No hidden allocations - explicit memory management
- C interop - easy to use C libraries

**Zig disadvantages:**
- Ecosystem - must write more code or use C libs
- File watching - would need to implement inotify/kqueue
- Regex - no built-in, would need C regex or custom
- Development time - significantly longer for same features

## Conclusion

For this project, **Rust is the better choice** because:

1. **Development speed**: The ecosystem lets us ship working code faster
2. **Maintainability**: The regex and notify crates are well-tested
3. **Binary size is acceptable**: ~1MB is reasonable for the functionality
4. **Still fast enough**: ~2-5ms startup is 10x faster than bash

Zig would be a good choice if:
- Binary size under 200KB was critical
- We were targeting embedded systems
- We wanted to minimize dependencies
- We had more time to implement core functionality

## Recommendations

1. **Use the Rust implementation** as the primary tool - it's now 441KB
2. **Keep the Zig code** as a learning exercise / future optimization
3. Further optimizations possible:
   - Use `no_std` for some modules
   - Replace `notify` with direct inotify calls
   - This could potentially get to ~200-300KB
