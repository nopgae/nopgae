"""Builds hero-light.svg and hero-dark.svg. Run: python3 make_hero.py"""
from pathlib import Path

THEMES: dict[str, dict[str, str]] = {
    "light": {"ink": "#10203a", "mute": "#56657d", "line": "#cfd8e6", "panel": "#eef3fa", "pen": "#c8321f", "ok": "#1f5fbf"},
    "dark": {"ink": "#eaf0fa", "mute": "#9aa9c0", "line": "#2b3a52", "panel": "#131d2e", "pen": "#ff7d66", "ok": "#82b4ff"},
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Malgun Gothic',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def hero(c: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 400" width="840" height="400" role="img" aria-labelledby="t d">
<title id="t">Jongin Choi (최종인). I build AI agents and the code that checks them.</title>
<desc id="d">Example from job-apply-agent: the model marks a requirement as met, code cannot find the quoted evidence in the facts ledger, and changes the verdict to unmet.</desc>
<style>
.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}
@media (prefers-reduced-motion:no-preference){{
.strike{{stroke-dasharray:70;animation:draw .35s 1.3s ease-out both}}
.fix{{animation:show .3s 1.7s ease-out both}}
@keyframes draw{{from{{stroke-dashoffset:70}}to{{stroke-dashoffset:0}}}}
@keyframes show{{from{{opacity:0}}to{{opacity:1}}}}}}
</style>
<g class="s" fill="{c['ink']}">
<text x="0" y="58" font-size="60" font-weight="800" letter-spacing="-2">Jongin Choi</text>
<text x="350" y="58" font-size="30" font-weight="500" fill="{c['mute']}">최종인</text>
<text x="0" y="108" font-size="29" font-weight="500">I build AI agents, and the code that checks them.</text>
</g>
<rect x="0" y="144" width="840" height="256" rx="6" fill="{c['panel']}"/>
<g class="s" font-size="22" fill="{c['mute']}">
<text x="28" y="190">Job asks for</text><text x="28" y="246">Model says</text><text x="28" y="302">Model quotes</text><text x="28" y="364">Code says</text>
</g>
<path d="M28 326H812" stroke="{c['line']}" stroke-width="2"/>
<g class="m" font-size="23" fill="{c['ink']}">
<text x="200" y="190">Kubernetes in production</text>
<text x="200" y="246" fill="{c['ok']}" font-weight="700">met</text>
<path class="strike" d="M194 239H248" stroke="{c['pen']}" stroke-width="4" stroke-linecap="round"/>
<text x="200" y="302">"ran a Kubernetes cluster"</text>
<g class="fix" fill="{c['pen']}" font-weight="700"><text x="200" y="364">unmet: quote not in my facts file</text></g>
</g>
</svg>
"""


for name, colors in THEMES.items():
    Path(__file__).with_name(f"hero-{name}.svg").write_text(hero(colors), encoding="utf-8")
