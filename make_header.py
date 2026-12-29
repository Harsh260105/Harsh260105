"""Draws header-dark.svg and header-light.svg. Run: python make_header.py

A 12 second loop: messages go from clients to a store. One worker fails while it
holds a message, which returns to the queue and is delivered by another worker.
"""
from pathlib import Path

LOOP = 12
THEMES = {
    "dark": dict(ink="#e6edf3", muted="#8b949e", line="#3d444d", accent="#e2aa53", fail="#f85149", page="#0d1117"),
    "light": dict(ink="#1f2328", muted="#59636e", line="#c5ced6", accent="#9a6700", fail="#cf222e", page="#ffffff"),
}
Y = 248
WORKERS = [Y - 58, Y, Y + 58]


def to_worker(y):
    return f"M430 {Y} C500 {Y} 510 {y} 590 {y}"


def to_store(y):
    return f"M654 {y} C720 {y} 730 {Y} 786 {Y}"


INTAKE = f"M96 {Y} H430"
RETRY = f"M590 {Y + 6} C540 {Y + 112} 368 {Y + 112} 368 {Y + 16}"


def values(changes, start):
    """keyTimes and values for a stepped opacity: changes = [(second, value)]."""
    times, vals = ["0"], [str(start)]
    for second, value in changes:
        times += [f"{(second - .25) / LOOP:.4f}", f"{second / LOOP:.4f}"]
        vals += [vals[-1], str(value)]
    times.append("1")
    vals.append(vals[-1])
    return f'values="{";".join(vals)}" keyTimes="{";".join(times)}" dur="{LOOP}s" repeatCount="indefinite"'


def fade(changes, start=0):
    return f'<animate attributeName="opacity" {values(changes, start)}/>'


def hop(path, begin, end):
    """One message on one path, visible only between two moments of the loop."""
    a, b = begin / LOOP, end / LOOP
    return f"""<circle r="4.5" class="msg" opacity="0">
  <animateMotion path="{path}" dur="{LOOP}s" repeatCount="indefinite" calcMode="spline"
    keyPoints="0;0;1;1" keyTimes="0;{a:.4f};{b:.4f};1" keySplines="0 0 1 1;.4 0 .3 1;0 0 1 1"/>
  <animate attributeName="opacity" calcMode="discrete" values="0;1;0" keyTimes="0;{a:.4f};{b:.4f}" dur="{LOOP}s" repeatCount="indefinite"/>
</circle>"""


def draw(c):
    lines = [INTAKE] + [f(y) for y in WORKERS for f in (to_worker, to_store)]
    wires = "\n".join(f'<path d="{d}" class="wire"/>' for d in lines)
    slots = "\n".join(f'<rect x="{310 + i * 24}" y="{Y - 12}" width="20" height="24" rx="3" class="node"/>' for i in range(5))
    workers = "\n".join(f'<rect x="590" y="{y - 14}" width="64" height="28" rx="5" class="node"/>' for y in WORKERS)
    down = f"""<g opacity="0">{fade([(5.2, 1), (9.5, 0)])}
  <rect x="590" y="{Y - 14}" width="64" height="28" rx="5" class="down"/>
  <path d="M617 {Y - 5} l10 10 m0 -10 l-10 10" class="cross"/>
</g>"""
    messages = "\n".join([
        # the first goes straight through
        hop(INTAKE, .3, 1.8), hop(to_worker(WORKERS[0]), 1.8, 2.7), hop(to_store(WORKERS[0]), 3.3, 4.2),
        # the second is lost with its worker, returns, and arrives
        hop(INTAKE, 2.2, 3.7), hop(to_worker(WORKERS[1]), 3.7, 4.7), hop(RETRY, 5.4, 7.0),
        hop(f"M368 {Y} H430", 7.0, 7.4), hop(to_worker(WORKERS[2]), 7.4, 8.3), hop(to_store(WORKERS[2]), 8.9, 9.9),
    ])
    captions = "\n".join(
        f'<text x="870" y="366" text-anchor="end" class="caption {cls}" opacity="0">{text}{fade(ch)}</text>'
        for text, cls, ch in [
            ("accepted, stored, then acknowledged", "", [(.6, 1), (5, 0)]),
            ("worker lost, message returned to the queue", "bad", [(5.3, 1), (8.4, 0)]),
            ("delivered by another worker, once", "good", [(8.8, 1), (11.8, 0)]),
        ])
    labels = "\n".join(
        f'<text x="{x}" y="{y}" text-anchor="middle" class="label">{t}</text>'
        for x, y, t in [(80, Y + 52, "clients"), (204, Y + 52, "gateway"), (368, Y - 28, "queue"),
                        (622, WORKERS[0] - 26, "workers"), (816, Y + 56, "store")])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 384" role="img" aria-labelledby="t d">
<title id="t">Harsh Patel, software engineer</title>
<desc id="d">Messages flow from clients through a gateway and a queue to workers and a store. When a worker fails, its message returns to the queue and another worker delivers it.</desc>
<style>
  text {{ font-family: "Segoe UI", -apple-system, "Helvetica Neue", Arial, sans-serif; fill: {c['muted']}; }}
  .name {{ font-size: 58px; font-weight: 600; letter-spacing: -1px; fill: {c['ink']}; }}
  .line {{ font-size: 27px; }}
  .label, .caption {{ font: 20px ui-monospace, "Cascadia Mono", Consolas, Menlo, monospace; }}
  .good {{ fill: {c['accent']}; }} .bad {{ fill: {c['fail']}; }}
  .wire {{ fill: none; stroke: {c['line']}; stroke-width: 1.5; }}
  .retry {{ fill: none; stroke: {c['fail']}; stroke-width: 1.5; stroke-dasharray: 3 6; }}
  .node {{ fill: {c['page']}; stroke: {c['muted']}; stroke-width: 1.5; }}
  .down {{ fill: {c['page']}; stroke: {c['fail']}; stroke-width: 1.5; }}
  .cross {{ fill: none; stroke: {c['fail']}; stroke-width: 1.75; stroke-linecap: round; }}
  .msg {{ fill: {c['accent']}; }}
  @media (prefers-reduced-motion: reduce) {{ .moving {{ display: none; }} }}
</style>
<text x="40" y="66" class="name">Harsh Patel</text>
<text x="42" y="104" class="line">I build software that keeps working when parts of it don't.</text>
{wires}
<circle cx="72" cy="{Y}" r="24" class="node"/>
<circle cx="72" cy="{Y}" r="4" fill="{c['muted']}"/>
<path d="M204 {Y - 24} l24 24 l-24 24 l-24 -24 z" class="node"/>
{slots}
{workers}
<path d="M786 {Y - 18} v36 a30 9 0 0 0 60 0 v-36" class="node"/>
<ellipse cx="816" cy="{Y - 18}" rx="30" ry="9" class="node"/>
{labels}
<g class="moving">
<path d="{RETRY}" class="retry" opacity="0">{fade([(5.4, .8), (7.4, 0)])}</path>
{messages}
{down}
{captions}
</g>
</svg>
"""


if __name__ == "__main__":
    for name, colours in THEMES.items():
        Path(__file__).with_name(f"header-{name}.svg").write_text(draw(colours), encoding="utf-8", newline="\n")
