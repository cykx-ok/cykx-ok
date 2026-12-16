# Release 说明（统一口径 · 待发布/待替换）

四条说明按《菜鱼星海》统一口径写好，可直接粘贴到 GitHub Release。
统一规则：徽章四枚（版本/平台/芯片/许可）、macOS 统一 13+、芯片统一「Apple 芯片（M1 及以后）」、不提供 Intel 版本、中英一一对应。

---

## caiyu-mac · v0.5.0

## 中文

**菜鱼 Mac 小助手 v0.5.0**：每日敲击目标同步到桌面鱼塘，达标后出现杏色环和勾章；新增风扇转速趋势、组件批量显隐和剪贴板搜索高亮。

- **今日目标**：在「鱼塘」进化卡里选 5,000 / 8,000 / 12,000 / 20,000 次，默认 8,000。桌面「今日鱼塘」同步显示进度，切到近 7 天或累计时目标仍只算今天。
- **风扇趋势**：有可读传感器时显示最近最多 40 个转速样本，只供查看，不改变风扇设定。
- **组件一键开关**：「组件」页和菜单栏右键都能全部开启或收起，也能重置位置；收起不丢拖动位置。
- **剪贴板更好找**：搜索高亮、匹配计数、一键清除搜索词；回车复制第一条结果，置顶项优先。

### 安装

| 平台 | 下载 | 系统要求 |
| --- | --- | --- |
| macOS | `CaiyuAssistant-0.5.0.dmg` / `.zip` | macOS 13+ · Apple 芯片（M1 及以后） |

安装包为 ad-hoc 签名、未公证。首次打开如遇「无法验证开发者」，在应用图标上右键 → 打开，之后正常双击。当前不提供 Intel 或 Windows 安装包。

### 隐私

应用无需账号，没有运行时第三方依赖，核心功能离线可用。鱼塘统计单独授权（输入监控），只累计键位次数，不保存输入内容。

## English

**Caiyu Assistant v0.5.0** syncs the daily key goal to the desktop pond with an apricot ring and stamp when you reach it, and adds fan RPM trends, bulk widget toggles and clipboard search highlighting.

- **Daily goal**: pick 5,000 / 8,000 / 12,000 / 20,000 in the Pond evolution card (default 8,000). The desktop Today Pond shows progress; the goal still counts today only when you switch to 7 days or cumulative.
- **Fan trends**: shows up to 40 recent RPM samples when readable sensors exist. View only — it never changes the fan setting.
- **Bulk widget toggles**: show or hide all from the Widgets page or the menu bar right-click, and reset positions. Collapsing keeps the dragged layout.
- **Clipboard**: search highlighting, match counts, clear-search; Return copies the first result, pinned items first.

### Install

| Platform | Download | Requirement |
| --- | --- | --- |
| macOS | `CaiyuAssistant-0.5.0.dmg` / `.zip` | macOS 13+ · Apple Silicon (M1 or later) |

The build is ad-hoc signed and not notarized. If macOS blocks it, right-click the app → Open the first time. No Intel or Windows installer is published.

### Privacy

No account, no third-party runtime dependencies, core features work offline. The pond is opt-in (Input Monitoring) and counts key presses only — never what you type.

---

## photo-index · v0.6.13

## 中文

**菜鱼照片小助手 v0.6.13（build 20）**：修复 macOS 照片详情页在辅助功能开启时可能崩溃的问题。

- 详情页的大图预览与关闭按钮在 VoiceOver 开启时保持稳定，不再因节点重建触发崩溃。
- 三端安装包同步为 0.6.13；Android 提供 arm64-v8a / armeabi-v7a / x86_64 三个 ABI，iOS 为未签名 IPA。

### 安装

| 平台 | 下载 | 系统要求 |
| --- | --- | --- |
| macOS | `photo-index-macos-v0.6.13.dmg` / `.zip` | macOS 13+ · Apple 芯片（M1 及以后） |
| Android | `photo-index-android-arm64-v0.6.13.apk`（不确定选这个） | Android 8.0+ |
| iOS | `photo-index-ios-v0.6.13-unsigned.ipa` | iOS 15+，未签名，需自签 |

macOS 安装包只面向 Apple 芯片（M1 及以后），不提供 Intel 版本。首次启动被系统拦截时，在应用图标上右键 → 打开。

人脸与文字识别都在本机完成，不用注册账号，不上传照片。人脸识别使用的 ArcFace `w600k_r50` 模型遵循 InsightFace 的非商业许可，详见仓库 `NOTICE.md`。

## English

**Caiyu Photo Index v0.6.13 (build 20)** fixes a crash on the macOS photo detail page when accessibility features are enabled.

- The large preview and its close control stay stable under VoiceOver and no longer crash while nodes are rebuilt.
- All three platforms ship 0.6.13; Android keeps arm64-v8a / armeabi-v7a / x86_64 and iOS remains an unsigned IPA.

### Install

| Platform | Download | Requirement |
| --- | --- | --- |
| macOS | `photo-index-macos-v0.6.13.dmg` / `.zip` | macOS 13+ · Apple Silicon (M1 or later) |
| Android | `photo-index-android-arm64-v0.6.13.apk` (pick this if unsure) | Android 8.0+ |
| iOS | `photo-index-ios-v0.6.13-unsigned.ipa` | iOS 15+, unsigned, sign it yourself |

