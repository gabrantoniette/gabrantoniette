#!/usr/bin/env python3
"""Draw the animated SVGs on the profile page, in light and dark.

Usage:
    python scripts/draw-motion.py

Everything here is hand-written SVG with CSS keyframes. GitHub serves README
images through its camo proxy as plain <img> tags: no script runs, but CSS
animation inside the SVG does, and that is all these use. Every file also
honours prefers-reduced-motion and shows a complete still frame when motion
is off, so nothing is ever hidden behind an animation.

The figures on these images come from the resume and the repositories'
own READMEs. Change a number here only when its source changes.
"""

from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "motion"

SANS = "-apple-system, 'Segoe UI', 'SF Pro Display', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(
        bg0="#0D1117", bg1="#111C2E", card="#161B22", card2="#1C2330", border="#30363D",
        text="#E6EDF3", muted="#9BA6B2", faint="#6E7681", accent="#7FB2F0", brand="#4A7DBF",
        green="#3FB950", red="#F85149", amber="#D29922", bar="#2D3748",
    ),
    "light": dict(
        bg0="#FFFFFF", bg1="#EEF3FA", card="#FFFFFF", card2="#F6F8FA", border="#D0D7DE",
        text="#12233F", muted="#5A6674", faint="#8B949E", accent="#1F3864", brand="#4A7DBF",
        green="#1A7F37", red="#CF222E", amber="#9A6700", bar="#E3E9F2",
    ),
}

# Shown to a screen reader and to anyone with images off.
REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def svg(width: int, height: int, label: str, style: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{label}">\n'
        f"<style>\n{style}\n{REDUCED}\n</style>\n{body}\n</svg>\n"
    )


# --- Hero -----------------------------------------------------------------


