#!/usr/bin/env python3
import os
import sys
import shutil
import socket
import platform
import subprocess
from colorama import Fore, Style, init

init(autoreset=True)

SYSTEM = platform.system().lower()  # 'windows', 'linux', 'darwin'

# ─── Cross-platform command helpers ───────────────────────────────────────────

def cmd_exists(name):
    return shutil.which(name) is not None

def run(command: list):
    """Run a command and stream output to terminal."""
    try:
        subprocess.run(command, check=False)
    except FileNotFoundError:
        print(f"{Fore.RED}  [!] Command not found: {command[0]}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}  [!] Error: {e}{Style.RESET_ALL}")

def validate_ip_or_host(value):
    """Return 'empty', 'digit-only', 'valid'."""
    if not value.strip():
        return "empty"
    if value.strip().isdigit():
        return "digit-only"
    return "valid"

# ─── Banners ──────────────────────────────────────────────────────────────────

MAIN_BANNER = f"""{Fore.MAGENTA}
    :: ::::::   .::  ::::::::           ::
    :: ::  ::  ..::..   ::              ::
    :: ::::::    ::     ::   OOO   OOO  ::
    :: ::    \\/  ::     ::  (   ) (   ) ::...{Style.RESET_ALL}
"""

CMD_BANNER = f"""{Fore.MAGENTA}
=========================
  ...   ::      ::   ...
.       :: \\  / ::   .  .
.       ::  \\/  ::   .  .
  ...   ::      ::   ...
========================={Style.RESET_ALL}
"""

SCAN_BANNER = f"""{Fore.GREEN}
    ::::::   :::::  SCAN IPv4 OPTIONS
    ::      ::
    ::::::  ::
        ::  ::
    ::::::   :::::{Style.RESET_ALL}
"""

HOST_BANNER = f"""{Fore.MAGENTA}
    HOST → IPv4 RESOLVER
    ─────────────────────{Style.RESET_ALL}
"""

# ─── Main Class ───────────────────────────────────────────────────────────────

