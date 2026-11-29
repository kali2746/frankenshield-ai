import asyncio
import math
import time
from typing import Dict, List, Callable, Optional

class SocketTrapManager:
    """
    Low-level Asynchronous Raw Socket Trap & Tarpit Engine.
    Simulates vulnerable network ports to capture bot scanners and probes.
    """
    
    def __init__(self, ports: List[int] = None, event_callback: Optional[Callable] = None):
        self.ports = ports or [2222, 8088, 9099]  # Decoy SSH, Decoy Admin, Decoy API
        self.event_callback = event_callback
        self.servers: List[asyncio.Server] = []
        self.active_connections: Dict[str, dict] = {}
        self.trap_history: List[dict] = []
        self._is_running = False

    async def start(self):
        """Starts asynchronous TCP listeners across all configured decoy ports."""
        self._is_running = True
        for port in self.ports:
            try:
                server = await asyncio.start_server(
                    lambda r, w, p=port: self._handle_client(r, w, p),
                    "127.0.0.1", port
                )
                self.servers.append(server)
            except Exception as e:
                # If port in use, log and continue gracefully
                print(f"[SocketTrap] Notice: Port {port} skipped: {e}")

    async def stop(self):
        """Stops all active trap listeners."""
        self._is_running = False
        for server in self.servers:
            server.close()
            await server.wait_closed()
        self.servers.clear()

    async def _handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter, port: int):
        peer = writer.get_extra_info("peername")
        ip = peer[0] if peer else "unknown"
        port_num = peer[1] if peer else 0
        
        # Read initial burst
        try:
            # 2-second timeout for banner grab
            raw_data = await asyncio.wait_for(reader.read(1024), timeout=2.0)
        except asyncio.TimeoutError:
            raw_data = b""
        except Exception:
            raw_data = b""

        entropy = self._calculate_entropy(raw_data)
        hex_preview = raw_data[:32].hex() if raw_data else "EMPTY_PROBE"
        
        trap_event = {
            "timestamp": time.time(),
            "target_port": port,
            "source_ip": ip,
            "source_port": port_num,
            "payload_bytes": len(raw_data),
            "payload_entropy": round(entropy, 3),
            "hex_preview": hex_preview,
            "action": "TARPIT_QUARANTINE"
        }
        
        self.trap_history.append(trap_event)
        if len(self.trap_history) > 200:
            self.trap_history.pop(0)

        if self.event_callback:
            if asyncio.iscoroutinefunction(self.event_callback):
                await self.event_callback(trap_event)
            else:
                self.event_callback(trap_event)

        # TCP Tarpit: Hold socket open with slow fake banner response to tie up bot scanning thread
        try:
            banner = b"SSH-2.0-FrankenShield_Honeypot_Zombie_Trap\r\n" if port == 2222 else b"HTTP/1.1 403 Forbidden\r\nServer: Chimera/1.0\r\n\r\n"
            writer.write(banner)
            await writer.drain()
            await asyncio.sleep(0.5)  # Tarpit delay
        except Exception:
            pass
        finally:
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass

    def _calculate_entropy(self, data: bytes) -> float:
        """Shannon entropy metric (0.0 to 8.0) to detect encrypted/compressed payloads."""
        if not data:
            return 0.0
        entropy = 0.0
        for x in range(256):
            p_x = float(data.count(x)) / len(data)
            if p_x > 0:
                entropy += - p_x * math.log(p_x, 2)
        return entropy

    def get_stats(self) -> dict:
        return {
            "active_traps": len(self.servers),
            "monitored_ports": self.ports,
            "total_intercepted": len(self.trap_history),
            "recent_events": self.trap_history[-10:]
        }