def hero(t: dict) -> str:
    style = f"""
text {{ font-family: {SANS}; }}
.mono {{ font-family: {MONO}; }}
.caret {{ animation: blink 1.1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
.pulse {{ transform-origin: 69px 222px; animation: pulse 2.4s ease-out infinite; }}
@keyframes pulse {{ 0% {{ transform: scale(1); opacity: .55; }} 100% {{ transform: scale(3.2); opacity: 0; }} }}
.flow {{ stroke-dasharray: 4 7; animation: flow 3s linear infinite; }}
@keyframes flow {{ to {{ stroke-dashoffset: -44; }} }}
.node {{ animation: glow 4s ease-in-out infinite; }}
.n2 {{ animation-delay: .8s; }} .n3 {{ animation-delay: 1.6s; }} .n4 {{ animation-delay: 2.4s; }} .n5 {{ animation-delay: 3.2s; }}
@keyframes glow {{ 0%, 100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
.line {{ transform-box: fill-box; transform-origin: left; animation: write 8s ease-out infinite; }}
.l2 {{ animation-delay: .35s; }} .l3 {{ animation-delay: .7s; }}
@keyframes write {{ 0% {{ transform: scaleX(0); }} 14%, 100% {{ transform: scaleX(1); }} }}
.chip {{ animation: pop 8s ease-out infinite; }}
.c2 {{ animation-delay: .3s; }}
.ok {{ animation: pop 8s ease-out infinite; animation-delay: .6s; }}
@keyframes pop {{ 0%, 18% {{ opacity: 0; }} 26%, 100% {{ opacity: 1; }} }}
.before {{ opacity: 0; animation: swapout 8s infinite; }}
.after {{ animation: swapin 8s infinite; }}
@keyframes swapout {{ 0%, 38% {{ opacity: 1; }} 44%, 100% {{ opacity: 0; }} }}
@keyframes swapin {{ 0%, 38% {{ opacity: 0; }} 44%, 100% {{ opacity: 1; }} }}
"""
    body = f"""
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg0']}"/><stop offset="100%" stop-color="{t['bg1']}"/>
  </linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#1F3864"/><stop offset="100%" stop-color="#4A7DBF"/>
  </linearGradient>
</defs>
<rect width="1000" height="280" rx="12" fill="url(#bg)"/>
<rect width="6" height="280" rx="3" fill="url(#edge)"/>

<!-- the entity graph behind the product card -->
<g stroke="{t['brand']}" stroke-width="1.4" fill="none" opacity=".55">
  <path class="flow" d="M585 70 L660 40 L760 58"/>
  <path class="flow" d="M585 70 L620 150 L585 230"/>
  <path class="flow" d="M960 245 L900 262 L800 250"/>
  <path class="flow" d="M960 245 L975 150 L960 40"/>
</g>
<g fill="{t['brand']}">
  <circle class="node" cx="585" cy="70" r="5"/><circle class="node n2" cx="660" cy="40" r="4"/>
  <circle class="node n3" cx="620" cy="150" r="4"/><circle class="node n4" cx="585" cy="230" r="5"/>
  <circle class="node n5" cx="960" cy="245" r="5"/><circle class="node n2" cx="975" cy="150" r="4"/>
  <circle class="node n4" cx="960" cy="40" r="4"/><circle class="node n3" cx="900" cy="262" r="3.5"/>
</g>

<!-- left: who -->
<text class="mono" x="56" y="58" font-size="14" fill="{t['muted']}">~/gabriel $ ship --ai<tspan class="caret" fill="{t['accent']}"> ▍</tspan></text>
<text x="54" y="112" font-size="44" font-weight="700" fill="{t['text']}" letter-spacing="-1">Gabriel Antoniette</text>
<text x="56" y="146" font-size="19" fill="{t['muted']}"><tspan font-weight="700" fill="{t['accent']}">AI Engineer</tspan>  ·  LLM apps, RAG and evaluation</text>
<text x="56" y="180" font-size="15" fill="{t['muted']}">I build LLM systems that cite their sources, measure</text>
<text x="56" y="200" font-size="15" fill="{t['muted']}">themselves and refuse when the evidence isn't there.</text>
<circle class="pulse" cx="69" cy="222" r="5" fill="{t['green']}"/>
<circle cx="69" cy="222" r="5" fill="{t['green']}"/>
<text x="84" y="227" font-size="13.5" fill="{t['text']}">Open to AI engineering roles  ·  Brazil</text>

<!-- right: the product -->
<g transform="translate(628 44)">
  <rect width="312" height="196" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <circle cx="18" cy="17" r="4.5" fill="#FF5F57"/><circle cx="33" cy="17" r="4.5" fill="#FEBC2E"/><circle cx="48" cy="17" r="4.5" fill="#28C840"/>
  <text class="mono" x="66" y="21" font-size="11" fill="{t['faint']}">rag-implementation · answer</text>
  <line x1="0" y1="32" x2="312" y2="32" stroke="{t['border']}"/>
  <text x="16" y="54" font-size="12.5" fill="{t['text']}">› Which file formats can it read?</text>
  <rect class="line" x="16" y="68" width="268" height="7" rx="3.5" fill="{t['bar']}"/>
  <rect class="line l2" x="16" y="82" width="236" height="7" rx="3.5" fill="{t['bar']}"/>
  <rect class="line l3" x="16" y="96" width="174" height="7" rx="3.5" fill="{t['bar']}"/>
  <g class="chip"><rect x="16" y="113" width="88" height="20" rx="10" fill="{t['card2']}" stroke="{t['border']}"/>
    <text class="mono" x="26" y="127" font-size="10.5" fill="{t['accent']}">[1] FORMATS</text></g>
  <g class="chip c2"><rect x="110" y="113" width="82" height="20" rx="10" fill="{t['card2']}" stroke="{t['border']}"/>
    <text class="mono" x="120" y="127" font-size="10.5" fill="{t['accent']}">[2] README</text></g>
  <g class="ok"><rect x="198" y="113" width="98" height="20" rx="10" fill="none" stroke="{t['green']}"/>
    <text x="210" y="127" font-size="11" font-weight="600" fill="{t['green']}">✓ grounded</text></g>
  <line x1="0" y1="148" x2="312" y2="148" stroke="{t['border']}"/>
  <text class="mono" x="16" y="176" font-size="12" fill="{t['muted']}">$ npm run eval  recall@6</text>
  <text class="mono before" x="214" y="176" font-size="12.5" font-weight="700" fill="{t['amber']}">0.81</text>
  <text class="mono after" x="214" y="176" font-size="12.5" font-weight="700" fill="{t['green']}">0.88 ↑ graph</text>
</g>
"""
    label = ("Gabriel Antoniette, AI Engineer: LLM apps, RAG and evaluation. Builds LLM systems that cite "
             "their sources, measure themselves and refuse when the evidence isn't there. Open to AI engineering roles.")
    return svg(1000, 280, label, style, body)


# --- What I ship --------------------------------------------------------------


