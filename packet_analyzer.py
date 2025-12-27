from typing import List, Dict
from collections import Counter
from rich.console import Console
from rich.table import Table

console = Console()


class PacketAnalyzer:
    def analyze_packets(self, packets: List[dict]) -> Dict:
        """
        Analyze captured packets and generate statistics.

        Args:
            packets (List[dict]): List of captured packets

        Returns:
            Dict: Analysis results
        """
        if not packets:
            return {"error": "No packets to analyze"}

        try:
            analysis = {
                'total_packets': len(packets),
                'protocols': Counter([p['protocol'] for p in packets]),
                'avg_packet_size': sum(int(p['length']) for p in packets) / len(packets),
                'unique_sources': len(set(p['source_ip'] for p in packets)),
                'unique_destinations': len(set(p['dest_ip'] for p in packets)),
            }

            return analysis

        except Exception as e:
            console.log(f"[red]Error during packet analysis: {str(e)}[/red]")
            raise

    def display_analysis(self, analysis: Dict):
        """Display analysis results in a formatted table."""
        try:
            # Create main statistics table
            stats_table = Table(title="Packet Analysis Results")
            stats_table.add_column("Metric", style="cyan")
            stats_table.add_column("Value", style="magenta")

            stats_table.add_row("Total Packets", str(analysis['total_packets']))
            stats_table.add_row("Average Packet Size", f"{analysis['avg_packet_size']:.2f} bytes")
            stats_table.add_row("Unique Sources", str(analysis['unique_sources']))
            stats_table.add_row("Unique Destinations", str(analysis['unique_destinations']))

            console.print(stats_table)

            # Create protocols table
            proto_table = Table(title="Protocol Distribution")
            proto_table.add_column("Protocol", style="cyan")
            proto_table.add_column("Count", style="magenta")

            for protocol, count in analysis['protocols'].items():
                proto_table.add_row(protocol, str(count))

            console.print(proto_table)

        except Exception as e:
            console.log(f"[red]Error displaying analysis: {str(e)}[/red]")
            raise
