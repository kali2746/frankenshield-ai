import pytest
import time
import asyncio
from src.core.crypto_sentinel import CryptoSentinel
from src.core.socket_traps import SocketTrapManager
from src.core.chimera_engine import ChimeraEngine
from src.core.mcp_server import FrankenShieldMCPServer

def test_crypto_signing_and_verification():
    crypto = CryptoSentinel()
    payload = {"account": "IC_NEURAL_SYSTEMS", "action": "M2M_TRANSFER", "amount": 1000}
    
    # Sign
    signed = crypto.sign_payload(payload)
    assert "signature" in signed
    assert "signer_pubkey" in signed
    assert signed["signer_pubkey"] == crypto.public_key_hex
    
    # Verify valid
    is_valid, msg = crypto.verify_payload(signed)
    assert is_valid is True
    assert "Valid" in msg

def test_crypto_tampering_detection():
    crypto = CryptoSentinel()
    payload = {"account": "IC_NEURAL_SYSTEMS", "amount": 1000}
    signed = crypto.sign_payload(payload)
    
    # Tamper payload
    signed["payload"]["amount"] = 999999
    is_valid, msg = crypto.verify_payload(signed)
    assert is_valid is False
    assert "Tampered" in msg or "failed" in msg

def test_crypto_replay_attack_prevention():
    crypto = CryptoSentinel()
    payload = {"action": "SINGLE_USE_COMMAND"}
    signed = crypto.sign_payload(payload)
    
    # First verification passes
    is_valid1, _ = crypto.verify_payload(signed)
    assert is_valid1 is True
    
    # Second verification with same nonce MUST fail
    is_valid2, msg2 = crypto.verify_payload(signed)
    assert is_valid2 is False
    assert "Replay attack detected" in msg2

def test_merkle_tree_calculation():
    crypto = CryptoSentinel()
    root_genesis = crypto.get_merkle_root()
    assert len(root_genesis) == 64  # SHA-256 hex string
    
    # Add leaves
    crypto.sign_payload({"tx": 1})
    crypto.sign_payload({"tx": 2})
    root_updated = crypto.get_merkle_root()
    assert len(root_updated) == 64
    assert root_updated != root_genesis

def test_mcp_server_tools():
    engine = ChimeraEngine()
    mcp = FrankenShieldMCPServer(engine)
    
    tools = mcp.get_tool_definitions()
    tool_names = [t["name"] for t in tools]
    assert "audit_network_invariants" in tool_names
    assert "verify_payload_signature" in tool_names
    assert "get_defcon_status" in tool_names
    
    # Call get_defcon_status
    res = mcp.handle_call_tool("get_defcon_status", {})
    assert res["defcon"] == 5

def test_engine_defcon_transitions():
    async def _test():
        engine = ChimeraEngine()
        assert engine.defcon_level == 5
        
        # Simulate hostile IP quarantines
        engine.quarantined_ips.add("192.168.1.100")
        engine._evaluate_defcon()
        assert engine.defcon_level == 3
        
        engine.quarantined_ips.add("192.168.1.101")
        engine.quarantined_ips.add("192.168.1.102")
        engine._evaluate_defcon()
        assert engine.defcon_level == 2
        
        # Emergency Lockout
        engine.trigger_emergency_lockout()
        assert engine.defcon_level == 1
        
        # Reset
        engine.reset_to_peacetime()
        assert engine.defcon_level == 5
    asyncio.run(_test())
