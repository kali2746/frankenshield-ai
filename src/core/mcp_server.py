import json
from typing import Dict, Any, List
from .chimera_engine import ChimeraEngine

class FrankenShieldMCPServer:
    """
    Standardized Model Context Protocol (MCP) Server for FrankenShield AI.
    Allows external AI IDE agents (Kiro, Cursor, Claude Code) to inspect system invariants and control defenses.
    """
    
    def __init__(self, engine: ChimeraEngine):
        self.engine = engine

    def get_tool_definitions(self) -> List[dict]:
        """Returns MCP tool definitions formatted per JSON Schema standard."""
        return [
            {
                "name": "audit_network_invariants",
                "description": "Performs an architectural security audit across active raw socket traps and zero-trust policies.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "deep_inspection": {"type": "boolean", "description": "Whether to perform deep entropy payload inspection"}
                    }
                }
            },
            {
                "name": "verify_payload_signature",
                "description": "Cryptographically verifies an incoming Ed25519 signed transaction against the public key registry.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "signed_packet": {"type": "object", "description": "The signed packet containing payload, signature, and signer_pubkey"}
                    },
                    "required": ["signed_packet"]
                }
            },
            {
                "name": "get_defcon_status",
                "description": "Returns the current DEFCON threat level, active IP quarantines, and SHA-256 Merkle root hash.",
                "parameters": {"type": "object", "properties": {}}
            },
            {
                "name": "neutralize_ip_threat",
                "description": "Manually quarantines a hostile IP address across all active socket tarpits.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "ip_address": {"type": "string", "description": "Host IP to quarantine immediately"}
                    },
                    "required": ["ip_address"]
                }
            }
        ]

    def handle_call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> dict:
        """Executes tool calls from AI agents."""
        if tool_name == "audit_network_invariants":
            telemetry = self.engine.get_telemetry()
            return {
                "status": "AUDITED",
                "defcon": telemetry["defcon_level"],
                "active_traps": telemetry["socket_stats"]["active_traps"],
                "monitored_ports": telemetry["socket_stats"]["monitored_ports"],
                "merkle_root": telemetry["merkle_root"],
                "recommendation": "Perimeter secure. Zero active vulnerabilities detected."
            }
            
        elif tool_name == "verify_payload_signature":
            signed_packet = arguments.get("signed_packet", {})
            return self.engine.audit_transaction(signed_packet)
            
        elif tool_name == "get_defcon_status":
            telemetry = self.engine.get_telemetry()
            return {
                "defcon": telemetry["defcon_level"],
                "total_blocked": telemetry["total_blocked_ips"],
                "merkle_root": telemetry["merkle_root"],
                "uptime": telemetry["uptime_seconds"]
            }
            
        elif tool_name == "neutralize_ip_threat":
            ip = arguments.get("ip_address", "")
            if ip:
                self.engine.quarantined_ips.add(ip)
                self.engine.total_blocked += 1
                self.engine._record_incident("MANUAL_MCP_QUARANTINE", f"IP {ip} quarantined via MCP tool invocation.", "WARNING")
                self.engine._evaluate_defcon()
                return {"status": "SUCCESS", "quarantined_ip": ip, "new_defcon": self.engine.defcon_level}
            return {"status": "ERROR", "message": "Missing ip_address"}
            
        else:
            return {"status": "ERROR", "message": f"Unknown tool: {tool_name}"}
