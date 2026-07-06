import socket
from concurrent.futures import ThreadPoolExecutor,as_completed
print("Using NEW scanner.py")

SERVICES = {
    20: "FTP-DATA",
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    67: "DHCP",
    68: "DHCP",
    80: "HTTP",
    110: "POP3",
    123: "NTP",
    143: "IMAP",
    161: "SNMP",
    443: "HTTPS",
    3306: "MYSQL",
    3389: "RDP",
    5432: "POSTGRESQL"
}

RISK_LEVEL = {
    20: " Medium",
    21: " Medium",
    22: " Medium",
    23: " High",
    25: " High",
    53: " Medium",
    67: " Low",
    68: " Low",
    80: " Low",
    110: " Medium",
    123: " Low",
    143: " Medium",
    161: " Medium",
    443: " Low",
    3306: " High",
    3389: " High",
    5432: " Medium"
}


def grab_banner(target, port):

    try:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        sock.connect((target, port))

        if port == 80:
            sock.send(
                b"HEAD / HTTP/1.0\r\n\r\n"
            )

        banner = sock.recv(
            1024
        ).decode(
            errors="ignore"
        ).strip()

        sock.close()

        if banner:

            banner = banner.split("\n")[0]

            return banner[:40]

    except OSError:
        pass

    return "N/A"


def scan_single_port(target, port):

    try:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(0.5)

        result = sock.connect_ex(
            (target, port)
        )

        sock.close()

        if result == 0:

            service = SERVICES.get(
                port,
                "Unknown"
            )

            banner = grab_banner(
                target,
                port
            )

            risk = RISK_LEVEL.get(
                port,
                "Unknown"
            )

            return (
                port,
                service,
                banner,
                risk
            )

    except OSError:
        pass

    return None


def scan_ports(
    target,
    start_port,
    end_port,
    progress_callback=None
):

    ip = socket.gethostbyname(
        target
    )

    open_ports = []
    total_ports = end_port - start_port + 1
    completed_ports = 0

    with ThreadPoolExecutor(
    max_workers=100
) as executor:

     futures = {
        executor.submit(
            scan_single_port,
            target,
            port
        ): port
        for port in range(
            start_port,
            end_port + 1
        )
    }

    for future in as_completed(futures):

        completed_ports += 1

        if progress_callback:

            progress_callback(
                completed_ports / total_ports
            )

        result = future.result()

        if result:

            open_ports.append(result)

    return ip, sorted(open_ports)