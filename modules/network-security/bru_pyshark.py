import scapy

from scapy.all import sniff


def packet_callback(packet):
    print(packet.summary())


def packet_cb_show(packet):
    packet.show()


# Capture packets on the default interface
sniff(prn=packet_cb_show, count=10)
