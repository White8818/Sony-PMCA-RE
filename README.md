# 索尼 PMCA 助手 (Sony PMCA Helper)

**English** | [简体中文](README.zh-CN.md)

<p align="center"><img src="icon.png" width="128" alt="App icon"></p>

A macOS fork of [Sony-PMCA-RE](https://github.com/ma1co/Sony-PMCA-RE) — a desktop GUI for talking to Sony cameras over USB: install PlayMemories Camera Apps, tweak hidden camera settings, update firmware, and read camera information.

## What's different in this fork (v0.22)

- **macOS 15 (Sequoia) crash fixed** — the original v0.18 bundle crashed at launch (`TkpInit` → `Tcl_Panic` → `SIGABRT`) because it loaded the legacy system Tk 8.5.9. This fork is rebuilt with Python 3.14 + Tk 9.0 on macOS 15.
- **Full Simplified Chinese localization** — tabs, buttons, tweaks list, file dialogs and log messages are translated.
- **New name and icon** — the app is named「索尼 PMCA 助手」, with a custom camera + USB-C transfer icon.
- **Extra app-list entries (v0.20)** — `extra-apps.yaml` ships inside the app and is merged into the online list, overriding same-package entries from the upstream list. It adds **Recipe Lab** (`com.voxivoid.recipelab`), and points the three localized apps to their `White8818` forks: **HDMI 监视器** (`com.github.dired.pmcahdmicam`), **解锁设置** (`com.github.ma1co.openmemories.tweak`) and, since v0.24, **对焦包围** (`com.obsidium.focusbracket`), all pinned to stable `v*` releases so test builds are skipped.
- **App-list cleanup (v0.21)** — the original **PMCADemo** demo app (`com.github.ma1co.pmcademo.app`) is removed from the list via `config.excludedAppPackages`; Chinese GitHub release names are now decoded as UTF-8 instead of being garbled by latin1.
- **Chinese suffix in the app list (v0.22)** — apps with English names are shown as `Name（中文名）`, e.g. `OpenMemories: Tweak（设置增强）`, via `config.appChineseNames`; names that are already Chinese (`HDMI 监视器`) are left unchanged.
- **Bundled libusb 1.0.27** — no need to install libusb separately for MTP / app installation / tweak mode.
- **macOS USB access fixed (v0.20)** — opening the camera called `detach_kernel_driver()`, which libusb's darwin backend now implements and fails with `LIBUSB_ERROR_ACCESS` (`[Errno 13] Access denied`), aborting every "Camera info" / install attempt. Detaching is now skipped on macOS (there is no kernel driver to detach there), so camera info and app installation work again.
- **Single-process packaging (v0.20)** — earlier builds used PyInstaller *onefile*, which unpacked ~350 files into a temp folder on every launch and ran a bootloader parent plus a GUI child process. That made the Dock icon flash twice and the window appear a second late. The app is now built in *onedir* mode: one process, no temp unpacking, instant window, and no leftover `_MEIxxxx` folders in `/var/folders`.
- **Both blockers in app installation fixed (v0.20)** — GitHub's anonymous API quota produced `HTTP Error 403`; it is now reported in plain language, and a token can raise the limit from 60 to 5000 requests per hour. Separately, frozen builds aborted the TLS upload because tlslite read the source context as `None` (`Communication error 201: SSL error`). Installing an APK now completes end to end.
- **Ready-to-use DMG** — includes an `Applications` shortcut for drag-and-drop installation.

Prebuilt DMG: [Sony-PMCA-Helper-v0.22.dmg](https://github.com/White8818/Sony-PMCA-RE/releases/download/v0.22/Sony-PMCA-Helper-v0.22.dmg) (all builds: [Releases](https://github.com/White8818/Sony-PMCA-RE/releases)).

> The current prebuilt app is **x86_64 only** (Intel Macs). On Apple Silicon it runs under Rosetta 2 after installing it (`softwareupdate --install-rosetta --agree-to-license`). A native arm64 build can be produced by rebuilding on an Apple Silicon Mac.

## Download & install (macOS)

1. Download [Sony-PMCA-Helper-v0.22.dmg](https://github.com/White8818/Sony-PMCA-RE/releases/download/v0.22/Sony-PMCA-Helper-v0.22.dmg) (~20 MB, x86_64) — or pick it from [Releases](https://github.com/White8818/Sony-PMCA-RE/releases).
2. Open the DMG and drag `索尼 PMCA 助手.app` into `Applications`.
3. If Gatekeeper blocks the first launch, right-click → **Open**, or run:

   ```bash
   xattr -dr com.apple.quarantine "/Applications/索尼 PMCA 助手.app"
   ```

4. Connect a Sony camera via USB and choose the matching mode:
   - **Camera info** — read model, product code, serial number, firmware version, lens and GPS info.
   - **Install app** — install a PMCA app from the online app list or a local APK (camera in app-install / MTP mode).
   - **Tweaks** — remove the 30-minute video recording limit, unlock all menu languages, enable PAL/NTSC selector, enable USB app installer (updater mode / service mode).
   - **Update firmware** — run the firmware updater flow.

## Build from source (macOS)

Requirements: Python 3.11+ with Tk 8.6/9.x (the system `/usr/bin/python3` has no tkinter — use a python.org or standalone build), plus a matching-architecture `libusb-1.0.0.dylib`.

```bash
# run from the repository root
pip install -r requirements.txt

PMCA_VERSION=0.22 \
PMCA_APP_NAME="索尼 PMCA 助手" \
PMCA_DMG_NAME="索尼 PMCA 助手-v0.22" \
PMCA_LIBUSB=/path/to/libusb-1.0.0.dylib \
python -OO -m PyInstaller --noconfirm --clean pmca-gui.spec
```

The DMG is written to the PyInstaller `dist/` directory.

## Changes in source

| File | Change |
| --- | --- |
| `build.spec` | Switch to onedir (`COLLECT` + `BUNDLE`); drop `pickle` from excludes; add `PMCA_VERSION` / `PMCA_APP_NAME` / `PMCA_DMG_NAME` / `PMCA_LIBUSB` support; set bundle name, icon, bundle identifier; stage DMG with an `Applications` symlink |
| `pmca-gui.py` | Chinese UI, new window title |
| `pmca/commands/usb.py` | Chinese log / status messages |
| `pmca/platform/tweaks.py`, `pmca/platform/__init__.py` | Chinese tweak names and status strings |
| `pmca/usb/driver/generic/libusb.py` | Skip `detach_kernel_driver()` on macOS (fixes `Access denied`); prefer the bundled `libusb-1.0.0.dylib` in frozen builds |
| `pmca/commands/usb.py` | Clearer wording for the missing Sony kext (MSC-only) message |
| `extra-apps.yaml`, `config.py`, `pmca/commands/usb.py` | Bundled extra app list, merged into the online list (adds Recipe Lab and points 解锁设置 / HDMI 监视器 / 对焦包围 to the `White8818` forks); hides PMCADemo via `excludedAppPackages`; appends `（中文名）` suffixes |
| `pmca/appstore/__init__.py` | Optional `tag` / `tag_prefix` filters when resolving a GitHub release |
| `pmca/appstore/github.py` | 403/429 mapped to a readable `GithubRateLimitError`; token from `PMCA_GITHUB_TOKEN` / `GITHUB_TOKEN` / `~/.pmca-github-token` |
| `pmca/marketserver/server.py` | Fixes the tlslite deprecation-wrapper crash in frozen builds (`Communication error 201`) |
| `pmca-gui.py` (error output) | New `printException()`: rate-limit errors print one readable line, other exceptions keep the full traceback |
| `icon.icns`, `icon.png` | New application icon |

## Original features

The tool has three main modes of interfacing with a camera:

### App Installer
If the camera supports *PlayMemories Camera Apps (PMCA)*, custom Android apps can be installed. A list of supported cameras is available [here](https://openmemories.readthedocs.io/devices.html).

It is recommended to install [*OpenMemories: Tweak*](https://github.com/ma1co/OpenMemories-Tweak), which allows tweaking settings and starting *telnet* / *adb* servers. More apps: [OpenMemories-AppList](https://github.com/ma1co/OpenMemories-AppList).

### Firmware Updater
Sony cameras can boot from a secondary partition for firmware updates. Using a custom firmware file, code can be executed in this mode without touching the camera firmware itself. This mode only needs the OS's mass storage driver.

Devices based on CXD90045 / CXD90057 are not compatible because their firmware is cryptographically signed. Compatibility list: [devices](https://openmemories.readthedocs.io/devices.html).

### Service Mode
Sony cameras have a USB mode called *senser mode*, used for servicing and calibration. It can also execute code on the running system. Best camera compatibility, but requires custom USB drivers (on Windows install with [Zadig](http://zadig.akeo.ie/)). Currently only supported in `pmca-console` (`pmca-console serviceshell`).

## Troubleshooting

- **`HTTP Error 403: rate limit exceeded` when installing an app**: this is GitHub's anonymous API quota (60 requests per hour per IP), not a bug in the app; the app now translates it into a readable message. Wait an hour, switch proxy node, or put a GitHub personal access token (`repo` scope) on a single line in `~/.pmca-github-token` to raise the limit to 5000 requests per hour.
- **"No Sony kernel extension found" when reading camera info**: that only means the legacy mass-storage component is not installed; in MTP mode the app talks to the camera through libusb, so continuing is fine.

## Is it safe?

This is an experiment in a very early stage. All information has been found through reverse engineering. Even though everything worked fine for our developers, it could cause harm to your hardware. If you break your camera, you get to keep both pieces. **We won't take any responsibility.**

## Credits

- Upstream project: [ma1co/Sony-PMCA-RE](https://github.com/ma1co/Sony-PMCA-RE) (MIT License)
- Reverse engineering work by the people at [nex-hack](http://www.personal-view.com/faqs/sony-hack/hack-development)

## License

MIT — see [LICENSE.txt](LICENSE.txt).