def ship(t: dict) -> str:
    style = f"""
text {{ font-family: {SANS}; }}
.mono {{ font-family: {MONO}; }}
.flow {{ stroke-dasharray: 3 6; animation: flow 2.4s linear infinite; }}
@keyframes flow {{ to {{ stroke-dashoffset: -36; }} }}
.cited {{ animation: cited 6s infinite; }}
.refused {{ opacity: 0; animation: refused 6s infinite; }}
@keyframes cited {{ 0%, 45% {{ opacity: 1; }} 50%, 95% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
@keyframes refused {{ 0%, 45% {{ opacity: 0; }} 50%, 95% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
.bar {{ transform-box: fill-box; transform-origin: bottom; animation: grow 6s ease-out infinite; }}
.b2 {{ animation-delay: .15s; }} .b3 {{ animation-delay: .3s; }} .b4 {{ animation-delay: .45s; }}
@keyframes grow {{ 0% {{ transform: scaleY(.15); }} 12%, 100% {{ transform: scaleY(1); }} }}
.low {{ transform-box: fill-box; transform-origin: bottom; animation: low 6s ease-out infinite; }}
@keyframes low {{ 0%, 50% {{ transform: scaleY(1); }} 58%, 95% {{ transform: scaleY(.3); }} 100% {{ transform: scaleY(1); }} }}
.req {{ animation: req 5s ease-in-out infinite; }}
@keyframes req {{
  0% {{ transform: translate(0, 0); opacity: 1; }}
  25% {{ transform: translate(92px, 0); }}
  40% {{ transform: translate(150px, -30px); }}
  48% {{ transform: translate(150px, -30px); opacity: 0; }}
  50% {{ transform: translate(92px, 0); opacity: 0; }}
  52% {{ transform: translate(92px, 0); opacity: 1; }}
  70% {{ transform: translate(150px, 0); }}
  90%, 100% {{ transform: translate(246px, 0); opacity: 1; }}
}}
.fail {{ opacity: 0; animation: fail 5s infinite; }}
@keyframes fail {{ 0%, 38% {{ opacity: 0; }} 42%, 60% {{ opacity: 1; }} 66%, 100% {{ opacity: 0; }} }}
.won {{ animation: won 5s infinite; }}
@keyframes won {{ 0%, 80% {{ opacity: .25; }} 86%, 100% {{ opacity: 1; }} }}
.walk {{ animation: walk 4.5s ease-in-out infinite; }}
@keyframes walk {{
  0% {{ transform: translate(0, 0); }}
  30% {{ transform: translate(85px, -26px); }}
  60% {{ transform: translate(158px, 0); }}
  100% {{ transform: translate(158px, 0); }}
}}
.lit {{ animation: lit 4.5s infinite; }}
.k2 {{ animation-delay: 1.35s; }} .k3 {{ animation-delay: 2.7s; }}
@keyframes lit {{ 0%, 25% {{ fill-opacity: .35; }} 5%, 15% {{ fill-opacity: 1; }} }}
"""
    def card(x: int, kicker: str, title: str, line1: str, line2: str, metric: str, visual: str) -> str:
        return f"""
<g transform="translate({x} 0)">
  <rect x=".5" y=".5" width="309" height="259" rx="12" fill="{t['card']}" stroke="{t['border']}"/>
  <text class="mono" x="20" y="32" font-size="11.5" fill="{t['faint']}">{kicker}</text>
  <text x="20" y="60" font-size="18" font-weight="700" fill="{t['text']}">{title}</text>
  <text x="20" y="84" font-size="12.5" fill="{t['muted']}">{line1}</text>
  <text x="20" y="102" font-size="12.5" fill="{t['muted']}">{line2}</text>
  <g transform="translate(20 118)">{visual}</g>
  <line x1="20" y1="222" x2="290" y2="222" stroke="{t['border']}"/>
  <text class="mono" x="20" y="244" font-size="11.5" fill="{t['accent']}">{metric}</text>
</g>"""

    trust = f"""
<line x1="0" y1="34" x2="270" y2="34" stroke="{t['amber']}" stroke-width="1" stroke-dasharray="4 4"/>
<text class="mono" x="198" y="28" font-size="9.5" fill="{t['amber']}">evidence gate</text>
<rect class="bar" x="4" y="22" width="22" height="58" rx="3" fill="{t['brand']}"/>
<rect class="bar b2" x="32" y="30" width="22" height="50" rx="3" fill="{t['brand']}" opacity=".8"/>
<rect class="bar b3 low" x="60" y="40" width="22" height="40" rx="3" fill="{t['brand']}" opacity=".6"/>
<rect class="bar b4" x="88" y="52" width="22" height="28" rx="3" fill="{t['brand']}" opacity=".45"/>
<g class="cited"><rect x="126" y="48" width="140" height="26" rx="13" fill="none" stroke="{t['green']}"/>
  <text x="140" y="65" font-size="12" font-weight="600" fill="{t['green']}">✓ cited and checked</text></g>
<g class="refused"><rect x="126" y="48" width="140" height="26" rx="13" fill="none" stroke="{t['red']}"/>
  <text x="138" y="65" font-size="12" font-weight="600" fill="{t['red']}">✕ refused, no LLM call</text></g>
<text class="mono" x="4" y="96" font-size="10" fill="{t['faint']}">retrieved passages, scored</text>
"""

    route = f"""
<text class="mono" x="0" y="44" font-size="10.5" fill="{t['faint']}">POST /chat</text>
<line x1="0" y1="56" x2="92" y2="56" stroke="{t['border']}" stroke-width="1.5"/>
<circle cx="98" cy="56" r="8" fill="none" stroke="{t['brand']}" stroke-width="1.5"/>
<path class="flow" d="M106 56 L150 26 L250 26 M106 56 L250 56 M106 56 L150 86 L250 86" fill="none" stroke="{t['brand']}" stroke-width="1.3"/>
<text class="mono" x="194" y="20" font-size="10" fill="{t['muted']}">price</text>
<text class="mono" x="194" y="50" font-size="10" fill="{t['muted']}">latency</text>
<text class="mono" x="194" y="80" font-size="10" fill="{t['muted']}">throughput</text>
<g class="fail"><circle cx="150" cy="26" r="9" fill="{t['card']}" stroke="{t['red']}"/>
  <text x="145.5" y="30.5" font-size="12" font-weight="700" fill="{t['red']}">✕</text></g>
<g class="won"><rect x="252" y="47" width="18" height="18" rx="4" fill="{t['green']}"/>
  <text x="256" y="60" font-size="12" font-weight="700" fill="#FFFFFF">✓</text></g>
<circle class="req" cx="6" cy="56" r="5" fill="{t['accent']}"/>
"""

    graph = f"""
<path class="flow" d="M23 60 L108 34 L181 60 M23 60 L108 86 L181 60" fill="none" stroke="{t['brand']}" stroke-width="1.3"/>
<circle class="walk" cx="23" cy="60" r="4.5" fill="{t['amber']}"/>
<rect class="lit" x="0" y="48" width="46" height="24" rx="6" fill="{t['brand']}"/>
<rect class="lit k2" x="76" y="22" width="64" height="24" rx="6" fill="{t['brand']}"/>
<rect x="76" y="74" width="64" height="24" rx="6" fill="{t['brand']}" fill-opacity=".35"/>
<rect class="lit k3" x="160" y="48" width="42" height="24" rx="6" fill="{t['brand']}"/>
<text class="mono" x="23" y="64" text-anchor="middle" font-size="9.5" fill="#FFFFFF">intent</text>
<text class="mono" x="108" y="38" text-anchor="middle" font-size="9.5" fill="#FFFFFF">transform</text>
<text class="mono" x="108" y="90" text-anchor="middle" font-size="9.5" fill="#FFFFFF">default</text>
<text class="mono" x="181" y="64" text-anchor="middle" font-size="9.5" fill="#FFFFFF">reply</text>
<rect x="212" y="22" width="60" height="22" rx="11" fill="none" stroke="{t['border']}"/>
<text class="mono" x="242" y="36.5" text-anchor="middle" font-size="9" fill="{t['muted']}">Grafana</text>
<rect x="212" y="50" width="60" height="22" rx="11" fill="none" stroke="{t['border']}"/>
<text class="mono" x="242" y="64.5" text-anchor="middle" font-size="9" fill="{t['muted']}">Playwright</text>
<rect x="212" y="78" width="60" height="22" rx="11" fill="none" stroke="{t['green']}"/>
<text class="mono" x="242" y="92.5" text-anchor="middle" font-size="9" fill="{t['green']}">✓ 3 / 3</text>
"""

    body = (
        card(0, "01 / trust", "Answers you can trust",
             "Every citation must exist, every sentence", "is checked, and weak evidence is refused.",
             "19/19 formats · recall@6 0.81 → 0.88", trust)
        + card(345, "02 / cost", "The right model, per request",
               "One endpoint ranks models by price, latency", "or throughput and falls back on failure.",
               "OpenRouter · model named in every reply", route)
        + card(690, "03 / agents", "Agents you can follow",
               "State graphs with typed state and branches,", "plus MCP agents that are measured too.",
               "LangGraph.js · mcp:eval 3/3 scenarios", graph)
    )
    label = ("What I ship. Answers you can trust: a GraphRAG that checks every citation and refuses weak evidence. "
             "The right model per request: a gateway that routes by price, latency or throughput with fallback. "
             "Agents you can follow: LangGraph state graphs and MCP agents measured by an eval harness.")
    return svg(1000, 260, label, style, body)


