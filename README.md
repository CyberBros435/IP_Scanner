<div align="center">

```
 :: ::::::   .::  ::::::::           ::
 :: ::  ::  ..::..   ::              ::
 :: ::::::    ::     ::   OOO   OOO  ::
 :: ::    \/  ::     ::  (   ) (   ) ::...
```

# 🔍 IPv4 Hack — IP Scanner & Network Toolkit

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey?style=flat-square&logo=windows)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Maintained](https://img.shields.io/badge/Maintained-Yes-brightgreen?style=flat-square)]()
[![Author](https://img.shields.io/badge/Author-Mudasir%20Zia-purple?style=flat-square)](https://github.com/CyberBros435)

> **A powerful, terminal-based IPv4 scanner and network utility tool built in Python.**  
> Designed for network analysis, diagnostics, and learning — with a sleek CLI interface.

</div>

---

## 📌 Table of Contents

- [About](#-about)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Requirements](#-requirements)
- [Quick Install (One Command)](#-quick-install-one-command)
- [Step-by-Step Installation](#-step-by-step-installation)
- [Usage](#-usage)
- [Menu Options](#-menu-options)
- [Project Structure](#-project-structure)
- [Author](#-author)
- [Disclaimer](#-disclaimer)

---

## 🧠 About

**IPv4 Hack** is a Python-based command-line network toolkit that lets you retrieve your local IPv4 address, ping remote hosts, trace network routes, inspect interface configurations, and resolve hostnames to IP addresses — all from a clean, colorful terminal interface.

Built for **cybersecurity learners, network engineers, and CTF enthusiasts** who want quick access to essential networking commands without navigating multiple tools.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🌐 **Get Your IPv4** | Instantly retrieve your machine's local IPv4 address |
| 📡 **Ping Scanner** | Ping any target IP with custom packet settings |
| 🗺️ **Traceroute** | Trace the network path to any IPv4 address |
| 🖧 **IP Config** | View full or brief network interface configuration |
| 🔎 **Hostname → IPv4** | Resolve any hostname to its IPv4 address via DNS (`nslookup`) |
| 🎨 **Colorized CLI** | Beautiful, color-coded terminal output using `colorama` |

---

## 📸 Screenshots

> Terminal preview of the main menu and scan interface:

```
[ 1 ] Get Your IPv4
[ 2 ] Scan IPv4
[ 3 ] Hostname to IPv4
[ 4 ] Exit

    [ + ] Select Option :
```

---

## ⚙️ Requirements

- **OS:** Windows (uses `ping`, `tracert`, `ipconfig`, `nslookup`)
- **Python:** 3.7 or higher
- **Dependencies:**
  - [`colorama`](https://pypi.org/project/colorama/) — terminal color support

---

## ⚡ Quick Install (One Command)

Clone the repository and install all dependencies in a single command:

```bash
git clone https://github.com/CyberBros435/IP_Scanner.git && cd IP_Scanner && pip install -r requirements.txt
```

Then run it:

```bash
python main.py
```

---

## 🛠️ Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone https://github.com/CyberBros435/IP_Scanner.git
```

### 2. Navigate into the Project Directory

```bash
cd IP_Scanner
```

### 3. (Optional) Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install colorama
```

### 5. Run the Tool

```bash
python main.py
```

---

## 🚀 Usage

Once launched, you'll see the main menu:

```
[ 1 ] Get Your IPv4
[ 2 ] Scan IPv4
[ 3 ] Hostname to IPv4
[ 4 ] Exit
```

Type the number of the option you want and press `Enter`.

### Example — Ping a Host

```
[ 2 ] Scan IPv4
  → [ 1 ] ping
  → [ * ] Target IPv4: 8.8.8.8
```

This will execute:

```bash
ping -a -n 5 -l 128 -f -v 100 8.8.8.8
```

### Example — Resolve a Hostname

```
[ 3 ] Hostname to IPv4
  → [ + ] Enter Your Hostname: google.com
```

This will execute:

```bash
nslookup google.com
```

---

## 📂 Menu Options

### Option 1 — Get Your IPv4
Retrieves your machine's **local hostname** and resolves it to an **IPv4 address** using Python's `socket` library. No internet required.

### Option 2 — Scan IPv4
Opens a sub-menu with the following network tools:

| Sub-option | Command Used | Description |
|---|---|---|
| `ping` | `ping -a -n 5 -l 128 -f -v 100 <IP>` | Sends 5 ICMP packets to target |
| `tracert` | `tracert -j -w -4 <IP>` | Traces route to target |
| `ipconfig` | `ipconfig` / `ipconfig /all` | Shows network interface info |
| `exit` | — | Returns to main menu |

### Option 3 — Hostname to IPv4
Uses `nslookup` to resolve any domain name or hostname to its IPv4 address. Requires internet/Wi-Fi to be active.

### Option 4 — Exit
Gracefully exits the program.

---

## 📁 Project Structure

```
IP_Scanner/
│
├── main.py               # Main entry point
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

---

## 👤 Author

**Mudasir Zia**  
🔗 GitHub: [@CyberBros435](https://github.com/CyberBros435)  
📦 Repository: [CyberBros435/IP_Scanner](https://github.com/CyberBros435/IP_Scanner)

---

## ⚠️ Disclaimer

> This tool is intended **for educational and authorized network diagnostic purposes only.**  
> The author is **not responsible** for any misuse of this software.  
> Always ensure you have **permission** before scanning or probing any network or IP address you do not own.  
> **Do not use this tool on systems or networks without explicit authorization.**

---

<div align="center">

Made with ❤️ by [Mudasir Zia](https://github.com/CyberBros435) · ⭐ Star this repo if you found it useful!

</div>
