import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List
from rich.console import Console

console = Console()


class FileHandler:
    def __init__(self):
        self.output_dir = Path("captured_packets")
        self.output_dir.mkdir(exist_ok=True)

    def save_packets(self, packets: List[dict], target_ip: str) -> str:
        """
        Save captured packets to a JSON file.

        Args:
            packets (List[dict]): List of captured packets
            target_ip (str): IP address that was captured

        Returns:
            str: Path to saved file
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"capture_{target_ip}_{timestamp}.json"
            filepath = self.output_dir / filename

            data = {
                "capture_info": {
                    "target_ip": target_ip,
                    "timestamp": timestamp,
                    "packet_count": len(packets)
                },
                "packets": packets
            }
            # Open our saved packets file in write mode
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)

            console.log(f"[green]Packets saved to: {filepath}[/green]")
            return str(filepath)

        except Exception as e:
            console.log(f"[red]Error saving packets: {str(e)}[/red]")
            raise

    def load_packets(self, filepath: str) -> List[dict]:
        """
        Load packets from a JSON file.

        Args:
            filepath (str): Path to the JSON file

        Returns:
            List[dict]: List of loaded packets
        """
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                return data["packets"]

        except Exception as e:
            console.log(f"[red]Error loading packets: {str(e)}[/red]")
            raise
