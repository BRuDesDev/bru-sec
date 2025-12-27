import argparse
from rich.console import Console
from packet_capture import PacketCapture
from packet_analyzer import PacketAnalyzer
from file_handler import FileHandler

console = Console()


def parse_arguments():
    parser = argparse.ArgumentParser(description="Network Packet Capture Tool")
    parser.add_argument("--ip", required=True, help="Target IP address on which to capture packets")
    parser.add_argument("--interface", help="Network interface to use (optional)")
    parser.add_argument("--duration", type=int, default=60, help="Duration of capture in seconds (default: 60)")
    return parser.parse_args()


def main():
    try:
        # Parse command line arguments
        args = parse_arguments()

        # Initialize components
        capturer = PacketCapture()
        analyzer = PacketAnalyzer()
        file_handler = FileHandler()

        # Start packet capture
        console.log("[yellow]Starting packet capture...[/yellow]")
        packets = capturer.start_capture(args.ip, args.interface, args.duration)

        # Save packets to file
        filepath = file_handler.save_packets(packets, args.ip)

        # Analyze packets
        console.log("[yellow]Analyzing captured packets...[/yellow]")
        analysis = analyzer.analyze_packets(packets)

        # Display analysis results
        console.log("[green]Analysis complete![/green]")
        analyzer.display_analysis(analysis)

    except KeyboardInterrupt:
        console.log("[yellow]Capture interrupted by user[/yellow]")
    except Exception as e:
        console.log(f"[red]Error: {str(e)}[/red]")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
