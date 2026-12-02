import os
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from ..core.chimera_engine import ChimeraEngine
from ..core.mcp_server import FrankenShieldMCPServer

engine = ChimeraEngine()
mcp_server = FrankenShieldMCPServer(engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Start raw TCP socket traps locally (graceful cloud mode on serverless)
    if os.environ.get("VERCEL"):
        engine._record_incident("SYSTEM_INITIALIZED", "FrankenShield AI Chimera Engine active (Cloud Edge Mode). DEFCON 5 baseline.", "INFO")
    else:
        await engine.start()
    yield
    # Shutdown: Stop socket traps
    if not os.environ.get("VERCEL"):
        await engine.stop()

app = FastAPI(title="FrankenShield AI", version="1.0.0", lifespan=lifespan)

UI_HTML_PATH = os.path.join(os.path.dirname(__file__), "..", "ui", "index.html")

@app.get("/", response_class=HTMLResponse)
async def serve_hud():
    """Serves the Cyberpunk Dark-Mode Monitoring HUD."""
    if os.path.exists(UI_HTML_PATH):
        with open(UI_HTML_PATH, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>FrankenShield AI Core Online</h1>"

@app.get("/api/telemetry")
async def get_telemetry():
    """Returns real-time engine telemetry, DEFCON level, and socket stats."""
    return engine.get_telemetry()

@app.post("/api/audit")
async def audit_packet(packet: dict):
    """Audits an incoming signed transaction packet."""
    return engine.audit_transaction(packet)

@app.post("/api/test/sign-and-audit")
async def test_sign_and_audit():
    """Simulates an M2M agent transaction: signs with Ed25519 and audits it."""
    sample_tx = {
        "source_agent": "Aura_Spatial_Cockpit_Agent",
        "action": "TRANSFER_VAULT_LIQUIDITY",
        "amount": 2500.00,
        "currency": "USD"
    }
    signed = engine.crypto.sign_payload(sample_tx)
    audit = engine.audit_transaction(signed)
    return {
        "signed_packet": signed,
        "audit_result": audit
    }

@app.post("/api/test/simulate-probe")
async def simulate_probe():
    """Simulates a malicious network scanner probe against the decoy SSH port (2222)."""
    if not os.environ.get("VERCEL"):
        try:
            reader, writer = await asyncio.open_connection("127.0.0.1", 2222)
            writer.write(b"ATTACKER_SSH_PROBE_V1\r\n")
            await writer.drain()
            await asyncio.sleep(0.1)
            writer.close()
            await writer.wait_closed()
            return {"status": "PROBE_SENT", "target_port": 2222, "result": "Captured in socket tarpit"}
        except Exception:
            pass
    # Serverless / fallback tarpit capture path
    import time as _time
    sim_ip = "198.51.100.42"
    raw_probe = b"SSH-2.0-Scanner_Probe_v1\r\n"
    trap_event = {
        "timestamp": _time.time(),
        "target_port": 2222,
        "source_ip": sim_ip,
        "source_port": 54321,
        "payload_bytes": len(raw_probe),
        "payload_entropy": round(engine.traps._calculate_entropy(raw_probe), 3),
        "hex_preview": raw_probe.hex(),
        "action": "TARPIT_QUARANTINE"
    }
    engine.traps.trap_history.append(trap_event)
    await engine._handle_socket_event(trap_event)
    return {
        "status": "PROBE_CAPTURED",
        "source_ip": sim_ip,
        "target_port": 2222,
        "result": "Captured in FrankenShield decoy tarpit & scored"
    }

@app.post("/api/defcon/lockout")
async def trigger_lockout():
    """Forces emergency DEFCON 1 Lockout."""
    return engine.trigger_emergency_lockout()

@app.post("/api/defcon/reset")
async def reset_peacetime():
    """Resets to DEFCON 5 Peacetime baseline."""
    return engine.reset_to_peacetime()

# Model Context Protocol (MCP) JSON-RPC Endpoint
@app.post("/mcp")
async def mcp_endpoint(rpc_request: dict):
    """Standardized JSON-RPC 2.0 Model Context Protocol endpoint."""
    method = rpc_request.get("method", "")
    params = rpc_request.get("params", {})
    rpc_id = rpc_request.get("id", 1)
    
    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": rpc_id,
            "result": {"tools": mcp_server.get_tool_definitions()}
        }
    elif method == "tools/call":
        tool_name = params.get("name", "")
        arguments = params.get("arguments", {})
        res = mcp_server.handle_call_tool(tool_name, arguments)
        return {
            "jsonrpc": "2.0",
            "id": rpc_id,
            "result": {"content": [{"type": "text", "text": str(res)}]}
        }
    else:
        return {
            "jsonrpc": "2.0",
            "id": rpc_id,
            "error": {"code": -32601, "message": f"Method {method} not found"}
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.api.server:app", host="127.0.0.1", port=8844, reload=False)
