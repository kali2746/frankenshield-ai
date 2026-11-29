# FrankenShield AI — Technical Design Document (TDD)
> **Kiroween 2026 // Category: Frankenstein Architecture**

---

## 1. Architectural Chimera Overview

FrankenShield AI intentionally unites three technological domains that were never designed to coexist:

```
+---------------------------------------------------------------------------------------+
|                                FRANKENSHIELD AI CORE                                  |
+---------------------------------------------------------------------------------------+
|                                                                                       |
|   [ LIMB 1: THE BONE & SINEW ]      [ LIMB 2: THE ELECTRIC PULSE ]   [ LIMB 3: BRAIN ]|
|   Low-Level Socket Traps           Zero-Trust Sovereign Crypto      Agentic MCP Core  |
|   - Asyncio TCP Listener           - Ed25519 Request Signing        - MCP Tools Engine|
|   - Zombie Connection Tarpit       - SHA-256 Merkle Audit Log       - Anomaly Reasoner|
|   - Entropy Probe Analyzer         - RAM Memory Shredding           - DEFCON Director |
|                                                                                       |
+-------------------------------------------+-------------------------------------------+
                                            |
                                            v
+---------------------------------------------------------------------------------------+
|                        HAUNTING CYBERPUNK MONITORING HUD                              |
|   - Real-Time Websocket Telemetry Stream   - Active Threat Radar Matrix               |
|   - One-Click Threat Mitigation Controls   - Cryptographic Audit Trail Explorer       |
+---------------------------------------------------------------------------------------+
```

---

## 2. Component Design & Specifications

### 2.1 Limb 1: Socket Traps (`src/core/socket_traps.py`)
- Employs non-blocking Python `asyncio` streams to bind to simulated vulnerable ports (e.g., SSH Decoy: `2222`, Admin Decoy: `8088`).
- Implements a TCP Tarpit: Slows down scanning automated bots by delaying socket responses while logging source IP, TCP flags, and payload headers.
- Emits structured telemetry events to the Chimera Engine.

### 2.2 Limb 2: Zero-Trust Cryptography (`src/core/crypto_sentinel.py`)
- **Signature Algorithm:** Ed25519 (Edwards-curve Digital Signature Algorithm) for zero-latency, tamper-proof payload signing.
- **Replay Protection:** Enforces a 30-second timestamp freshness window and UUID v4 single-use nonces.
- **Immutable Ledger:** Maintains a Merkle Tree where every packet hash forms a leaf node. The root hash is broadcast to external auditors to prove tamper-evident state continuity.

### 2.3 Limb 3: Model Context Protocol Server (`src/core/mcp_server.py`)
- Standardized JSON-RPC 2.0 tool interface allowing external coding agents (Kiro IDE, Kiro CLI, Cursor, Claude Code) to invoke:
  - `audit_network_invariants`: Scans all open sockets and flags security deviations.
  - `verify_payload_signature`: Verifies Ed25519 signatures and nonce freshness.
  - `get_defcon_status`: Returns current threat level, active blocks, and Merkle root.
  - `neutralize_ip_threat`: Adds malicious IP to active quarantine filter.

### 2.4 Presentation Layer: Cyberpunk HUD (`src/api/server.py` & `src/ui/index.html`)
- Ultra-dark `#060A12` aesthetic with emerald `#10B981`, cyan `#00E5FF`, and warning purple `#A855F7` neon accents.
- Embedded glassmorphism cards displaying live DEFCON status, socket telemetry metrics, threat logs, and manual emergency lockout triggers.
