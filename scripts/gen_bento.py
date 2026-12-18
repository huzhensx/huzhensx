# -*- coding: utf-8 -*-
"""仿 luogao/luogao 的 Bento 风格，生成 huzhensx 的整套主页 SVG（暗/亮双版）。

产出到 assets/:
  hero-dark/light.svg          900x292   身份卡 Bento（左大卡 + 右上 NOW + 右下 BIO）
  card-<key>-dark/light.svg    443x168   项目卡 x3
  stack-dark/light.svg         900x156   技术栈 4 列
  telemetry-dark/light.svg     900x202   活动统计 + 语言/仓库分布
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent
if BASE.name == "scripts":
    BASE = BASE.parent
OUT = BASE / "assets"
OUT.mkdir(exist_ok=True)

SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

PAL = {
    "dark": {
        "bg": "#12161E", "inner": "#161C27", "border": "#262D3A", "hair": "#212838",
        "hi": "#F0F3F8", "mid": "#9BA5B4", "lo": "#6E7888",
        "amber": "#F0A83C", "blue": "#58A6FF", "green": "#3FB950", "red": "#F05138",
        "dot": "#8B949E", "dot_op": "0.11", "glow_op": "0.11", "muted_bar": "#1E2534",
        "lang_py": "#3572A5", "chip": "#1A2130", "chip_border": "#2B3548",
    },
    "light": {
        "bg": "#FAF9F5", "inner": "#F0EDE5", "border": "#E2DFD7", "hair": "#E8E5DC",
        "hi": "#1A1A18", "mid": "#7A7870", "lo": "#8A877D",
        "amber": "#C67A12", "blue": "#1F6FEB", "green": "#1F7A3F", "red": "#D94E28",
        "dot": "#78756C", "dot_op": "0.14", "glow_op": "0.09", "muted_bar": "#E4E1D8",
        "lang_py": "#3572A5", "chip": "#F0EDE5", "chip_border": "#E2DFD7",
    },
}

# ---- 真实数据（GitHub GraphQL，2026-12-19 拉取）----
DATA = {
    "name": "Huker",
    "login": "huzhensx",
    "since": "2014",
    "location": "华夏, CN",
    "contributions": 40,
    "commits": 27,
    "prs": 0,
    "repos_public": 5,
    "stars": 6,
    "synced": "2026-12-19",
    # 2026-01 .. 2026-12 每月贡献
    "monthly": [0, 0, 0, 0, 2, 0, 0, 16, 15, 1, 3, 3],
}

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def head(style_block: str) -> str:
    return (
        "<style>\n"
        f"  .sans {{ font-family: {SANS}; }}\n"
        f"  .mono {{ font-family: {MONO}; }}\n"
        f"{style_block}"
        "</style>"
    )


# ============================== HERO ==============================
def hero(mode: str) -> str:
    p = PAL[mode]
    m = mode
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="292" viewBox="0 0 900 292" fill="none" role="img" aria-label="Huker (@huzhensx) — Building LLM API routers, Windows desktop utilities, and open-source tools for local AI workflows">
  <defs>
    <pattern id="dot-grid-{m}" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{p['dot']}" opacity="{p['dot_op']}" />
    </pattern>
    <radialGradient id="amber-glow-{m}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(500 32) rotate(138) scale(310 210)">
      <stop offset="0%" stop-color="{p['amber']}" stop-opacity="{p['glow_op']}" />
      <stop offset="100%" stop-color="{p['amber']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="sky-glow-{m}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(880 185) rotate(145) scale(180 110)">
      <stop offset="0%" stop-color="{p['blue']}" stop-opacity="{p['glow_op']}" />
      <stop offset="100%" stop-color="{p['blue']}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="clip-left-{m}"><rect x="1" y="1" width="566" height="290" rx="16" /></clipPath>
    <clipPath id="clip-br-{m}"><rect x="581" y="175" width="318" height="116" rx="16" /></clipPath>
    {head("""@keyframes pulseRing {
      0%, 100% { opacity: 0.55; transform: scale(1); }
      50% { opacity: 0.12; transform: scale(1.45); }
    }
    .pulse-ring { transform-box: fill-box; transform-origin: center; animation: pulseRing 2.8s ease-in-out infinite; }
