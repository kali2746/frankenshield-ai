# Technical Steering — FrankenShield AI

## Tech Stack
- **Language:** Python 3.12+ (Type-annotated, strict adherence to zero-deprecation standards)
- **Async Runtime:** `asyncio` native non-blocking TCP server and task streams
- **Cryptography:** Ed25519 digital signatures (`cryptography` / `PyNaCl` or pure Python fallback), SHA-256 Merkle tree calculation
- **Web API Layer:** `FastAPI` + `Uvicorn` for high-throughput, low-latency REST endpoints
- **Interoperability:** Model Context Protocol (MCP) JSON-RPC 2.0 interface
- **UI Architecture:** Single-file Cyberpunk Dark-Mode HTML5, CSS3 Grid/Flexbox, Vanilla ES6 JavaScript (Zero heavy node_modules build step required for UI)

## Invariants & Guardrails
- **Zero Purchases Rule:** Zero paid API keys required. All features run 100% locally.
- **Strict Error Handling:** Socket listener errors must never crash the main engine loop; failed connections are quarantined silently.
- **Idempotency & Replay Resistance:** Every signed payload must validate nonce freshness within 30 seconds.
