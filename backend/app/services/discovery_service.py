from ipaddress import IPv4Network
from threading import Lock

from scapy.all import ARP, Ether, srp, conf

from backend.app.core.config import settings
from backend.app.schemas.device import DeviceCreate


scan_lock = Lock()


class DiscoveryService:

    @staticmethod
    def discover(network: str) -> list[DeviceCreate]:

        subnet = IPv4Network(network, strict=False)

        if not subnet.subnet_of(settings.NETWORK_CIDR):
            raise ValueError(
                "Network is outside the allowed scope"
            )

        if subnet.num_addresses > 256:
            raise ValueError(
                "Network range is too large"
            )

        with scan_lock:

            interface, _, _ = conf.route.route(
                str(subnet.network_address + 1)
            )

            packet = (
                Ether(dst="ff:ff:ff:ff:ff:ff")
                / ARP(pdst=str(subnet))
            )

            answered, _ = srp(
                packet,
                iface=interface,
                timeout=3,
                retry=1,
                verbose=False
            )

            devices = {}

            for _, response in answered:

                ip_address = response.psrc
                mac_address = response.hwsrc.upper()

                is_gateway = (
                    ip_address == settings.NETWORK_GATEWAY
                )

                devices[ip_address] = DeviceCreate(
                    ip_address=ip_address,
                    mac_address=mac_address,
                    hostname=(
                        "Gateway" if is_gateway else "Unknown"
                    ),
                    device_type=(
                        "Router" if is_gateway else "Unknown"
                    ),
                    status="online"
                )

            return list(devices.values())