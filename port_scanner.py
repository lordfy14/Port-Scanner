#!/usr/bin/env python3

import argparse
import concurrent.futures
import json
import socket
import sys
import time
from dataclasses import asdict, dataclass
from typing import Optional

from colorama import Fore, Style, init

init(autoreset=True)


@dataclass
class ScanResult:
    port: int
    state: str
    service: str = "unknown"
    banner: Optional[str] = None


def parse_ports(spec: str) -> list[int]:
    ports = set()

    for part in spec.split(","):
        part = part.strip()

        if not part:
            continue

        if "-" in part:
            start, end = map(int, part.split("-", 1))

            if start > end:
                start, end = end, start

            ports.update(range(start, end + 1))

        else:
            ports.add(int(part))

    if not ports:
        raise ValueError("Nenhuma porta informada.")

    invalid = [
        p for p in ports
        if not 1 <= p <= 65535
    ]

    if invalid:
        raise ValueError(
            f"Porta inválida: {invalid[0]}. "
            "Use valores entre 1 e 65535."
        )

    return sorted(ports)


def resolve_target(target: str) -> str:
    try:
        return socket.gethostbyname(target)

    except socket.gaierror:
        raise ValueError(
            f"Não foi possível resolver o alvo: {target}"
        )


def identify_service(port: int) -> str:
    try:
        return socket.getservbyport(
            port,
            "tcp"
        )

    except OSError:
        return "unknown"


def grab_banner(
    sock: socket.socket,
    timeout: float
):
    try:
        sock.settimeout(
            min(timeout, 1.0)
        )

        sock.sendall(b"\r\n")

        data = sock.recv(512)

        if data:
            return data.decode(
                "utf-8",
                errors="replace"
            ).strip()

    except (
        socket.timeout,
        OSError
    ):
        pass

    return None


def scan_port(
    ip: str,
    port: int,
    timeout: float,
    banner: bool
) -> ScanResult:

    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    sock.settimeout(timeout)

    try:

        result = sock.connect_ex(
            (ip, port)
        )

        if result != 0:
            return ScanResult(
                port=port,
                state="closed"
            )

        detected_banner = None

        if banner:
            detected_banner = grab_banner(
                sock,
                timeout
            )

        return ScanResult(
            port=port,
            state="open",
            service=identify_service(port),
            banner=detected_banner
        )

    except socket.timeout:

        return ScanResult(
            port=port,
            state="filtered"
        )

    except OSError:

        return ScanResult(
            port=port,
            state="filtered"
        )

    finally:
        sock.close()


def print_results(results):

    print()

    print(
        f"{Fore.CYAN}"
        "┌──────────┬────────────┬──────────────────┐"
        f"{Style.RESET_ALL}"
    )

    print(
        f"{Fore.CYAN}"
        f"│ {'PORT':<8} │ {'STATE':<10} │ {'SERVICE':<16} │"
        f"{Style.RESET_ALL}"
    )

    print(
        f"{Fore.CYAN}"
        "├──────────┼────────────┼──────────────────┤"
        f"{Style.RESET_ALL}"
    )

    open_ports = 0

    for result in results:

        if result.state == "open":

            open_ports += 1

            print(
                f"│ "
                f"{Fore.GREEN}{result.port:<8}"
                f"{Style.RESET_ALL} │ "
                f"{Fore.GREEN}{'OPEN':<10}"
                f"{Style.RESET_ALL} │ "
                f"{result.service:<16} │"
            )

            if result.banner:

                banner = (
                    result.banner
                    .replace("\n", " ")
                    .replace("\r", " ")
                )

                print(
                    f"│          │            │ "
                    f"{banner[:16]:<16} │"
                )

    print(
        f"{Fore.CYAN}"
        "└──────────┴────────────┴──────────────────┘"
        f"{Style.RESET_ALL}"
    )

    print()

    print(
        f"{Fore.GREEN}"
        f"[+] Open ports: {open_ports}"
        f"{Style.RESET_ALL}"
    )


def main():

    parser = argparse.ArgumentParser(
        description="TCP Port Scanner"
    )

    parser.add_argument(
        "target",
        help="IP ou hostname do alvo"
    )

    parser.add_argument(
        "-p",
        "--ports",
        default="1-1024",
        help=(
            "Portas. Exemplos: "
            "80 | 22,80,443 | 1-1024"
        )
    )

    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=0.5,
        help="Timeout em segundos"
    )

    parser.add_argument(
        "-w",
        "--workers",
        type=int,
        default=100,
        help="Número de conexões simultâneas"
    )

    parser.add_argument(
        "-b",
        "--banner",
        action="store_true",
        help="Tentar capturar banner"
    )

    parser.add_argument(
        "-o",
        "--output",
        help="Salvar resultado em JSON"
    )

    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error(
            "--timeout deve ser maior que 0"
        )

    if not 1 <= args.workers <= 500:
        parser.error(
            "--workers deve estar entre 1 e 500"
        )

    try:

        ports = parse_ports(
            args.ports
        )

        ip = resolve_target(
            args.target
        )

    except ValueError as error:

        print(
            f"{Fore.RED}[!] {error}"
            f"{Style.RESET_ALL}",
            file=sys.stderr
        )

        return 1

    print(
        f"{Fore.CYAN}"
        "============================================="
        f"{Style.RESET_ALL}"
    )

    print(
        f"{Fore.CYAN}"
        "             PYTHON PORT SCANNER"
        f"{Style.RESET_ALL}"
    )

    print(
        f"{Fore.CYAN}"
        "============================================="
        f"{Style.RESET_ALL}"
    )

    print()

    print(
        f"Alvo       : {args.target}"
    )

    print(
        f"IP         : {ip}"
    )

    print(
        f"Portas     : {len(ports)}"
    )

    print(
        f"Workers    : {args.workers}"
    )

    print(
        f"Timeout    : {args.timeout}s"
    )

    print()

    print(
        f"{Fore.YELLOW}"
        "Iniciando scan..."
        f"{Style.RESET_ALL}"
    )

    start = time.perf_counter()

    results = []

    try:

        with concurrent.futures.ThreadPoolExecutor(
            max_workers=args.workers
        ) as executor:

            futures = [
                executor.submit(
                    scan_port,
                    ip,
                    port,
                    args.timeout,
                    args.banner
                )
                for port in ports
            ]

            for future in concurrent.futures.as_completed(
                futures
            ):

                results.append(
                    future.result()
                )

    except KeyboardInterrupt:

        print(
            f"\n{Fore.RED}"
            "[!] Scan interrompido."
            f"{Style.RESET_ALL}"
        )

        return 130

    results.sort(
        key=lambda result: result.port
    )

    elapsed = (
        time.perf_counter()
        - start
    )

    print_results(
        results
    )

    print()

    print(
        f"{Fore.CYAN}"
        f"Scan concluído em "
        f"{elapsed:.2f} segundos."
        f"{Style.RESET_ALL}"
    )

    if args.output:

        data = {
            "target": args.target,
            "ip": ip,
            "elapsed_seconds": round(
                elapsed,
                3
            ),
            "results": [
                asdict(result)
                for result in results
            ]
        }

        with open(
            args.output,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(
            f"{Fore.GREEN}"
            f"Resultado salvo em: "
            f"{args.output}"
            f"{Style.RESET_ALL}"
        )


if __name__ == "__main__":
    sys.exit(main())
