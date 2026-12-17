"""Politica de localidad para SIGIA Local U5."""

import socket
import ipaddress
from pathlib import Path

import psutil


def exigir_red_aislada():

    interfaces = sorted(
        nombre for _, nombre
        in socket.if_nameindex()
    )

    direcciones = psutil.net_if_addrs()

    activas = []
    con_ip_no_loopback = []
    ips_loopback = []

    for nombre in interfaces:

        ruta = Path("/sys/class/net") / nombre

        flags = int(
            (ruta / "flags").read_text().strip(),
            16
        )

        if flags & 1:
            activas.append(nombre)

        ips = [
            a.address
            for a in direcciones.get(nombre, [])
            if a.family in (
                socket.AF_INET,
                socket.AF_INET6
            )
        ]

        if nombre == "lo":
            ips_loopback.extend(ips)

        elif ips:
            con_ip_no_loopback.append(nombre)

    rutas_no_loopback = set()

    rutas4 = Path("/proc/net/route").read_text()

    for linea in rutas4.splitlines()[1:]:

        campos = linea.split()

        if campos and campos[0] != "lo":
            rutas_no_loopback.add(campos[0])

    ruta6 = Path("/proc/net/ipv6_route")

    if ruta6.exists():

        for linea in ruta6.read_text().splitlines():

            campos = linea.split()

            if campos and campos[-1] != "lo":
                rutas_no_loopback.add(campos[-1])

    ips_loopback_validas = (
        bool(ips_loopback)
        and all(
            ipaddress.ip_address(
                ip.split("%")[0]
            ).is_loopback
            for ip in ips_loopback
        )
    )

    if (
        activas != ["lo"]
        or con_ip_no_loopback
        or rutas_no_loopback
        or not ips_loopback_validas
    ):

        raise PermissionError(
            "Politica de localidad incumplida. "
            f"Interfaces activas: {activas}; "
            f"Interfaces con IP no loopback: "
            f"{con_ip_no_loopback}; "
            f"Rutas no loopback: "
            f"{sorted(rutas_no_loopback)}"
        )

    return {
        "politica": "solo_loopback_activa",
        "interfaces_detectadas": interfaces,
        "interfaces_activas": activas,
        "ips_loopback": ips_loopback,
        "interfaces_con_ip_no_loopback":
            con_ip_no_loopback,
        "rutas_no_loopback":
            sorted(rutas_no_loopback),
        "permitido": True
    }
