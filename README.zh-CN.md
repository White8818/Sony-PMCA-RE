# 索尼 PMCA 助手

[English](README.md) | **简体中文**

<p align="center"><img src="icon.png" width="128" alt="应用图标"></p>

基于 [Sony-PMCA-RE](https://github.com/ma1co/Sony-PMCA-RE) 的 macOS 分支版本 —— 一个通过 USB 连接索尼相机的桌面图形工具：安装 PlayMemories Camera Apps（PMCA）应用、解锁相机隐藏设置、更新固件、读取相机信息。

## 本分支的改动（v0.24）

- **修复 macOS 15（Sequoia）启动崩溃** —— 上游 v0.18 打包版启动时加载旧版系统 Tk 8.5.9，初始化阶段就会触发 `TkpInit` → `Tcl_Panic` → `SIGABRT`。本分支改用 Python 3.14 + Tk 9.0 在 macOS 15 上重新构建。
- **完整简体中文汉化** —— 标签页、按钮、功能增强项、文件选择框和日志提示均已翻译为中文。
- **新名称与新图标** —— 应用名改为「索尼 PMCA 助手」，图标为相机 + USB-C 数据传输主题。
- **应用列表新增条目（v0.20）** —— `extra-apps.yaml` 随应用打包，与在线列表合并。目前加入 **Recipe Lab**（`com.voxivoid.recipelab`），只取该仓库的正式版本 `v*`，自动跳过 `branch-*` / `dev` 测试构建。
- **应用列表更新（v0.21）** —— 新增 **HDMI 监视器**（`com.github.dired.pmcahdmicam`，来自 `White8818/PMCA-HDMICam` 的 `v0.3` 正式版，索尼相机干净 HDMI 输出），并从列表中**移除原版 PMCADemo 演示应用**（`com.github.ma1co.pmcademo.app`，由 `config.excludedAppPackages` 统一过滤）。同时修复 GitHub API 返回的中文 Release 名称乱码（原本按 latin1 解码 UTF-8 字节）。
- **应用列表中文后缀（v0.22）** —— 英文名的应用在列表中显示为「原名（中文名）」，如 `TimeLapse（延时摄影）`，对照表在 `config.appChineseNames`；本身就是中文名的「HDMI 监视器」「解锁设置」保持不变。
- **解锁设置指向汉化项目（v0.23）** —— `extra-apps.yaml` 现在**覆盖**在线列表中的同名条目（以前 `setdefault` 只补缺）：`com.github.ma1co.openmemories.tweak` 改为「解锁设置」，从 `White8818/OpenMemories-Tweak` 的 `v*` Release 下载（当前 `v0.11-zh`，`OpenMemories-Tweak-v0.11-zh.apk`），不再指向 ma1co 原版。
- **对焦包围指向汉化项目（v0.24）** —— `com.obsidium.focusbracket` 改为「对焦包围」，从 `White8818/FocusBracket` 的 `v*` Release 下载（当前 `v1.5`，`FocusBracket-v1.5.apk`），不再指向 obs1dium 原版；`config.appChineseNames` 同步移除该条目（应用名本身已是中文）。至此列表里的三个汉化项目（解锁设置、HDMI 监视器、对焦包围）都指向 `White8818` 的汉化仓库。
- **内置 libusb 1.0.27** —— MTP / 应用安装 / 功能增强等 USB 功能开箱可用，无需单独安装 libusb。
- **修复 macOS 下无法访问相机（v0.20）** —— 打开设备时调用的 `detach_kernel_driver()` 在 libusb 的 darwin 后端上会返回 `LIBUSB_ERROR_ACCESS`（`[Errno 13] Access denied`），导致「获取相机信息」和安装应用全部失败。macOS 本来就没有需要卸载的内核驱动，现已在该平台跳过这一步，相机信息读取与应用安装恢复正常。
- **单进程打包（v0.20）** —— 旧版用 PyInstaller *onefile* 模式，每次启动都要把约 350 个文件解压到临时目录，并跑一个 bootloader 父进程 + GUI 子进程，导致 Dock 图标闪两下、窗口要等一秒多才出现。现已改为 *onedir* 模式：只有一个进程、不再解压临时文件、窗口瞬时打开，也不会在 `/var/folders` 里留下 `_MEIxxxx` 垃圾目录。
- **安装应用的两处阻塞已修复（v0.20）** —— 一是 GitHub 匿名接口限流报 `HTTP Error 403`，现已转为中文提示，也可写入令牌把额度从 60 次/小时提到 5000 次/小时；二是打包后缺少源码导致 tlslite 读取上下文为 `None`，上传 APK 时报 `Communication error 201: SSL error`，现已修复，安装可跑完整流程。
- **可直接安装的 DMG** —— 内含 `Applications` 快捷方式，拖拽即可安装。

成品 DMG 下载：[Sony-PMCA-Helper-v0.22.dmg](https://github.com/White8818/Sony-PMCA-RE/releases/download/v0.22/Sony-PMCA-Helper-v0.22.dmg)（历史版本：[Releases](https://github.com/White8818/Sony-PMCA-RE/releases)）。

> 当前预编译版本仅支持 **x86_64**（Intel Mac）。Apple Silicon 机型安装 Rosetta 2 后可转译运行（`softwareupdate --install-rosetta --agree-to-license`）；如需原生 arm64 版本，可在 M 芯片 Mac 上按下方步骤重新构建。

## 下载与安装（macOS）

1. 下载 [Sony-PMCA-Helper-v0.22.dmg](https://github.com/White8818/Sony-PMCA-RE/releases/download/v0.22/Sony-PMCA-Helper-v0.22.dmg)（约 20 MB，x86_64），或从 [Releases](https://github.com/White8818/Sony-PMCA-RE/releases) 页面下载。
2. 打开 DMG，将 `索尼 PMCA 助手.app` 拖入 `Applications`。
3. 首次打开若被 Gatekeeper 拦截，右键 → 打开，或执行：

   ```bash
   xattr -dr com.apple.quarantine "/Applications/索尼 PMCA 助手.app"
   ```

4. 用 USB 连接索尼相机，按相机当前模式使用对应功能：
   - **相机信息** —— 读取型号、产品代码、序列号、固件版本、镜头与 GPS 信息。
   - **安装应用** —— 从在线应用列表或本地 APK 安装 PMCA 应用（相机需处于应用安装 / MTP 模式）。
   - **功能增强** —— 解除视频 30 分钟录制限制、解锁全部菜单语言、启用 PAL/NTSC 制式选择、启用 USB 应用安装器（更新器模式 / 服务模式）。
   - **更新固件** —— 执行固件更新流程。

## 从源码构建（macOS）

环境要求：Python 3.11 及以上，并带有 Tk 8.6/9.x（系统自带的 `/usr/bin/python3` 没有 tkinter，请使用 python.org 安装包或 standalone 版本），以及一份与当前架构匹配的 `libusb-1.0.0.dylib`。

```bash
pip install -r requirements.txt

PMCA_VERSION=0.22 \
PMCA_APP_NAME="索尼 PMCA 助手" \
PMCA_DMG_NAME="索尼 PMCA 助手-v0.22" \
PMCA_LIBUSB=/path/to/libusb-1.0.0.dylib \
python -OO -m PyInstaller --noconfirm --clean pmca-gui.spec
```

生成的 DMG 位于 PyInstaller 的 `dist/` 目录。

## 源码改动一览

| 文件 | 改动 |
| --- | --- |
| `build.spec` | 改为 onedir 模式（`COLLECT` + `BUNDLE`）；从排除列表移除 `pickle`；支持 `PMCA_VERSION` / `PMCA_APP_NAME` / `PMCA_DMG_NAME` / `PMCA_LIBUSB`；设置应用名、图标与 Bundle ID；生成带 `Applications` 软链接的 DMG |
| `pmca-gui.py` | 界面汉化、新的窗口标题 |
| `pmca/commands/usb.py` | 日志与状态提示汉化 |
| `pmca/platform/tweaks.py`、`pmca/platform/__init__.py` | 功能增强项名称与状态文字汉化 |
| `pmca/usb/driver/generic/libusb.py` | macOS 下跳过 `detach_kernel_driver()`（修复 `Access denied`）；打包运行时优先加载内置的 `libusb-1.0.0.dylib` |
| `pmca/commands/usb.py` | 「未安装原生驱动」提示改为更准确的说明（仅旧版大容量存储组件需要） |
| `extra-apps.yaml`、`config.py`、`pmca/commands/usb.py` | 内置附加应用列表并合并进在线列表（Recipe Lab、HDMI 监视器、解锁设置、对焦包围）；按 `excludedAppPackages` 移除列表中的 PMCADemo；英文应用名追加 `（中文名）` 后缀 |
| `pmca/appstore/__init__.py` | 解析 GitHub release 时支持可选的 `tag` / `tag_prefix` 过滤 |
| `pmca/appstore/github.py` | 403/429 转为中文提示 `GithubRateLimitError`；支持 `PMCA_GITHUB_TOKEN` / `GITHUB_TOKEN` / `~/.pmca-github-token` 提供令牌；JSON 按 UTF-8 解码，修复中文 Release 名称乱码 |
| `pmca/marketserver/server.py` | 修复冻结打包后 tlslite 弃用包装器崩溃（上传应用报 `Communication error 201`） |
| `pmca-gui.py`（异常输出） | 新增 `printException()`，限流错误只打印一句提示，其他异常保留完整堆栈 |
| `icon.icns`、`icon.png` | 新应用图标 |

## 原有功能说明

工具与相机交互主要有三种模式：

### 应用安装（App Installer）
如果相机支持 *PlayMemories Camera Apps（PMCA）*，可以通过本工具安装自制 Android 应用。支持机型列表见 [devices](https://openmemories.readthedocs.io/devices.html)。

推荐安装 [*OpenMemories: Tweak*](https://github.com/ma1co/OpenMemories-Tweak)，它可以修改设置并启动 *telnet* / *adb* 服务。更多应用见 [OpenMemories-AppList](https://github.com/ma1co/OpenMemories-AppList)。

### 固件更新（Firmware Updater）
索尼相机可以从副分区启动进入固件更新模式。通过自定义固件文件可以在该模式下执行代码，而不会改动相机本身的固件。该模式只需要操作系统自带的大容量存储驱动。

CXD90045 / CXD90057 架构的机型不兼容（固件有加密签名）。兼容列表见 [devices](https://openmemories.readthedocs.io/devices.html)。

### 服务模式（Service Mode）
索尼相机有一种名为 *senser mode* 的 USB 模式，用于维修校准等场景，也可以在当前运行的系统上执行代码。该模式相机兼容性最好，但需要自定义 USB 驱动（Windows 下使用 [Zadig](http://zadig.akeo.ie/) 安装）。目前仅命令行版 `pmca-console` 支持（`pmca-console serviceshell`）。

## 常见问题

- **安装应用时报 `HTTP Error 403: rate limit exceeded`**：这是 GitHub 接口对匿名请求的限流（同一 IP 每小时 60 次），不是软件故障。程序已把该错误转成中文提示。三种处理方式：等一小时后再试、切换代理节点，或把 GitHub 个人访问令牌（仅需 `repo` 权限）单独一行写入 `~/.pmca-github-token`，额度提升到每小时 5000 次。
- **点「获取相机信息」提示「未检测到索尼专用内核扩展」**：这只是说明系统里没有旧版大容量存储组件，MTP 模式下用 libusb 通信即可，提示后继续走流程是正常的。

## 安全提示

本项目仍处于非常早期的实验阶段，所有信息均来自逆向工程。即使开发者测试正常，也可能对硬件造成损害。如果相机变砖，后果自负，**我们不承担任何责任**。

## 致谢

- 上游项目：[ma1co/Sony-PMCA-RE](https://github.com/ma1co/Sony-PMCA-RE)（MIT 协议）
- 逆向工作：[nex-hack](http://www.personal-view.com/faqs/sony-hack/hack-development) 社区的贡献者

## 许可协议

MIT —— 见 [LICENSE.txt](LICENSE.txt)。