""")}
  </defs>

  <!-- CELL A: Primary Identity Bento Card -->
  <g clip-path="url(#clip-left-{m})">
    <rect x="1" y="1" width="566" height="290" rx="16" fill="{p['bg']}" />
    <rect x="1" y="1" width="566" height="290" fill="url(#dot-grid-{m})" />
    <rect x="1" y="1" width="566" height="290" fill="url(#amber-glow-{m})" />
  </g>
  <rect x="1" y="1" width="566" height="290" rx="16" stroke="{p['border']}" stroke-width="1" />

  <circle cx="28" cy="27" r="6.5" fill="{p['green']}" opacity="0.22" class="pulse-ring" />
  <circle cx="28" cy="27" r="3.5" fill="{p['green']}" />
  <text x="42" y="31" class="mono" font-size="11.5" fill="{p['lo']}">huker@win ~ % whoami</text>
  <text x="543" y="31" text-anchor="end" class="mono" font-size="10.5" letter-spacing="0.8" fill="{p['lo']}">UTC+8 · EST. {DATA['since']}</text>
  <line x1="24" y1="47" x2="544" y2="47" stroke="{p['hair']}" stroke-width="1" />

  <!-- Bento motif -->
  <g transform="translate(466, 68)" opacity="0.88">
    <rect x="0" y="0" width="76" height="44" rx="8" fill="{p['inner']}" stroke="{p['border']}" stroke-width="1" />
    <rect x="10" y="10" width="16" height="10" rx="2.5" fill="{p['amber']}" opacity="0.88" />
    <rect x="30" y="10" width="36" height="4" rx="2" fill="{p['lo']}" opacity="0.45" />
    <rect x="30" y="17" width="24" height="3" rx="1.5" fill="{p['lo']}" opacity="0.28" />
    <rect x="10" y="25" width="28" height="9" rx="2.5" fill="{p['blue']}" opacity="0.22" stroke="{p['blue']}" stroke-opacity="0.55" stroke-width="0.8" />
    <rect x="42" y="25" width="24" height="9" rx="2.5" fill="{p['green']}" opacity="0.20" stroke="{p['green']}" stroke-opacity="0.55" stroke-width="0.8" />
  </g>

  <text x="24" y="104" class="sans" font-size="42" font-weight="750" letter-spacing="-1.2" fill="{p['hi']}">Huker</text>
  <text x="142" y="102" class="mono" font-size="18" font-weight="500" fill="{p['amber']}">@huzhensx</text>

  <text x="24" y="142" class="sans" font-size="15.5" font-weight="500" fill="{p['hi']}">Building LLM API routers, Windows desktop utilities,</text>
  <text x="24" y="165" class="sans" font-size="15.5" font-weight="500" fill="{p['hi']}">and open-source tools that make local AI work.</text>

  <rect x="24" y="191" width="2.5" height="20" rx="1.25" fill="{p['amber']}" />
  <text x="36" y="205" class="sans" font-size="12.5" fill="{p['mid']}">One developer + AI workflows, shipping tools that make local AI usable.</text>

  <g transform="translate(24, 238)">
    <rect x="0" y="0" width="152" height="28" rx="14" fill="{p['chip']}" stroke="{p['chip_border']}" stroke-width="1" />
    <circle cx="15" cy="14" r="3.5" fill="{p['amber']}" />
    <text x="26" y="18" class="mono" font-size="11" font-weight="500" fill="{p['hi']}">Python · Desktop</text>

    <rect x="162" y="0" width="150" height="28" rx="14" fill="{p['chip']}" stroke="{p['chip_border']}" stroke-width="1" />
    <circle cx="177" cy="14" r="3.5" fill="{p['blue']}" />
    <text x="188" y="18" class="mono" font-size="11" font-weight="500" fill="{p['hi']}">LLM API Routing</text>

    <rect x="322" y="0" width="162" height="28" rx="14" fill="{p['chip']}" stroke="{p['chip_border']}" stroke-width="1" />
    <circle cx="337" cy="14" r="3.5" fill="{p['green']}" />
    <text x="348" y="18" class="mono" font-size="11" font-weight="500" fill="{p['hi']}">GitHub Automation</text>
  </g>

  <!-- CELL B: Top-Right Current Focus -->
  <rect x="581" y="1" width="318" height="160" rx="16" fill="{p['bg']}" stroke="{p['border']}" stroke-width="1" />
  <text x="603" y="30" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.1" fill="{p['amber']}">NOW // CURRENT FOCUS</text>
  <g transform="translate(866, 20)" stroke="{p['lo']}" stroke-width="1.2" opacity="0.8">
    <circle cx="6" cy="6" r="4.5" />
    <line x1="6" y1="0" x2="6" y2="2.5" />
    <line x1="6" y1="9.5" x2="6" y2="12" />
    <line x1="0" y1="6" x2="2.5" y2="6" />
    <line x1="9.5" y1="6" x2="12" y2="6" />
  </g>
  <line x1="603" y1="44" x2="877" y2="44" stroke="{p['hair']}" stroke-width="1" />

  <text x="603" y="67" class="mono" font-size="12" fill="{p['amber']}">▸</text>
  <text x="617" y="67" class="sans" font-size="12.5" fill="{p['hi']}">API-N1-Router — LLM quota router</text>
  <text x="603" y="90" class="mono" font-size="12" fill="{p['amber']}">▸</text>
  <text x="617" y="90" class="sans" font-size="12.5" fill="{p['hi']}">APIKey-Manager — desktop key vault</text>
  <text x="603" y="113" class="mono" font-size="12" fill="{p['amber']}">▸</text>
  <text x="617" y="113" class="sans" font-size="12.5" fill="{p['hi']}">repo-update-monitoring — WeChat alerts</text>

  <line x1="603" y1="131" x2="877" y2="131" stroke="{p['hair']}" stroke-width="1" />
  <circle cx="608" cy="146" r="2.8" fill="{p['green']}" />
  <text x="618" y="149.5" class="mono" font-size="10" letter-spacing="0.8" fill="{p['lo']}">SHIPPING · LOCAL-FIRST · OPEN SOURCE</text>

  <!-- CELL C: Bottom-Right Signal -->
  <g clip-path="url(#clip-br-{m})">
    <rect x="581" y="175" width="318" height="116" rx="16" fill="{p['bg']}" />
    <rect x="581" y="175" width="318" height="116" fill="url(#sky-glow-{m})" />
  </g>
  <rect x="581" y="175" width="318" height="116" rx="16" stroke="{p['border']}" stroke-width="1" />
  <text x="603" y="201" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.1" fill="{p['blue']}">BIO // SIGNAL</text>
  <g transform="translate(853, 191)">
    <rect x="0" y="6" width="2.5" height="6" rx="1.25" fill="{p['lo']}" opacity="0.5" />
    <rect x="5" y="2" width="2.5" height="10" rx="1.25" fill="{p['blue']}" opacity="0.8" />
    <rect x="10" y="4" width="2.5" height="8" rx="1.25" fill="{p['amber']}" />
    <rect x="15" y="0" width="2.5" height="12" rx="1.25" fill="{p['blue']}" />
    <rect x="20" y="5" width="2.5" height="7" rx="1.25" fill="{p['lo']}" opacity="0.5" />
  </g>
  <line x1="603" y1="213" x2="877" y2="213" stroke="{p['hair']}" stroke-width="1" />

  <text x="603" y="233" class="mono" font-size="11" fill="{p['lo']}">BASE</text>
  <text x="877" y="233" text-anchor="end" class="mono" font-size="11.5" fill="{p['hi']}">{DATA['location']}</text>
  <text x="603" y="254" class="mono" font-size="11" fill="{p['lo']}">FOCUS</text>
  <text x="877" y="254" text-anchor="end" class="mono" font-size="11.5" fill="{p['hi']}">OpenAI-compatible LLM routing</text>
  <text x="603" y="275" class="mono" font-size="11" fill="{p['lo']}">STACK</text>
  <text x="877" y="275" text-anchor="end" class="mono" font-size="11.5" fill="{p['hi']}">Python · pywebview · GitHub API</text>
</svg>'''


# ============================== PROJECT CARDS ==============================
ICONS = {
    "gateway": '''
          <path d="M2 8 H7 C10 8 10 3 13 3 H16" stroke="{a}" stroke-width="1.6" fill="none" stroke-linecap="round" />
          <path d="M2 8 H7 C10 8 10 13 13 13 H16" stroke="{a}" stroke-width="1.6" fill="none" stroke-linecap="round" />
          <circle cx="2" cy="8" r="1.8" fill="{a}" />
          <circle cx="16" cy="3" r="1.6" fill="{a}" />
          <circle cx="16" cy="13" r="1.6" fill="{a}" />''',
    "key": '''
          <circle cx="5" cy="12" r="3.2" stroke="{a}" stroke-width="1.6" fill="none" />
          <path d="M7.5 9.5 L15 2" stroke="{a}" stroke-width="1.6" fill="none" stroke-linecap="round" />
          <path d="M11.5 6 L13.8 8.2" stroke="{a}" stroke-width="1.6" fill="none" stroke-linecap="round" />
          <path d="M13.8 3.7 L16 5.9" stroke="{a}" stroke-width="1.6" fill="none" stroke-linecap="round" />''',
    "bell": '''
          <path d="M14.5 9 A5.5 5.5 0 1 0 12.5 13.1" stroke="{a}" stroke-width="1.6" fill="none" stroke-linecap="round" />
          <path d="M14.5 4.8 V9 H10.3" stroke="{a}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round" />''',
}

CARDS = [
    {
        "key": "api-n1-router", "accent": "blue", "icon": "gateway",
        "cat": "GATEWAY · PYTHON", "title": "API-N1-Router",
        "desc": ("聚合付费 + 免费 LLM 额度，统一输出为", "OpenAI 兼容 API 的多合一路由器。"),
        "lang": "Python", "extra": "OpenAI 兼容", "right": "6 ★ · PUBLIC",
    },
    {
        "key": "apikey-manager", "accent": "amber", "icon": "key",
        "cat": "DESKTOP · WINDOWS", "title": "APIKey-Manager",
        "desc": ("Windows 桌面端 API Key 配置管理器：", "多供应商卡片 · 多 Key · 一键复制。"),
        "lang": "Python", "extra": "pywebview", "right": "单文件 exe",
    },
    {
        "key": "repo-update-monitoring", "accent": "green", "icon": "bell",
        "cat": "AUTOMATION · GITHUB", "title": "repo-update-monitoring",
        "desc": ("监控公开仓库的 Release 更新，新版本", "经 Server酱 推送到微信。"),
        "lang": "Python", "extra": "GitHub API", "right": "Server酱 推送",
    },
]


def card(c: dict, mode: str) -> str:
    p = PAL[mode]
    m = mode
    a = p[c["accent"]]
    icon = ICONS[c["icon"]].format(a=a)
    d1, d2 = c["desc"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="443" height="168" viewBox="0 0 443 168" fill="none" role="img" aria-label="{c['title']} — {d1}{d2}">
  <defs>
    <radialGradient id="glow-{c['key']}-{m}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(415 18) rotate(145) scale(170 110)">
      <stop offset="0%" stop-color="{a}" stop-opacity="{p['glow_op']}" />
      <stop offset="100%" stop-color="{a}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="clip-{c['key']}-{m}"><rect x="1" y="1" width="441" height="166" rx="14" /></clipPath>
    {head("")}
  </defs>

  <g clip-path="url(#clip-{c['key']}-{m})">
    <rect x="1" y="1" width="441" height="166" rx="14" fill="{p['bg']}" />
    <rect x="1" y="1" width="441" height="166" fill="url(#glow-{c['key']}-{m})" />
  </g>
  <rect x="1" y="1" width="441" height="166" rx="14" stroke="{p['border']}" stroke-width="1" />

  <rect x="20" y="18" width="34" height="34" rx="9" fill="{p['inner']}" stroke="{p['border']}" stroke-width="1" />
  <g transform="translate(28, 26)">{icon}
  </g>

  <text x="66" y="31" class="mono" font-size="9.5" font-weight="600" letter-spacing="1.0" fill="{a}">{c['cat']}</text>
  <text x="66" y="50" class="sans" font-size="16.5" font-weight="700" letter-spacing="-0.2" fill="{p['hi']}">{c['title']}</text>

  <g transform="translate(411, 22)" stroke="{p['lo']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M2 10 L10 2" />
    <path d="M4.5 2 H10 V7.5" />
  </g>

  <text x="20" y="83" class="sans" font-size="12.5" fill="{p['mid']}">{d1}</text>
  <text x="20" y="103" class="sans" font-size="12.5" fill="{p['mid']}">{d2}</text>

  <line x1="20" y1="125" x2="423" y2="125" stroke="{p['hair']}" stroke-width="1" />
  <circle cx="25" cy="146" r="4" fill="{p['lang_py']}" />
  <text x="36" y="149.5" class="mono" font-size="11"><tspan font-weight="600" fill="{p['hi']}">{c['lang']}</tspan><tspan fill="{p['lo']}"> · {c['extra']}</tspan></text>
  <text x="423" y="149.5" text-anchor="end" class="mono" font-size="10.5" fill="{p['lo']}">{c['right']}</text>
</svg>'''


# ============================== STACK ==============================
STACK = [
    ("amber", "01 / LANGUAGES", ["Python 3.13", "桌面工具", "自动化脚本", "开源项目"]),
    ("blue", "02 / AI INFRA", ["OpenAI 兼容 API", "LLM 额度聚合", "多供应商路由", "API Key 管理"]),
    ("red", "03 / DESKTOP", ["pywebview", "Windows 桌面端", "单文件 exe", "免安装"]),
    ("green", "04 / AUTOMATION", ["GitHub REST API", "Release 监控", "Server酱 推送", "定时轮询"]),
]


def stack(mode: str) -> str:
    p = PAL[mode]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="156" viewBox="0 0 900 156" fill="none" role="img" aria-label="Technical stack: Python desktop tooling, LLM API infrastructure, Windows desktop and GitHub automation">',
             f'  <defs>{head("")}</defs>']
    for i, (acc, title, items) in enumerate(STACK):
        x = 1 + i * 228
        a = p[acc]
        parts.append(f'  <rect x="{x}" y="1" width="214" height="154" rx="14" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1" />')
        parts.append(f'  <rect x="{x + 18}" y="16" width="24" height="2.5" rx="1.25" fill="{a}" />')
        parts.append(f'  <text x="{x + 18}" y="37" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.0" fill="{a}">{title}</text>')
        parts.append(f'  <line x1="{x + 18}" y1="49" x2="{x + 196}" y2="49" stroke="{p["hair"]}" stroke-width="1" />')
        for j, it in enumerate(items):
            ty = 65.5 + j * 22
            parts.append(f'  <rect x="{x + 18}" y="{ty}" width="4" height="4" rx="1" fill="{a}" opacity="0.85" />')
            parts.append(f'  <text x="{x + 30}" y="{ty + 6.5}" class="sans" font-size="12" fill="{p["hi"]}">{it}</text>')
    parts.append('</svg>')
    return "\n".join(parts)


# ============================== TELEMETRY ==============================
def telemetry(mode: str) -> str:
    p = PAL[mode]
    m = mode
    d = DATA
    mo = d["monthly"]
    vmax = max(mo)

    # --- left: activity ---
    L = []
    L.append(f'<text x="22" y="29" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.0" fill="{p["amber"]}">ACTIVITY // LAST 12M</text>')
    L.append(f'<text x="435" y="29" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{p["hi"]}">{d["contributions"]} <tspan font-weight="400" fill="{p["lo"]}">CONTRIBUTIONS</tspan></text>')
    L.append(f'<line x1="22" y1="41" x2="435" y2="41" stroke="{p["hair"]}" stroke-width="1" />')

    stats = [(d["commits"], "COMMITS · 1Y"), (d["prs"], "PULL REQUESTS"),
             (d["repos_public"], "PUBLIC REPOS"), (d["stars"], "STARS EARNED")]
    for i, (v, label) in enumerate(stats):
        x = 22 + i * 105
        L.append(f'<rect x="{x}" y="53" width="97" height="52" rx="9" fill="{p["inner"]}" stroke="{p["hair"]}" stroke-width="1" />')
        L.append(f'<text x="{x + 12}" y="77" class="mono" font-size="18.5" font-weight="700" fill="{p["hi"]}">{v}</text>')
        L.append(f'<text x="{x + 12}" y="95" class="mono" font-size="8.5" letter-spacing="0.6" fill="{p["lo"]}">{label}</text>')

    L.append(f'<text x="22" y="125" class="mono" font-size="9" letter-spacing="0.8" fill="{p["lo"]}">MONTHLY CADENCE</text>')
    peak_m = MONTHS[mo.index(vmax)]
    L.append(f'<text x="435" y="125" text-anchor="end" class="mono" font-size="9" letter-spacing="0.6" fill="{p["amber"]}">PEAK · {vmax} IN {peak_m} 2026</text>')

    pitch = 35.36
    bottom = 171
    for i, v in enumerate(mo):
        bx = 22 + i * pitch
        h = max(4, v / vmax * 36) if vmax else 4
        by = bottom - h
        if v == 0:
            fill, op = p["muted_bar"], "1"
        elif v == vmax:
            fill, op = p["amber"], "1"
        else:
            fill, op = p["amber"], "0.62"
        L.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="24" height="{h:.1f}" rx="3.5" fill="{fill}" opacity="{op}" />')
        L.append(f'<text x="{bx + 12:.1f}" y="185" text-anchor="middle" class="mono" font-size="8" fill="{p["lo"]}">{MONTHS[i]}</text>')

    # --- right: language + repos ---
    R = []
    R.append(f'<text x="493" y="29" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.0" fill="{p["blue"]}">LANGUAGE MIX // PUBLIC REPOS</text>')
    R.append(f'<text x="877" y="29" text-anchor="end" class="mono" font-size="9.5" fill="{p["lo"]}">PUBLIC ORIGINAL REPOS</text>')
    R.append(f'<line x1="493" y1="41" x2="877" y2="41" stroke="{p["hair"]}" stroke-width="1" />')
    R.append(f'<rect x="493" y="58" width="384" height="10" rx="5" fill="{p["lang_py"]}" />')
    R.append(f'<rect x="493" y="82" width="186" height="24" rx="6" fill="{p["inner"]}" stroke="{p["hair"]}" stroke-width="0.8" />')
    R.append(f'<circle cx="505" cy="94" r="3.8" fill="{p["lang_py"]}" />')
    R.append(f'<text x="516" y="97.5" class="sans" font-size="11.5" font-weight="500" fill="{p["hi"]}">Python</text>')
    R.append(f'<text x="668" y="97.5" text-anchor="end" class="mono" font-size="10.5" fill="{p["lo"]}">100%</text>')

    repos = [
        ("API-N1-Router", "6★", 493, 114),
        ("APIKey-Manager", "0★", 691, 114),
        ("repo-update-monitoring", "0★", 493, 146),
    ]
    for name, star, cx, cy in repos:
        R.append(f'<rect x="{cx}" y="{cy}" width="186" height="24" rx="6" fill="{p["inner"]}" stroke="{p["hair"]}" stroke-width="0.8" />')
        R.append(f'<text x="{cx + 12}" y="{cy + 15.5}" class="sans" font-size="11" font-weight="500" fill="{p["hi"]}">{name}</text>')
        R.append(f'<text x="{cx + 174}" y="{cy + 15.5}" text-anchor="end" class="mono" font-size="10" fill="{p["lo"]}">{star}</text>')

    R.append(f'<text x="493" y="185" class="mono" font-size="9" fill="{p["lo"]}">3 OF 3 ORIGINAL REPOS ARE PYTHON</text>')
    R.append(f'<text x="877" y="185" text-anchor="end" class="mono" font-size="9" fill="{p["lo"]}">SYNCED {d["synced"]}</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="202" viewBox="0 0 900 202" fill="none" role="img" aria-label="GitHub Telemetry: {d['contributions']} contributions, {d['commits']} commits, {d['repos_public']} public repos, {d['stars']} stars, Python 100%">
  <defs>
    <radialGradient id="tel-amber-{m}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(430 16) rotate(145) scale(190 110)">
      <stop offset="0%" stop-color="{p['amber']}" stop-opacity="{p['glow_op']}" />
      <stop offset="100%" stop-color="{p['amber']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="tel-sky-{m}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(875 18) rotate(145) scale(190 110)">
      <stop offset="0%" stop-color="{p['blue']}" stop-opacity="{p['glow_op']}" />
      <stop offset="100%" stop-color="{p['blue']}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="clip-tel-l-{m}"><rect x="1" y="1" width="456" height="200" rx="14" /></clipPath>
    <clipPath id="clip-tel-r-{m}"><rect x="471" y="1" width="428" height="200" rx="14" /></clipPath>
    {head("")}
  </defs>

  <!-- LEFT CARD: Activity -->
  <g clip-path="url(#clip-tel-l-{m})">
    <rect x="1" y="1" width="456" height="200" rx="14" fill="{p['bg']}" />
    <rect x="1" y="1" width="456" height="200" fill="url(#tel-amber-{m})" />
  </g>
  <rect x="1" y="1" width="456" height="200" rx="14" stroke="{p['border']}" stroke-width="1" />
  {chr(10).join("  " + x for x in L)}

  <!-- RIGHT CARD: Language Mix + Repos -->
  <g clip-path="url(#clip-tel-r-{m})">
    <rect x="471" y="1" width="428" height="200" rx="14" fill="{p['bg']}" />
    <rect x="471" y="1" width="428" height="200" fill="url(#tel-sky-{m})" />
  </g>
  <rect x="471" y="1" width="428" height="200" rx="14" stroke="{p['border']}" stroke-width="1" />
  {chr(10).join("  " + x for x in R)}
</svg>'''


def main() -> None:
    files = {"hero": hero, "stack": stack, "telemetry": telemetry}
    for mode in ("dark", "light"):
        for name, fn in files.items():
            f = OUT / f"{name}-{mode}.svg"
            f.write_text(fn(mode), encoding="utf-8")
            print(f.name, f.stat().st_size)
        for c in CARDS:
            f = OUT / f"card-{c['key']}-{mode}.svg"
            f.write_text(card(c, mode), encoding="utf-8")
            print(f.name, f.stat().st_size)


if __name__ == "__main__":
    main()
