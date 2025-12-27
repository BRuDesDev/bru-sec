import pyshark as ps
from typing import List, Optional
import ipaddress
from rich.console import Console

console = Console()


class PacketCapture:
    def __init__(self):
        self.capture = None

    def validate_ip(self, ip: str) -> bool:
        """Validate if the provided IP address is valid."""
        try:
            ipaddress.ip_address(ip)
            return True
        except ValueError:
            return False

    def start_capture(self, target_ip: str, interface: str = None, duration: int = 60) -> List[dict]:
        """
        Start packet capture for the specified IP address.

        Args:
            target_ip (str): IP address to capture packets for
            interface (str): Network interface to use
            duration (int): Duration of capture in seconds

        Returns:
            List[dict]: List of captured packets as dictionaries
        """
        if not self.validate_ip(target_ip):
            raise ValueError("Invalid IP address provided")

        try:
            # Create capture object
            if interface:
                self.capture = ps.LiveCapture(interface=interface)
            else:
                self.capture = ps.LiveCapture()

            # Set capture filter for target IP
            self.capture.bpf_filter = f'host {target_ip}'

            packets = []
            console.log(f"Starting packet capture for IP: {target_ip}")

            # Capture packets
            for packet in self.capture.sniff_continuously(packet_count=100):
                packet_dict = self._parse_packet(packet)
                packets.append(packet_dict)

                if len(packets) >= 100:  # Limit to 100 packets for demo
                    break

            return packets

        except Exception as e:
            console.log(f"[red]Error during packet capture: {str(e)}[/red]")
            raise

    def _parse_packet(self, packet) -> dict:
        """Convert packet to dictionary format."""
        packet_dict = {
            'timestamp': str(packet.sniff_time),
            'protocol': packet.transport_layer if hasattr(packet, 'transport_layer') else 'Unknown',
            'length': packet.length,
            'source_ip': packet.ip.src if hasattr(packet, 'ip') else 'Unknown',
            'dest_ip': packet.ip.dst if hasattr(packet, 'ip') else 'Unknown',
        }

        # Add port information if available
        if hasattr(packet, 'tcp'):
            packet_dict.update({
                'source_port': packet.tcp.srcport,
                'dest_port': packet.tcp.dstport
            })
        elif hasattr(packet, 'udp'):
            packet_dict.update({
                'source_port': packet.udp.srcport,
                'dest_port': packet.udp.dstport
            })

        return packet_dict
