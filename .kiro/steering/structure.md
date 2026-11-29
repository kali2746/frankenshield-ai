# Repository Structure Steering — FrankenShield AI

```
frankenshield-ai/
├── .kiro/
│   ├── specs/
│   │   ├── requirements.md     # EARS-compliant specifications
│   │   ├── design.md           # Architecture & component dataflow
│   │   └── tasks.md            # Wave-based implementation DAG
│   ├── steering/
│   │   ├── product.md          # Vision, personas, value prop
│   │   ├── tech.md             # Stack constraints & engineering invariants
│   │   └── structure.md        # Layout rules and module boundaries
│   └── hooks/
│       ├── post_file_save.json # Automated linting & security verification hook
│       └── pre_tool_use.json   # Security gate hook for destructive command protection
├── src/
│   ├── core/
│   │   ├── chimera_engine.py   # Central threat orchestrator & DEFCON matrix
│   │   ├── socket_traps.py     # Asynchronous TCP honeypots & tarpit listener
│   │   ├── crypto_sentinel.py  # Ed25519 signing, nonces, & Merkle tree ledger
│   │   └── mcp_server.py       # Model Context Protocol standardized tools
│   ├── api/
│   │   └── server.py           # FastAPI application & telemetry endpoints
│   └── ui/
│       └── index.html          # Cyberpunk Dark-Mode monitoring HUD
├── tests/
│   ├── test_crypto.py          # Cryptographic signature & Merkle verification tests
│   ├── test_sockets.py         # Socket trap listener & tarpit tests
│   └── test_engine.py          # End-to-end DEFCON state transition tests
├── LICENSE                     # Apache 2.0 Open Source License
├── requirements.txt            # Python dependencies
└── README.md                   # Full Kiroween write-up & architecture documentation
```
