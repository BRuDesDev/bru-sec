import nmap3
import os
import sys
import subprocess
import pprint

nmap = nmap3.Nmap()
ip_to_map = "192.168.1.183"


def is_root():
    return os.geteuid() == 0  # Returns True if root, False otherwise


if not is_root():
    subprocess.run(["sudo", sys.executable] + sys.argv)  # Relaunch with sudo
    sys.exit(0)  # Exit original script
else:
    print("[+] Running as root.")

nmap_commands = {
    "os-detection": nmap.nmap_os_detection(ip_to_map),
    "nmap_version": nmap.nmap_version(),
    "top_port_scan": nmap.scan_top_ports(ip_to_map),
    "dns_brute_script": nmap.nmap_dns_brute_script(ip_to_map),
    "list_scan": nmap.nmap_list_scan(ip_to_map),
    "subnet_scan": nmap.nmap_subnet_scan(ip_to_map),
    "version_detection": nmap.nmap_version_detection(ip_to_map)
}

# nmap scanning techniques
nmap = nmap3.NmapScanTechniques()

scan_techniques = {
    "fin_scan": nmap.nmap_fin_scan(ip_to_map),
    "idle_scan": nmap.nmap_idle_scan(ip_to_map),
    "ping_scan": nmap.nmap_ping_scan(ip_to_map),
    "syn_scan": nmap.nmap_syn_scan(ip_to_map),
    "tcp_scan": nmap.nmap_tcp_scan(ip_to_map),
    "udp_scan": nmap.nmap_udp_scan(ip_to_map)
}
