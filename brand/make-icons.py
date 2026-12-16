#!/usr/bin/env python3
# 生成菜鱼星海统一图标族：1024×1024，rx 238，同一套底与鱼，只换中心符号。
# 用法：python3 brand/make-icons.py [输出目录]
# 产物：<name>.svg、<name>.png（1024）、<name>.icns
import subprocess
import sys
import tempfile
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "brand/dist")
OUT.mkdir(parents=True, exist_ok=True)

DEFS = """  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#121A32"/><stop offset="1" stop-color="#333368"/>
    </linearGradient>
    <linearGradient id="fish" x1="0" y1="0" x2="1" y2=".5">
      <stop stop-color="#62BDD9"/><stop offset="1" stop-color="#9EF6D7"/>
    </linearGradient>
    <linearGradient id="mint" x1="0" y1="0" x2=".9" y2="1">
      <stop stop-color="#A7F5DD"/><stop offset="1" stop-color="#83EDDA"/>
    </linearGradient>
    <linearGradient id="bubble" x1="0" y1="0" x2=".9" y2="1">
      <stop stop-color="#A7F5DD"/><stop offset="1" stop-color="#83EDDA"/>
    </linearGradient>
    <g id="fishmark">
      <path fill="#62BDD9" d="M-62 0Q-95-34-130-43Q-102-4-130 43Q-92 31-62 0M-30-29Q-31-62 17-63L38-36Z"/>
      <path fill="url(#fish)" d="M-68 0Q13-99 113 0Q13 99-68 0"/>
      <path fill="#fff" opacity=".38" d="M-68 0Q13 99 113 0Q27 47-68 0"/>
      <path stroke="#303866" stroke-width="5.5" fill="none" d="M36-48Q6 0 36 48"/>
      <circle cx="70" cy="-7" r="7" fill="#151D39"/><circle cx="72" cy="-9" r="2.2" fill="#fff"/>
      <circle cx="134" cy="-18" r="6" fill="#FFBF8E"/><circle cx="156" cy="-39" r="4" fill="#FFBF8E"/>
    </g>
  </defs>"""

BASE = """  <rect width="1024" height="1024" rx="238" fill="url(#sky)"/>
  <circle cx="695" cy="347" r="407" fill="#484782" opacity=".73"/>
  <g fill="none" stroke="#9594EC" opacity=".31">
    <circle cx="695" cy="347" r="440" stroke-width="5"/>
    <circle cx="695" cy="347" r="486" stroke-width="4" stroke-dasharray="5 20"/>
  </g>
  <g fill="none" stroke="#83E8D0" stroke-width="7" opacity=".3">
    <path d="M-90 690C175 670 273 541 433 575S758 742 1136 546"/>
    <path d="M-90 726C175 706 273 577 433 611S758 778 1136 582"/>
    <path d="M-90 762C175 742 273 613 433 647S758 814 1136 618"/>
    <path d="M-90 798C175 778 273 649 433 683S758 850 1136 654"/>
  </g>"""

STAR = '  <circle cx="846" cy="212" r="32" fill="#FFBF8E"/>'

# 菜鱼 Mac 小助手：菜单栏 + 面板
CAIYU_MAC = """  <g>
    <rect x="150" y="246" width="724" height="98" rx="49" fill="#10182F"/>
    <g transform="translate(292 295) rotate(-14) scale(.44)"><use href="#fishmark"/></g>
    <rect x="470" y="286" width="130" height="16" rx="8" fill="#A8BAD7" opacity=".55"/>
    <rect x="622" y="286" width="74" height="16" rx="8" fill="#A8BAD7" opacity=".32"/>
    <rect x="150" y="392" width="724" height="386" rx="56" fill="#10182F"/>
    <rect x="150" y="392" width="724" height="386" rx="56" fill="none" stroke="url(#mint)" stroke-width="14"/>
    <g fill="#A8BAD7" opacity=".78">
      <rect x="212" y="462" width="186" height="18" rx="9"/>
      <rect x="212" y="536" width="268" height="18" rx="9"/>
      <rect x="212" y="610" width="224" height="18" rx="9"/>
    </g>
    <rect x="212" y="686" width="600" height="24" rx="12" fill="url(#mint)" opacity=".92"/>
  </g>"""

