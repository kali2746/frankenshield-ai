import time
import uuid
import hashlib
import json
from typing import Dict, List, Tuple, Optional
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.exceptions import InvalidSignature

class CryptoSentinel:
    """
    Zero-Trust Sovereign Cryptographic Engine.
    Handles Ed25519 payload signing, anti-replay verification, and SHA-256 Merkle tree calculation.
    """
    
    def __init__(self):
        # Generate or load sovereign sentinel keypair
        self._private_key = ed25519.Ed25519PrivateKey.generate()
        self._public_key = self._private_key.public_key()
        self._public_bytes = self._public_key.public_bytes_raw()
        self._public_hex = self._public_bytes.hex()
        
        # In-memory nonce cache to prevent replay attacks
        self._seen_nonces: Dict[str, float] = {}
        self._drift_window = 30.0  # 30-second timestamp drift limit
        
        # Merkle Tree Audit Leaf Hashes
        self._leaf_hashes: List[str] = []
        
    @property
    def public_key_hex(self) -> str:
        return self._public_hex

    def sign_payload(self, data: dict) -> dict:
        """
        Signs an arbitrary dictionary payload, attaching timestamp and unique nonce.
        """
        nonce = str(uuid.uuid4())
        timestamp = time.time()
        
        payload_copy = dict(data)
        payload_copy["_timestamp"] = timestamp
        payload_copy["_nonce"] = nonce
        
        serialized = json.dumps(payload_copy, sort_keys=True).encode("utf-8")
        signature_bytes = self._private_key.sign(serialized)
        
        # Record into Merkle ledger
        leaf_hash = hashlib.sha256(serialized + signature_bytes).hexdigest()
        self._leaf_hashes.append(leaf_hash)
        
        return {
            "payload": payload_copy,
            "signature": signature_bytes.hex(),
            "signer_pubkey": self._public_hex,
            "merkle_leaf": leaf_hash
        }

    def verify_payload(self, signed_packet: dict) -> Tuple[bool, str]:
        """
        Strict Zero-Trust Verification:
        1. Checks timestamp drift <= 30s.
        2. Checks single-use UUID nonce (eliminates replay attacks).
        3. Cryptographically verifies Ed25519 signature.
        """
        try:
            payload = signed_packet.get("payload", {})
            signature_hex = signed_packet.get("signature", "")
            pubkey_hex = signed_packet.get("signer_pubkey", "")
            
            if not payload or not signature_hex or not pubkey_hex:
                return False, "Missing payload, signature, or signer pubkey"
                
            # 1. Timestamp Freshness Check
            pkt_time = float(payload.get("_timestamp", 0))
            now = time.time()
            if abs(now - pkt_time) > self._drift_window:
                return False, f"Timestamp drift exceeded: {abs(now - pkt_time):.2f}s > {self._drift_window}s"
                
            # 2. Nonce Replay Check
            nonce = str(payload.get("_nonce", ""))
            if not nonce:
                return False, "Missing single-use nonce"
            if nonce in self._seen_nonces:
                return False, f"Replay attack detected: nonce {nonce} has already been consumed"
                
            # Prune nonces older than drift window
            self._cleanup_nonces(now)
            self._seen_nonces[nonce] = now
            
            # 3. Ed25519 Cryptographic Verification
            pubkey_bytes = bytes.fromhex(pubkey_hex)
            verifier = ed25519.Ed25519PublicKey.from_public_bytes(pubkey_bytes)
            
            serialized = json.dumps(payload, sort_keys=True).encode("utf-8")
            signature_bytes = bytes.fromhex(signature_hex)
            
            verifier.verify(signature_bytes, serialized)
            
            # Append verified leaf to audit tree
            leaf_hash = hashlib.sha256(serialized + signature_bytes).hexdigest()
            self._leaf_hashes.append(leaf_hash)
            
            return True, "Valid signature and fresh nonce"
            
        except InvalidSignature:
            return False, "Cryptographic signature verification failed (Tampered Payload)"
        except Exception as e:
            return False, f"Verification error: {str(e)}"

    def get_merkle_root(self) -> str:
        """
        Computes the current SHA-256 Merkle root hash of all recorded leaves.
        """
        if not self._leaf_hashes:
            return hashlib.sha256(b"FRANKENSHIELD_GENESIS_ROOT").hexdigest()
            
        current_layer = list(self._leaf_hashes)
        while len(current_layer) > 1:
            if len(current_layer) % 2 == 1:
                current_layer.append(current_layer[-1])  # Duplicate last element if odd
                
            next_layer = []
            for i in range(0, len(current_layer), 2):
                combined = current_layer[i] + current_layer[i + 1]
                h = hashlib.sha256(combined.encode("utf-8")).hexdigest()
                next_layer.append(h)
            current_layer = next_layer
            
        return current_layer[0]

    def _cleanup_nonces(self, current_time: float):
        cutoff = current_time - (self._drift_window * 2)
        self._seen_nonces = {k: v for k, v in self._seen_nonces.items() if v > cutoff}
