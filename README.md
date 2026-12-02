# 🧟 FrankenShield AI — Autonomous Cyber-Security Chimera
> **Official Submission for Kiroween 2026 ($100,000 USD Challenge)**  
> **Live Working App (Public, Zero Login):** [https://frankenshield-ai.vercel.app](https://frankenshield-ai.vercel.app)  
> **Category:** Frankenstein (Stitching together seemingly incompatible technologies into an unexpectedly powerful application)  
> **Bonus Track:** Best Startup Project (IC Neural Systems LLC)  
> **License:** [Apache 2.0](LICENSE)  

---

## ⚡ Overview & The Frankenstein Concept

In Mary Shelley's classic, Victor Frankenstein stitched together disparate corpses and animated them with an electric spark. **FrankenShield AI** applies this exact paradigm to modern sovereign cyber-security:

We stitch together three fundamentally incompatible technological limbs:
1. **The Bone & Sinew (Legacy Raw Sockets):** Low-level asynchronous TCP honeypot traps and tarpit daemons that capture port scanners and botnet probes.
2. **The Electric Pulse (Zero-Trust Cryptography):** High-speed Ed25519 digital signatures, anti-replay UUID nonces within a 30-second window, and an immutable SHA-256 Merkle tree ledger.
3. **The Sentient Brain (Autonomous Agentic Core):** Developed under **Kiro's native Spec-Driven Development** framework (`/.kiro`), exposing standardized Model Context Protocol (MCP) tools for automated threat neutralization.

```
+---------------------------------------------------------------------------------------+
|                                FRANKENSHIELD AI CHIMERA                               |
+---------------------------------------------------------------------------------------+
|                                                                                       |
|   [ LIMB 1: SENSORY TRAPS ]         [ LIMB 2: ELECTRIC PULSE ]      [ LIMB 3: BRAIN ] |
|   Raw Asyncio Socket Honeypots      Zero-Trust Sovereign Crypto     Kiro Agent & MCP  |
|   - Decoy Ports: 2222, 8088, 9099   - Ed25519 Payload Signatures    - MCP Server Tools|
|   - TCP Tarpit Anti-Scanner Delay   - SHA-256 Merkle Audit Tree     - DEFCON 5-to-1   |
|   - Shannon Entropy Analyzer        - Single-Use Replay Nonces      - Auto-Quarantine |
|                                                                                       |
+-------------------------------------------+-------------------------------------------+
                                            |
                                            v
+---------------------------------------------------------------------------------------+
|                        CYBERPUNK DARK-MODE OPERATOR HUD                               |
|   - Live Telemetry Stream                 - Real-Time Merkle Root Explorer            |
|   - Interactive M2M Signature Auditor     - Instant DEFCON 1 Sovereign Lockout        |
+---------------------------------------------------------------------------------------+
```

---

## 🚀 Key Features

1. **Decoy Socket Tarpits:**  
   Binds to simulated vulnerable services (SSH `2222`, Admin `8088`, M2M `9099`). When unauthorized scanners probe these ports, FrankenShield delays responses to exhaust attacker bandwidth, scores the host IP, and adds it to quarantine.
2. **Zero-Trust Ed25519 Signature Verification:**  
   Ensures that machine-to-machine (M2M) commands and agent transactions cannot be spoofed. Every transaction is signed with private keys, audited against public keys, and checked for nonce freshness.
3. **Immutable SHA-256 Merkle State Ledger:**  
   Every verified packet and security incident forms a leaf in a persistent Merkle tree, allowing cryptographic auditing of security states.
4. **Standardized Model Context Protocol (MCP) Server:**  
   Exposes tools (`audit_network_invariants`, `verify_payload_signature`, `get_defcon_status`, `neutralize_ip_threat`) for external AI agents in Kiro IDE, Cursor, or Claude Code.
5. **Cyberpunk Dark-Mode Monitoring HUD:**  
   High-contrast `#070B14` interface with glowing lozenges, real-time threat radar, and manual emergency lockout controls.

---

## 🎃 How Kiro Was Used in Development

FrankenShield AI was built entirely using **Kiro's agentic engineering workflows**:

### 1. Spec-Driven Development (`/.kiro/specs/`)
Rather than relying on unstructured "vibe coding", development was governed by formal specifications:
- **`requirements.md`:** Utilized EARS syntax (Easy Approach to Requirements Syntax) defining Ubiquitous, Event-Driven, and State-Driven constraints.
- **`design.md`:** Formalized the Frankenstein chimera dataflow and component boundaries.
- **`tasks.md`:** Broke implementation into wave-based DAGs (Directed Acyclic Graphs), executing cryptographic, socket, and API layers sequentially.

### 2. Contextual Steering Rules (`/.kiro/steering/`)
Context rules ensured the AI maintained zero-trust invariants across every file:
- **`product.md`:** Defined the sovereign security vision and target personas.
- **`tech.md`:** Enforced zero-dependency standards, Python 3.12+ type safety, and Ed25519 cryptographic primitives.
- **`structure.md`:** Mandated clean modular separation between core logic, API routers, and UI components.

### 3. Automated Agent Hooks (`/.kiro/hooks/`)
Event-driven JSON hooks enforced continuous quality and safety:
- **`post_file_save.json`:** Triggered automated compilation and syntax audits whenever Python source files were saved.
- **`pre_tool_use.json`:** Guardrail hook blocking destructive shell execution (e.g., recursive deletions or raw disk mutations).

### 4. Model Context Protocol (MCP) Interoperability
Exposed native MCP tool schemas (`mcp:frankenshield`) allowing Kiro agents to directly audit active socket invariants and verify cryptographic signatures.

---

## 🛠️ Quickstart & Local Installation

### Prerequisites
- Python 3.12 or higher
- Git

### Installation
```bash
# Clone the public repository
git clone https://github.com/kali2746/frankenshield-ai.git
cd frankenshield-ai

# Install dependencies
pip install -r requirements.txt
```

### Running the Test Suite
```bash
python -m pytest -v
```
*(All 6 unit tests verify cryptographic invariant closure, replay attack rejection, and DEFCON transitions in < 0.1s).*

### Launching the Cyberpunk Defense HUD
```bash
python -m uvicorn src.api.server:app --host 127.0.0.1 --port 8844
```
Open your browser and navigate to: **`http://127.0.0.1:8844`**

---

## 🏆 Kiroween 2026 Submission Information

- **Live Working App:** [https://frankenshield-ai.vercel.app](https://frankenshield-ai.vercel.app)
- **Public Repository:** [https://github.com/kali2746/frankenshield-ai](https://github.com/kali2746/frankenshield-ai)
- **Organization:** IC Neural Systems LLC (Miami, Florida)
- **Architect Handle:** `kali2746` (API Bank AI)
- **Category:** Frankenstein
- **Bonus Categories:** Best Startup Project ($10,000) & Best Demo ($1,000)
- **License:** Apache 2.0 (Open Source)
