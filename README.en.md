<div align="center">

<picture>
  <img src="assets/github/hero-banner.svg" width="100%" alt="Oryx-SNI-Spoofer v3.3.3 3D Hero Banner">
</picture>

<br/>

**A one-click Windows network dashboard: Xray + Patterniha SNI spoofing, Psiphon-over-WARP (`Oryx PoW`), plus `Oryx Direct` and `Oryx Tor`.**

[![Download](https://img.shields.io/badge/DOWNLOAD-WINDOWS%20x64-0ea5e9?style=for-the-badge&logo=windows&logoColor=white&labelColor=060d1b)](https://github.com/oryxcloudio/Oryx-SNI-Spoofer/releases/latest)
[![Telegram](https://img.shields.io/badge/TELEGRAM-ORYXPLN-52f3e8?style=for-the-badge&logo=telegram&logoColor=030712&labelColor=060d1b)](https://t.me/Oryxpln)
[![Website](https://img.shields.io/badge/WEBSITE-ORYX%20CLOUD-a855f7?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=060d1b)](https://oryxcloudbot.seamlesss.ir/)
[![Version](https://img.shields.io/badge/VERSION-v3.3.3-6366f1?style=for-the-badge&labelColor=060d1b)](https://github.com/oryxcloudio/Oryx-SNI-Spoofer/releases/tag/v3.3.3)

[![Latest release](https://img.shields.io/github/v/release/oryxcloudio/Oryx-SNI-Spoofer?style=flat-square&label=latest&color=52f3e8&labelColor=0b1629)](https://github.com/oryxcloudio/Oryx-SNI-Spoofer/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/oryxcloudio/Oryx-SNI-Spoofer/total?style=flat-square&color=a855f7&labelColor=0b1629)](https://github.com/oryxcloudio/Oryx-SNI-Spoofer/releases)
[![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11%20x64-38bdf8?style=flat-square&logo=windows&labelColor=0b1629)](#download--quick-start)
[![License](https://img.shields.io/badge/license-GPL--3.0-905ecd?style=flat-square&labelColor=0b1629)](LICENSE)

[فارسی](./README.md) · **English** · [Step-by-step guide](https://oryxcloudbot.seamlesss.ir/) · [Telegram](https://t.me/Oryxpln) · [Support](#support--donate)

<br/>

<img src="assets/github/app-showcase.svg" width="100%" alt="Oryx-SNI-Spoofer 3D Dashboard Preview">

</div>

---

## Table of contents

- [Overview](#overview)
- [Features](#features)
- [Engine 1 — Xray + SNI spoofing](#engine-1--xray--sni-spoofing)
- [Engine 2 — Oryx PoW (Psiphon over WARP)](#engine-2--oryx-pow-psiphon-over-warp)
- [Additional Engines — Oryx Direct & Oryx Tor](#additional-engines--oryx-direct--oryx-tor)
- [Download & quick start](#download--quick-start)
- [Build from source](#build-from-source)
- [FAQ & troubleshooting](#faq--troubleshooting)
- [What's new in 3.3.3](#whats-new-in-333)
- [Support & Donate](#support--donate)
- [Credits](#credits)
- [License](#license)

## Overview

**Oryx-SNI-Spoofer** for Windows wraps complete tunnel engines in one bilingual (Persian/English, RTL/LTR) desktop app:

<div align="center">
  <img src="assets/github/engines-matrix.svg" width="100%" alt="Oryx-SNI-Spoofer 4-Engine 3D Comparison Matrix">
</div>

All engines apply the Windows proxy automatically and restore the previous proxy and network state on disconnect, exit, or after a crash.

## Features

<div align="center">
  <img src="assets/github/features-grid.svg" width="100%" alt="Oryx-SNI-Spoofer 3D Feature Cards">
</div>

<br/>

**Connection & routing**
- Separate, isolated profiles for **MCI / Hamrah Aval**, **IranCell** and **Auto**; changing one never overwrites the other.
- Local `SOCKS`/`HTTP` tunnel, automatic **Windows Proxy** with safe restore.
- Optional system-wide **TUN mode** (`sing-box`) for TCP + UDP, verified with a real YouTube route before reporting "connected"; `ping` stays direct so CMD shows real latency.
- **Mobile Gateway** — share the connection with phones on the same LAN, no proxy/static-IP setup on the phone; live device list.
- **App Bypass** — chosen processes go direct (also translated into `sing-box` rules in TUN mode).
- **Iranian sites direct** (on by default) — Iranian domains/IPs skip the tunnel; toggle in Tuning.
- **Mux off by default** (measured to break SNI/ECH ws routes); can still be enabled in Tuning.

**Finding a working route**
- **Quick-start wizard** — detects your carrier and the line's DPI behaviour, then finds and saves working configs for you.
- **Auto mode with quality pick** — tests the top candidates in parallel and chooses by real page load + throughput, not just ping.
- **SNI Maker** — fetch a public list (Patterniha's by default), live-test every config through the real tunnel, keep the healthy ones; filter by country.
- **SNI Lab / batch tester** and carrier-aware **SNI finder** with per-edge rounds of real tunnel tests.
- **Clean IP finder** — re-tests cached good Cloudflare edges for your carrier, then samples ranges with a real TLS ClientHello.
- **ECH keys** — fetches and caches ECH configs from several resolvers in parallel (faster than per-dial lookup).
- **Gene Lab import** — import `strategies.json` into the pattern settings, with a learning multi-gene pool.

**UI & diagnostics**
- Public IP card with flag, ISP/ASN, city and time zone (fast multi-source lookup with cache).
- Active Route card (config, country, edge IP, fake SNI, Spoof/ECH), live download/upload/latency.
- Readable, grouped **Live Logs** with summary header and connect summary.
- Simple and pro **Tuning** dialogs (route, SNI, DNS, timeouts, fallback, pattern core).
- Engine switch guard (asks before disconnecting), one-time coach marks, GitHub Releases update checker.
- Safe one-time data reset — old data is *moved* (never deleted) to a backup directory inside `%APPDATA%`.

## Engine 1 — Xray + SNI spoofing

Xray routes traffic through the Patterniha core, which disguises the TLS handshake with a fake SNI toward a clean Cloudflare edge.

<div align="center">
  <img src="assets/github/engine1-home.svg" width="100%" alt="Engine 1 Xray + SNI Spoofing 3D Home">
  <br><sub><b>Engine 1 — Xray + SNI Spoofing Control</b></sub>
</div>

<br/>

<table>
<tr>
<td width="50%" valign="top" align="center"><img src="assets/github/engine1-sni-maker.svg" width="100%" alt="3D SNI Config Maker"><br><sub><b>SNI Config Maker</b></sub></td>
<td width="50%" valign="top" align="center"><img src="assets/github/engine1-sni-lab.svg" width="100%" alt="3D SNI Lab & Clean IP"><br><sub><b>SNI Lab &amp; Clean IP Scanner</b></sub></td>
</tr>
<tr>
<td width="50%" valign="top" align="center"><img src="assets/github/engine1-tuning.svg" width="100%" alt="3D Tuning"><br><sub><b>Simple &amp; Pro Tuning</b></sub></td>
<td width="50%" valign="top" align="center"><img src="assets/github/engine1-wizard.svg" width="100%" alt="3D Quick-Start Wizard"><br><sub><b>Quick-Start Smart Wizard</b></sub></td>
</tr>
</table>

## Engine 2 — Oryx PoW (Psiphon over WARP)

No configs needed: `aether` raises a WARP leg (MASQUE / WireGuard ladder with clean-IP scanning) and `Psiphon` runs through it. Pick an exit country or leave it on Auto.

<div align="center">
  <img src="assets/github/engine2-home.svg" width="100%" alt="Engine 2 Oryx PoW 3D Home">
  <br><sub><b>Engine 2 — Oryx PoW (Psiphon over WARP)</b></sub>
</div>

<br/>

<table>
<tr>
<td width="50%" valign="top" align="center"><img src="assets/github/engine2-settings.svg" width="100%" alt="3D PoW Settings"><br><sub><b>PoW Engine Settings</b></sub></td>
<td width="50%" valign="top" align="center"><img src="assets/github/engine2-country.svg" width="100%" alt="3D Exit Country Picker"><br><sub><b>Exit Country Selector (48 Regions)</b></sub></td>
</tr>
</table>

Options include Psiphon-over-WARP (default), HTTP/2 fragment, parallel MASQUE sessions, low-RTT IP pick and direct-Psiphon-first.

## Additional Engines — Oryx Direct & Oryx Tor

<div align="center">
  <img src="assets/github/engines-direct-tor.svg" width="100%" alt="Oryx Direct and Oryx Tor 3D Showcase">
</div>

<br/>

- **Oryx Direct:** WireGuard over HTTP/2 or direct TLS with built-in **DNS Lab** and direct site routing.
- **Oryx Tor:** Autopilot Tor connectivity supporting **WebTunnel**, **Snowflake**, **obfs4**, and automatic OOB bridge fetching.

## Download & quick start

<div align="center">
  <img src="assets/github/routing-pipeline.svg" width="100%" alt="3D Optical Fiber SNI Spoofing Pipeline">
</div>

<br/>

Download the package that matches your preference from **[Releases](https://github.com/oryxcloudio/Oryx-SNI-Spoofer/releases/latest)**:

| Release File | Best For |
|---|---|
| **`Oryx-SNI-Spoofer-Update-3.3.3.exe`** | **Graphical Installer & Updater (Recommended)** — Offline bilingual setup |
| `Oryx-SNI-Spoofer-Windows-Setup.msi` | Standard Windows Installer package |
| `Oryx-SNI-Spoofer-Windows-Portable.zip` | Portable build (no installation required) |

1. Download `Oryx-SNI-Spoofer-Update-3.3.3.exe`, `Oryx-SNI-Spoofer-Windows-Setup.msi`, or `Oryx-SNI-Spoofer-Windows-Portable.zip` from **[Releases](https://github.com/oryxcloudio/Oryx-SNI-Spoofer/releases/latest)** and verify it with `SHA256SUMS.txt`.
2. Run the graphical installer / MSI, or extract the complete Portable ZIP into its own folder.
3. Run `Oryx-SNI-Spoofer.exe` and accept the Windows Administrator prompt (admin is needed for the spoofing driver, TUN and gateway).
4. Follow the quick-start wizard, then press **Connect**.

No Python install is required. Full illustrated guide: **[oryxcloudbot.seamlesss.ir](https://oryxcloudbot.seamlesss.ir/)**.

## Build from source

**Requirements:** Windows 10/11 x64 · Python 3.11/3.12 · Git · Go 1.26+ · Rust 1.88+ (`cargo`) · Visual Studio Build Tools with MSVC and the Windows SDK · CMake, NASM and LLVM/libclang. Run the commands below from an x64 Developer PowerShell.

```powershell
git clone https://github.com/oryxcloudio/Oryx-SNI-Spoofer.git
cd Oryx-SNI-Spoofer
powershell -ExecutionPolicy Bypass -File .uild.ps1
# -> dist\Oryx-SNI-Spoofer\Oryx-SNI-Spoofer.exe
```

`build.ps1` installs `requirements.txt`, runs `install-engine.ps1`, then PyInstaller. `install-engine.ps1` fills `bin\` idempotently:

| File | Source |
|---|---|
| `xray.exe`, `geoip.dat`, `geosite.dat` | Xray-core `26.3.27` release, SHA-256 pinned |
| `sing-box.exe`, `libcronet.dll` | sing-box `1.13.14` release, SHA-256 pinned |
| `uac-psiphon.exe` | `go build` of `pow_helper/` (Psiphon tunnel-core, pinned by `go.sum`) |
| `aether.exe` | Native Windows build from the pinned PoW snapshot in `core/aether` and `core/quiche`, including H3 and Windows trust-store support |
| `uac-direct.exe`, `uac-direct-xray.exe`, `uac-direct-mask.exe` | Native build from `core/direct` and checksum-verified Xray and ByeDPI downloads |
| `uac-pow-guard.exe`, `uac-direct-guard.exe` | MSVC build of the Windows Filtering Platform helper in `tools/pow-guard.c` |

Run from source without packaging: `python -m pip install -r requirements.txt`, `.\install-engine.ps1`, `python main.py`.

To package a release, install WiX Toolset 6.0.2 with `dotnet tool install --global wix --version 6.0.2` and run `.
elease.ps1`. All Windows x64 packages (`Oryx-SNI-Spoofer-Update-3.3.3.exe`, MSI, Portable) and their SHA-256 hashes are written to `github_release`. Both distributions keep settings in `%APPDATA%\Oryx-SNI-Spoofer`.

## FAQ & troubleshooting

<details><summary><b>It doesn't connect on Engine 1.</b></summary>

Run the quick-start wizard again, select your carrier manually, and try **Auto**. Use SNI Maker or Clean IP to refresh routes. If configs keep dying, try Engine 2 (`Oryx PoW`), `Oryx Direct`, or `Oryx Tor`.
</details>

<details><summary><b>Which proxy mode should I use?</b></summary>

`Windows Proxy` covers browsers and most apps. Use `TUN` for games and apps that ignore the system proxy.
</details>

<details><summary><b>Ping in CMD shows my real latency — is the tunnel off?</b></summary>

No. ICMP can't travel over SOCKS/VLESS/Trojan, so `ping` is routed direct on purpose.
</details>

<details><summary><b>My old settings disappeared after a reset.</b></summary>

Nothing is deleted — old data is safely moved to a backup folder inside `%APPDATA%`.
</details>

<details><summary><b>The internet is broken after a crash.</b></summary>

Start the app once and exit: it restores the saved Windows proxy and gateway state automatically.
</details>

## What's new in 3.3.3

- Full **Oryx-SNI-Spoofer v3.3.3** rebrand, new glassmorphic icon, bilingual offline installer (`Oryx-SNI-Spoofer-Update-3.3.3.exe`), and verified GitHub Releases auto-updater.
- Four integrated engines: **Xray + Patterniha SNI**, **Oryx PoW** (Psiphon over WARP), **Oryx Direct**, and **Oryx Tor**.
- Automatic WARP key fetch via OOB lane (`keyfetch-net` / SChannel) for networks like AS48944; TUN guard and proxy port reserve.
- Quick-start wizard, coach marks, and Auto mode quality picking (real page load + throughput).
- Iranian sites direct by default, Mux off by default, faster multi-source public IP lookup.
- Clean IP finder, ECH key cache, SNI finder, and Gene Lab import.
- Built-in **Support / Donate** dialog and direct links to Source Code, Telegram, and Official Website.

## Support & Donate

<div align="center">
  <img src="assets/github/support-banner.svg" width="100%" alt="Support Oryx-SNI-Spoofer">
</div>

<br/>

Support free, open-source development of **Oryx-SNI-Spoofer**:

| Network | Wallet Address |
|---|---|
| **TRX (TRON / TRC20)** | `TRHTMgUp35azwYKB3HUfYSpUUWUZMeutgf` |
| **TON (GRAM)** | `UQA-cwhNE5ErWmnctjCF0ktdtZMM1PmK5m4v8fehWAkmgjkR` |

- **Telegram Channel:** [t.me/Oryxpln](https://t.me/Oryxpln)
- **Official Website:** [oryxcloudbot.seamlesss.ir](https://oryxcloudbot.seamlesss.ir/)
- **Source Code:** [github.com/oryxcloudio/Oryx-SNI-Spoofer](https://github.com/oryxcloudio/Oryx-SNI-Spoofer)

## Credits

- Special thanks to the **Patterniha** group for inventing and introducing this SNI-spoofing method. Upstream source and its GPL-3.0 license: `third_party/patterniha_sni_spoofing/`.
- [**Xray-core**](https://github.com/XTLS/Xray-core) — tunnel core.
- [**sing-box**](https://github.com/SagerNet/sing-box) `v1.13.14` by SagerNet — optional TUN mode; license shipped as `bin/sing-box-LICENSE`.
- [**Psiphon tunnel-core**](https://github.com/Psiphon-Labs/psiphon-tunnel-core) — inner hop of Engine 2 (`pow_helper/`).
- **aether** — WARP/MASQUE client, licensed AGPL-3.0-only.

## License

Released under the **GNU General Public License v3.0** — see [LICENSE](LICENSE) and [NOTICE](NOTICE). You may use, study and modify the software; distributed modified versions must stay GPL-3.0 and provide source. Do not remove Patterniha credits from this project or derivative distributions.

<div align="center"><sub>Copyright © 2026 oryxcloudio • Oryx-SNI-Spoofer</sub></div>