The macOS build targets Apple Silicon (M1 or later) only; no Intel build is published. Right-click → Open the first time if Gatekeeper blocks it.

Face and text recognition run on-device. No account or photo upload is required. The ArcFace `w600k_r50` model is subject to InsightFace's non-commercial terms; see `NOTICE.md`.

---

## calendar_helper · v3.13.0

## 中文

**菜鱼日历小助手 v3.13.0**：菜单栏「快速添加待办」可选精确截止时刻；月历卡支持触控板横向轻扫切换月份；「设置 → 卡片」原位展开 12 款真实桌面预览。

- **快速添加**：可选精确截止时刻，默认仍为全天日期；「添加并继续」连续录入时保留日期、时间与重复设置。
- **月历卡**：触控板横向轻扫切换月份，箭头与「今」按钮仍可用。
- **组件工作台**：12 款方案覆盖随身日程、任务清单、逾期清单、生日与周年、家庭总览、宽屏待办和多类型月历；`⌘F` 快速搜索，`Esc` 先清筛选再返回。
- **我的组件**：按名称/布局搜索、按显示状态筛选；可改名、换布局、调整内容与外观，预览后保存，也可复制、隐藏、快速摆放或移除；移除不会删除日程。

### 安装

| 平台 | 下载 | 系统要求 |
| --- | --- | --- |
| macOS | `calendar-helper-macos-v3.13.0.dmg` | macOS 13+ · Apple 芯片（M1 及以后） |
| Android | 公开 APK 保持 v3.3 | Android 8.0+ |
| iOS | `calendar-helper-ios-v3.4.0.ipa` | iOS 17+，未签名，需自签 |

macOS 安装包为 ad-hoc 签名。首次打开如被拦截，在应用图标上右键 → 打开。当前不提供 Intel 版本。

## English

**Caiyu Calendar Helper v3.13.0** adds an exact due time to the menu bar quick-add, trackpad swipe paging to the month card, and 12 real desktop previews in place under Settings → Cards.

- **Quick add**: optional exact due time (all-day stays the default); Add and continue keeps date, time and repeat settings.
- **Month card**: pages sideways with a trackpad swipe; the arrows and Today button still work.
- **Widget workspace**: 12 templates covering a daily agenda, task lists, overdue lists, birthdays and anniversaries, family overview, wide todos and month views; `⌘F` to search, `Esc` clears filters first.
- **My widgets**: search by name or layout, filter by visibility; rename, restyle, adjust content and appearance, preview and save, or copy, hide, reposition and remove — removing never deletes schedules.

### Install

| Platform | Download | Requirement |
| --- | --- | --- |
| macOS | `calendar-helper-macos-v3.13.0.dmg` | macOS 13+ · Apple Silicon (M1 or later) |
| Android | public APK stays on v3.3 | Android 8.0+ |
| iOS | `calendar-helper-ios-v3.4.0.ipa` | iOS 17+, unsigned, sign it yourself |

The macOS build is ad-hoc signed. Right-click → Open the first time if Gatekeeper blocks it. No Intel build is published.

---

## interview-board-mac · v1.11.0

## 中文

**菜鱼面试小助手 1.11.0 · 星海面试气泡图标**：全平台统一采用面试气泡图标，以「面试」字样直接表达产品用途，并沿用菜鱼星海的薄荷鱼、杏色星光与水纹。

- 图标提供 1024 与 512 px PNG，以及可继续编辑的 SVG 与 `design/DESIGN.md` 说明。
- macOS / iOS / Android 三端安装包同步为 1.11.0。

### 安装

| 平台 | 下载 | 系统要求 |
| --- | --- | --- |
| macOS | `CaiyuInterview-1.11.0.dmg` | macOS 13+ · Apple 芯片（M1 及以后） |
| Android | `CaiyuInterview-1.11.0-Android-preview.apk` | Android 7.0+ |
| iOS | `CaiyuInterview-1.11.0-unsigned.ipa` | iOS 15+，未签名，需自签 |

macOS 安装包为 ad-hoc 签名、未公证，首次打开请右键 → 打开。当前不提供 Intel 版本。

## English

**Caiyu Interview 1.11.0 · Star-Sea interview bubble icon**: one icon across all platforms, using the word "面试" to state the purpose, with the Caiyu Star-Sea mint fish, apricot stars and water lines.

- The icon ships as 1024 and 512 px PNG plus an editable SVG and `design/DESIGN.md`.
- macOS, iOS and Android installers are all 1.11.0.

### Install

| Platform | Download | Requirement |
| --- | --- | --- |
| macOS | `CaiyuInterview-1.11.0.dmg` | macOS 13+ · Apple Silicon (M1 or later) |
| Android | `CaiyuInterview-1.11.0-Android-preview.apk` | Android 7.0+ |
| iOS | `CaiyuInterview-1.11.0-unsigned.ipa` | iOS 15+, unsigned, sign it yourself |

The macOS build is ad-hoc signed and not notarized; right-click → Open the first time. No Intel build is published.