class IPv4Hack:
    def __init__(self):
        print(MAIN_BANNER)
        print(f"{Fore.CYAN}  Platform: {platform.system()} {platform.release()}{Style.RESET_ALL}\n")
        self.choose = None
        self.choosescan = None

    # ── Menu ──────────────────────────────────────────────────────────────────

    def menu(self):
        options = ["Get Your IPv4", "Scan IPv4", "Hostname to IPv4", "Exit"]
        print()
        for i, opt in enumerate(options, start=1):
            print(f"  [ {i} ] {Fore.GREEN}{opt}{Style.RESET_ALL}")

    def choose_menu_option(self):
        raw = input(f"\n  [ + ] {Fore.GREEN}Select Option{Style.RESET_ALL}: ").strip()
        if raw.isdigit():
            self.choose = int(raw)
        else:
            print(f"{Fore.RED}  [!] Please enter a number.{Style.RESET_ALL}")
            self.choose = None

    # ── Option 1: Get local IPv4 ───────────────────────────────────────────────

    def getipv4(self):
        try:
            # Connects to external address without sending data — reliable way
            # to get the outbound interface IP on all platforms
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.connect(("8.8.8.8", 80))
                ip = s.getsockname()[0]
            return ip
        except Exception:
            # Fallback
            return socket.gethostbyname(socket.gethostname())

    # ── Option 2: Scan submenu ────────────────────────────────────────────────

    def scan_options(self):
        print(SCAN_BANNER)
        options = ["Ping", "Traceroute", "Network Info (ipconfig/ifconfig)", "Exit"]
        for i, opt in enumerate(options, start=1):
            print(f"  [ {i} ] {Fore.GREEN}{opt}{Style.RESET_ALL}")

    def choose_scan_option(self):
        raw = input(f"\n  {Fore.GREEN}[ + ] Enter Option{Style.RESET_ALL}: ").strip()
        if raw.isdigit():
            self.choosescan = int(raw)
        else:
            print(f"{Fore.RED}  [!] Please enter a number.{Style.RESET_ALL}")
            self.choosescan = None

    def ping(self):
        target = input(f"\n  {Fore.GREEN}[ * ] Target IP or hostname{Style.RESET_ALL}: ").strip()
        if not target:
            print(f"{Fore.RED}  [!] No target entered.{Style.RESET_ALL}")
            return

        if SYSTEM == "windows":
            run(["ping", "-n", "5", "-l", "128", target])
        else:
            # Linux: -c count, macOS also supports -c
            run(["ping", "-c", "5", target])

    def traceroute(self):
        target = input(f"\n  {Fore.GREEN}[ * ] Target IP or hostname{Style.RESET_ALL}: ").strip()
        if not target:
            print(f"{Fore.RED}  [!] No target entered.{Style.RESET_ALL}")
            return

        if SYSTEM == "windows":
            run(["tracert", target])
        elif cmd_exists("traceroute"):
            run(["traceroute", target])
        elif cmd_exists("tracepath"):
            run(["tracepath", target])          # common fallback on Linux
        else:
            print(f"{Fore.RED}  [!] No traceroute tool found. Install: sudo apt install traceroute{Style.RESET_ALL}")

    def network_info(self):
        if SYSTEM == "windows":
            options = ["ipconfig /all  (detailed)", "ipconfig  (brief)"]
            for i, opt in enumerate(options, start=1):
                print(f"  {Fore.GREEN}[ {i} ] {opt}{Style.RESET_ALL}")
            raw = input(f"\n  {Fore.GREEN}[ * ] Choice (1/2){Style.RESET_ALL}: ").strip()
            if raw == "1":
                run(["ipconfig", "/all"])
            elif raw == "2":
                run(["ipconfig"])
            else:
                print(f"{Fore.RED}  [!] Invalid choice.{Style.RESET_ALL}")
        else:
            # Linux / macOS
            if cmd_exists("ip"):
                run(["ip", "addr"])             # modern Linux
            elif cmd_exists("ifconfig"):
                run(["ifconfig"])               # macOS / older Linux
            else:
                print(f"{Fore.RED}  [!] No network info tool found.{Style.RESET_ALL}")

    def check_scan_option(self):
        while True:
            self.scan_options()
            self.choose_scan_option()
            if self.choosescan == 1:
                self.ping()
            elif self.choosescan == 2:
                self.traceroute()
            elif self.choosescan == 3:
                self.network_info()
            elif self.choosescan == 4:
                print(f"{Fore.GREEN}  Exiting scan menu...{Style.RESET_ALL}\n")
                break
            else:
                print(f"{Fore.RED}  [!] Invalid option.{Style.RESET_ALL}")

    # ── Option 3: Hostname → IPv4 ─────────────────────────────────────────────

    def host_to_ipv4(self):
        while True:
            print(HOST_BANNER)
            print(f"  {Fore.YELLOW}[ ~ ] Make sure you are connected to the internet!{Style.RESET_ALL}")
            hostname = input(f"\n  {Fore.GREEN}[ + ] Hostname (or 'exit'){Style.RESET_ALL}: ").strip()

            if hostname.lower() == "exit":
                print(f"{Fore.GREEN}  Exiting resolver...{Style.RESET_ALL}\n")
                break
            if not hostname:
                print(f"{Fore.RED}  [!] No hostname entered.{Style.RESET_ALL}")
                continue
            if hostname.replace(".", "").isdigit():
                print(f"{Fore.RED}  [!] That looks like an IP, not a hostname.{Style.RESET_ALL}")
                continue

            try:
                ip = socket.gethostbyname(hostname)
                print(f"\n  {Fore.GREEN}[ ✓ ] {hostname} → {ip}{Style.RESET_ALL}\n")
            except socket.gaierror:
                print(f"{Fore.RED}  [!] Could not resolve: {hostname}{Style.RESET_ALL}")

    # ── Main loop ─────────────────────────────────────────────────────────────

    def run(self):
        self.menu()
        self.choose_menu_option()

        while True:
            try:
                if self.choose == 1:
                    ip = self.getipv4()
                    print(f"\n  {Fore.GREEN}[ * ] Your IPv4: {ip}{Style.RESET_ALL}\n")
                    self.menu()
                    self.choose_menu_option()

                elif self.choose == 2:
                    self.check_scan_option()
                    self.menu()
                    self.choose_menu_option()

                elif self.choose == 3:
                    self.host_to_ipv4()
                    self.menu()
                    self.choose_menu_option()

                elif self.choose == 4:
                    print(f"{Fore.GREEN}  Goodbye!{Style.RESET_ALL}")
                    break

                elif self.choose is None:
                    self.menu()
                    self.choose_menu_option()

                else:
                    print(f"{Fore.RED}  [!] Invalid option.{Style.RESET_ALL}")
                    self.menu()
                    self.choose_menu_option()

            except KeyboardInterrupt:
                print(f"\n{Fore.GREEN}  Interrupted. Goodbye!{Style.RESET_ALL}")
                sys.exit(0)

# ─── Entry point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = IPv4Hack()
    app.run()