# 菜鱼照片小助手：相框 + 山形，鱼从下缘穿过
PHOTO_INDEX = """  <g>
    <rect x="214" y="226" width="596" height="472" rx="60" fill="none" stroke="#F6F7FF" stroke-width="26"/>
    <circle cx="674" cy="330" r="34" fill="#FFBF8E"/>
    <path d="M252 642L392 472L470 554L540 492L700 642H252Z" fill="#83EDDA" opacity=".88"/>
    <g transform="translate(556 706) rotate(-14) scale(1.5)"><use href="#fishmark"/></g>
  </g>"""

# 菜鱼日历小助手：月历卡片 + 中央薄荷圆点
CALENDAR_HELPER = """  <g>
    <rect x="236" y="296" width="552" height="486" rx="100" fill="#10182F"/>
    <rect x="242" y="262" width="540" height="486" rx="100" fill="none" stroke="url(#mint)" stroke-width="22"/>
    <path d="M252 394h520" stroke="url(#mint)" stroke-width="16"/>
    <path d="M374 226v100m276-100v100" stroke="url(#mint)" stroke-width="34" stroke-linecap="round"/>
    <g fill="#A8BAD7" opacity=".85">
      <circle cx="370" cy="494" r="19"/><circle cx="512" cy="494" r="19"/><circle cx="654" cy="494" r="19"/>
      <circle cx="370" cy="624" r="19"/><circle cx="654" cy="624" r="19"/>
    </g>
    <circle cx="512" cy="624" r="46" fill="url(#mint)"/>
    <path d="M512 592q4 27 32 32-28 5-32 32-5-27-32-32 27-5 32-32" fill="#214267"/>
  </g>"""

# 菜鱼面试小助手：面试气泡
INTERVIEW_BOARD = """  <g>
    <path d="M258 292h508a58 58 0 0 1 58 58v296a58 58 0 0 1-58 58H468l-116 94 12-94H258a58 58 0 0 1-58-58V350a58 58 0 0 1 58-58Z" fill="url(#bubble)"/>
    <g fill="#214267" opacity=".82">
      <rect x="330" y="418" width="366" height="20" rx="10"/>
      <rect x="330" y="490" width="286" height="20" rx="10"/>
      <rect x="330" y="562" width="322" height="20" rx="10"/>
    </g>
  </g>"""

# 菜鱼博客：只有鱼与星光
BLOG = """  <g transform="translate(452 566) rotate(-14) scale(2.55)"><use href="#fishmark"/></g>"""

ICONS = {
    "caiyu-mac": CAIYU_MAC,
    "photo-index": PHOTO_INDEX,
    "calendar-helper": CALENDAR_HELPER,
    "interview-board": INTERVIEW_BOARD,
    "blog": BLOG,
}


def svg(name: str, glyph: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">\n'
        f"  <title>菜鱼 · {name}</title>\n{DEFS}\n{BASE}\n{glyph}\n{STAR}\n</svg>\n"
    )


def main() -> None:
    for name, glyph in ICONS.items():
        target = OUT / f"{name}.svg"
        target.write_text(svg(name, glyph), encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-w", "1024", "-h", "1024", "-o", str(OUT / f"{name}.png"), str(target)],
            check=True,
        )
        with tempfile.TemporaryDirectory() as staging:
            iconset = Path(staging) / "AppIcon.iconset"
            iconset.mkdir()
            for size in (16, 32, 64, 128, 256, 512, 1024):
                subprocess.run(
                    ["sips", "-z", str(size), str(size), str(OUT / f"{name}.png"),
                     "--out", str(iconset / f"icon_{size}x{size}.png")],
                    check=True, stdout=subprocess.DEVNULL,
                )
            for size, base in ((32, 16), (64, 32), (128, 64), (256, 128), (512, 256), (1024, 512)):
                subprocess.run(
                    ["cp", str(iconset / f"icon_{base}x{base}.png"),
                     str(iconset / f"icon_{base}x{base}@2x.png")], check=True)
            subprocess.run(
                ["iconutil", "-c", "icns", str(iconset), "-o", str(OUT / f"{name}.icns")], check=True)
        print(f"✓ {name}.svg / .png / .icns")


if __name__ == "__main__":
    main()