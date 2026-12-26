"""トップの水引（互い違いに組んだ円の連なり）SVGを生成し、index.html と draft.html の目印の間へ書き込む。"""
import math, re, pathlib
R, S, N, GAP = 170, 220, 5, 11   # 円の半径 / 円の間隔 / 紐の本数 / 紐の間隔
W, H = 1400, 460
col = ["#fff", "#fff", "#f4b92f", "#fff", "#fff"]
radii = [R+(k-(N-1)/2)*GAP for k in range(N)]
xs = [40+S*i for i in range(-1, 8)]
def ring(x):
    r = f'<circle cx="{x}" cy="{H/2:g}" r="{R}" stroke="#b80f2a" stroke-width="{N*GAP+8}"/>'
    return r+"".join(f'<circle cx="{x}" cy="{H/2:g}" r="{q:g}" stroke="{c}"/>' for q, c in zip(radii, col))
def arc(x, r, a, b):
    p = lambda t: f"{x+r*math.cos(t):.1f} {H/2-r*math.sin(t):.1f}"
    return f"M{p(a)}A{r:g} {r:g} 0 0 1 {p(b)}"
A = math.acos(S/2/R)             # 隣の円と上側で交わる角度
def over(x):                     # 上側の交点だけ左の円を上に戻す＝編み目になる
    a, b = A+.29, A-.29
    r = f'<path d="{arc(x,R,a,b)}" stroke="#b80f2a" stroke-width="{N*GAP+8}"/>'
    return r+"".join(f'<path d="{arc(x,q,a+.02,b-.02)}" stroke="{c}"/>' for q, c in zip(radii, col))
body = "".join(map(ring, xs))+"".join(map(over, xs[:-1]))
svg = f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="白と金の水引で組んだ円の連なり"><g fill="none" stroke-width="8">{body}</g></svg>'
for name in ("index.html", "draft.html"):
    f = pathlib.Path(__file__).with_name(name)
    f.write_text(re.sub(r"(<!--knot-->).*?(<!--/knot-->)", lambda m: m[1]+svg+m[2], f.read_text(), flags=re.S))
print(len(svg), "bytes")