# --- Day job ------------------------------------------------------------------


def dayjob(t: dict) -> str:
    style = f"""
text {{ font-family: {SANS}; }}
.mono {{ font-family: {MONO}; }}
.dot {{ animation: travel 6s linear infinite; }}
.d2 {{ animation-delay: -2s; }} .d3 {{ animation-delay: -4s; }}
@keyframes travel {{ 0% {{ transform: translateX(0); opacity: 0; }} 4% {{ opacity: 1; }} 96% {{ opacity: 1; }} 100% {{ transform: translateX(860px); opacity: 0; }} }}
.step {{ animation: step 6s infinite; }}
.s2 {{ animation-delay: 1.2s; }} .s3 {{ animation-delay: 2.4s; }} .s4 {{ animation-delay: 3.6s; }} .s5 {{ animation-delay: 4.8s; }}
@keyframes step {{ 0%, 100% {{ stroke: {t['border']}; }} 8%, 20% {{ stroke: {t['brand']}; }} }}
"""
    steps = [
        ("80,000+", "records a month"),
        ("standardize", "and validate"),
        ("20,000", "batches a week"),
        ("production", "classifier"),
        ("2 dashboards", "in Databricks"),
    ]
    boxes = []
    for i, (big, small) in enumerate(steps):
        x = 40 + i * 190
        cls = "step" + (f" s{i + 1}" if i else "")
        boxes.append(f"""
<rect class="{cls}" x="{x}" y="74" width="150" height="58" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.5"/>
<text x="{x + 75}" y="100" text-anchor="middle" font-size="15" font-weight="700" fill="{t['text']}">{big}</text>
<text x="{x + 75}" y="119" text-anchor="middle" font-size="12" fill="{t['muted']}">{small}</text>""")
    arrows = "".join(
        f'<path d="M{190 + i * 190 + 6} 103 L{230 + i * 190 - 6} 103" stroke="{t["brand"]}" stroke-width="1.5" '
        f'marker-end="url(#arrow)"/>'
        for i in range(4)
    )
    body = f"""
<defs><marker id="arrow" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" orient="auto">
  <path d="M0 0 L8 4 L0 8 z" fill="{t['brand']}"/></marker></defs>
<rect x=".5" y=".5" width="999" height="179" rx="12" fill="{t['card2']}" stroke="{t['border']}"/>
<text class="mono" x="40" y="36" font-size="12" fill="{t['faint']}">in production · Mastercard project</text>
<text x="40" y="58" font-size="17" font-weight="700" fill="{t['text']}">Finding where a production model gets it wrong, every week</text>
<line x1="40" y1="148" x2="900" y2="148" stroke="{t['border']}" stroke-dasharray="2 5"/>
<circle class="dot" cx="40" cy="148" r="3.5" fill="{t['accent']}"/>
<circle class="dot d2" cx="40" cy="148" r="3.5" fill="{t['accent']}"/>
<circle class="dot d3" cx="40" cy="148" r="3.5" fill="{t['accent']}"/>
{''.join(boxes)}
{arrows}
<text class="mono" x="40" y="168" font-size="11" fill="{t['muted']}">accuracy by category · context errors · justification checks · regressions over time</text>
"""
    label = ("In production on a Mastercard project: 80,000+ records a month are standardized and validated, "
             "20,000 transaction batches a week reach a production classifier, and two Databricks dashboards "
             "track accuracy by category, context errors, justification checks and regressions over time.")
    return svg(1000, 180, label, style, body)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in (("hero", hero), ("ship", ship), ("dayjob", dayjob)):
        for theme, colors in THEMES.items():
            path = OUT / f"{name}-{theme}.svg"
            path.write_text(draw(colors), encoding="utf-8", newline="\n")
            print(f"wrote {path.relative_to(OUT.parent.parent)}")


if __name__ == "__main__":
    main()
