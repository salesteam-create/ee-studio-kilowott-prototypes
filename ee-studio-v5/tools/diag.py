# Adds Elisabet's diagonal panel edge + graphic logo on the edge (from her sketches).
import pathlib, re
P = pathlib.Path(__file__).resolve().parent.parent / "src/pages"
ORN = '<div class="orn diag__orn" aria-hidden="true"><span></span><span></span><span></span><span></span></div>'

def add(file, opener_old, opener_new, close_after=None):
    p = P / file; s = p.read_text(encoding="utf-8")
    if "diag__orn" in s: return
    s = s.replace(opener_old, opener_new, 1)
    # close: insert ornament before the first </section> after the opener
    i = s.index(opener_new); j = s.index("</section>", i) if not close_after else s.index(close_after, i)
    s = s[:j] + "  " + ORN + "\n" + s[j:]
    p.write_text(s, encoding="utf-8")

add("design.html", '<section class="panel shero is-dark">', '<section class="panel shero is-dark diag">')
add("foto.html", '<section class="panel shero is-dark">', '<section class="panel shero is-dark diag">')
add("arbeid.html", '<section class="panel phero is-light">', '<section class="panel phero is-light diag">')
add("blogg.html", '<section class="panel phero is-light">', '<section class="panel phero is-light diag">')
# About: the gradient wrapper gets the diagonal; ornament before its closing </div>
p = P / "om-meg.html"; s = p.read_text(encoding="utf-8")
if "diag__orn" not in s:
    s = s.replace('<div class="aflow">', '<div class="aflow diag diag--about">', 1)
    s = s.replace("</section>\n</div>", "</section>\n  " + ORN + "\n</div>", 1)
    p.write_text(s, encoding="utf-8")
# The logo now sits on the diagonal edge, not on the hero photo
for f in ("design.html", "foto.html"):
    p = P / f; s = p.read_text(encoding="utf-8")
    s = re.sub(r'\s*<div class="orn orn--xl shero__orn"[^>]*>(?:<span></span>){4}</div>', "", s)
    p.write_text(s, encoding="utf-8")
print("ok")
