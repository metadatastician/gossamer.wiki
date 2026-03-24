# Gossamer

Build desktop apps that can't leak resources. By design, not by discipline.

## Quick Start

See the [main README](https://github.com/hyperpolymath/gossamer#readme) for installation and usage.

## Key Concepts

- **Compiler-enforced resource safety** -- Webview handles, IPC messages, and permissions are all verified at compile time. Leaked handles and permission bypasses become compile errors, not production incidents.
- **Linear types for memory** -- Region-based memory with linear types (`let!`) means deterministic, zero-overhead cleanup. No garbage collector, ever.
- **Lightweight binaries** -- Wraps the OS native webview (WebKitGTK, WKWebView, WebView2) producing ~1MB binaries, compared to Electron's ~150MB.

## Architecture

Gossamer uses [Ephapax](https://github.com/hyperpolymath/ephapax) (a dyadic affine/linear language) for the backend, with a web frontend running inside the OS webview. The Zig FFI layer (`libgossamer.so`) provides the native window, IPC, and resource management. Idris2 ABI definitions formally prove interface correctness.

See [docs/](https://github.com/hyperpolymath/gossamer/tree/main/docs) for architecture details.

## Related Projects

- [Ephapax](https://github.com/hyperpolymath/ephapax) -- The language Gossamer backends are written in
- [PanLL](https://github.com/hyperpolymath/panll) -- Human-Things Interface built on Gossamer
- [Stapeln](https://github.com/hyperpolymath/stapeln) -- Visual container designer (Gossamer frontend)
- [IDApTIK](https://github.com/hyperpolymath/idaptik) -- Game with Gossamer integration planned

## Contributing

See [CONTRIBUTING.md](https://github.com/hyperpolymath/gossamer/blob/main/CONTRIBUTING.md).

## License

[PMPL-1.0-or-later](https://github.com/hyperpolymath/palimpsest-license)