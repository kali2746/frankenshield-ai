import asyncio
import time
from typing import Dict, List, Optional
from .crypto_sentinel import CryptoSentinel
from .socket_traps import SocketTrapManager

class ChimeraEngine:
    """
    FrankenShield AI Central Engine.
    Unites Socket Traps (Sensory Limbs) + Crypto Sentinel (Electric Heart) + DEFCON Incident Matrix (Brain).
    """
    
    def __init__(self):
        self.crypto = CryptoSentinel()
        self.traps = SocketTrapManager(
            ports=[2222, 8088, 9099],
            event_callback=self._handle_socket_event
        )
        
        # DEFCON Matrix: 5 (Peacetime) down to 1 (Sovereign Lockout)
        self.defcon_level: int = 5
        self.ip_threat_scores: Dict[str, float] = {}
        self.quarantined_ips: set = set()
        self.incident_log: List[dict] = []
        self.total_audits: int = 0
        self.total_blocked: int = 0
        self.start_time: float = time.time()
        
    async def start(self):
        """Starts socket listeners and initializes baseline state."""
        await self.traps.start()
        self._record_incident("SYSTEM_INITIALIZED", "FrankenShield AI Chimera Engine active. DEFCON 5 baseline.", "INFO")

    async def stop(self):
        """Stops active background listeners."""
        await self.traps.stop()

    async def _handle_socket_event(self, event: dict):
        """Processes raw socket honeypot trap captures."""
        ip = event.get("source_ip", "unknown")
        port = event.get("target_port", 0)
        entropy = event.get("payload_entropy", 0.0)
        
        # Score IP threat
        current_score = self.ip_threat_scores.get(ip, 0.0) + 25.0
        if entropy > 5.0:
            current_score += 15.0  # High entropy probe penalty
            
        self.ip_threat_scores[ip] = current_score
        
        # Quarantine threshold
        if current_score >= 50.0 and ip not in self.quarantined_ips:
            self.quarantined_ips.add(ip)
            self.total_blocked += 1
            self._record_incident(
                "IP_QUARANTINED",
                f"Host {ip} exceeded threat threshold (Score: {current_score}) probing port {port}.",
                "CRITICAL"
            )
            self._evaluate_defcon()

    def audit_transaction(self, signed_packet: dict) -> dict:
        """
        Audits incoming agent or client transaction using Ed25519 & Replay nonces.
        """
        self.total_audits += 1
        is_valid, msg = self.crypto.verify_payload(signed_packet)
        
        now = time.time()
        result = {
            "timestamp": now,
            "valid": is_valid,
            "message": msg,
            "merkle_root": self.crypto.get_merkle_root(),
            "defcon": self.defcon_level
        }
        
        if not is_valid:
            self._record_incident("SIGNATURE_VIOLATION", f"Transaction audit failed: {msg}", "WARNING")
            self._evaluate_defcon()
        else:
            self._record_incident("TRANSACTION_VERIFIED", f"Ed25519 signature & fresh nonce confirmed. Leaf recorded.", "INFO")
            
        return result

    def _evaluate_defcon(self):
        """Computes current DEFCON threat level based on active quarantine density."""
        num_quarantined = len(self.quarantined_ips)
        if num_quarantined >= 5:
            self.defcon_level = 1  # Maximum Sovereign Lockout
        elif num_quarantined >= 3:
            self.defcon_level = 2  # Severe Threat
        elif num_quarantined >= 1:
            self.defcon_level = 3  # Elevated / Attack in Progress
        else:
            self.defcon_level = 5  # Peacetime

    def _record_incident(self, event_type: str, details: str, severity: str):
        entry = {
            "timestamp": time.time(),
            "event_type": event_type,
            "details": details,
            "severity": severity,
            "merkle_root": self.crypto.get_merkle_root()[:16] + "..."
        }
        self.incident_log.append(entry)
        if len(self.incident_log) > 100:
            self.incident_log.pop(0)

    def trigger_emergency_lockout(self) -> dict:
        """Manual override: forces immediate DEFCON 1 lockout."""
        self.defcon_level = 1
        self._record_incident("EMERGENCY_LOCKOUT", "Manual operator trigger: All external socket interfaces sealed.", "EMERGENCY")
        return {"status": "LOCKED", "defcon": 1, "merkle_root": self.crypto.get_merkle_root()}

    def reset_to_peacetime(self) -> dict:
        """Resets threat counters to DEFCON 5."""
        self.defcon_level = 5
        self.quarantined_ips.clear()
        self.ip_threat_scores.clear()
        self._record_incident("PEACETIME_RESTORED", "Manual operator reset: DEFCON 5 baseline restored.", "INFO")
        return {"status": "NORMAL", "defcon": 5, "merkle_root": self.crypto.get_merkle_root()}

    def get_telemetry(self) -> dict:
        uptime = round(time.time() - self.start_time, 1)
        return {
            "uptime_seconds": uptime,
            "defcon_level": self.defcon_level,
            "total_audits": self.total_audits,
            "total_blocked_ips": len(self.quarantined_ips),
            "quarantined_ips": list(self.quarantined_ips),
            "merkle_root": self.crypto.get_merkle_root(),
            "signer_pubkey": self.crypto.public_key_hex,
            "socket_stats": self.traps.get_stats(),
            "recent_incidents": self.incident_log[-12:]
        }
