"""Builds index.html (a single continuous page) from the Markdown files in docs/.
Run:  pip install markdown && python build_site.py
"""
import re, pathlib, markdown

ROOT = pathlib.Path(__file__).parent
SECTIONS = [
    ("timeline", "Timeline"),
    ("industry-and-economy", "Economy"),
    ("science-and-innovation", "Science"),
    ("infrastructure-and-cities", "Cities"),
    ("social-welfare-and-education", "Welfare"),
    ("arts-and-culture", "Culture"),
    ("historical-context", "Context"),
]

def render(slug):
    text = (ROOT / "docs" / f"{slug}.md").read_text(encoding="utf-8")
    html = markdown.markdown(text, extensions=["tables"])
    for a, b in (("h3", "h4"), ("h2", "h3"), ("h1", "h2")):
        html = html.replace(f"<{a}>", f"<{b}>").replace(f"</{a}>", f"</{b}>")
    html = html.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    html = re.sub(r'href="([a-z-]+)\.md"', r'href="#\1"', html)
    return html

nav = '<a class="btn" href="#top" data-t="top">Overview</a>' + "".join(
    f'<a class="btn" href="#{s}" data-t="{s}">{label}</a>' for s, label in SECTIONS)
body = "".join(f'<section id="{s}">{render(s)}</section>' for s, _ in SECTIONS)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Empire — Germany’s Second Reich, 1871–1918</title>
<meta name="description" content="A guide to the achievements and context of imperial Germany, 1871–1918.">
<style>
:root{{--bg:#faf8f4;--fg:#1d1b18;--mute:#6b665e;--card:#fff;--line:#e4dfd5;--accent:#8a1c1c;--accent-fg:#fff}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151412;--fg:#ece8e0;--mute:#9a948a;--card:#1e1c19;--line:#34302a;--accent:#c24a4a;--accent-fg:#151412}}}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:76px}}
body{{margin:0;background:var(--bg);color:var(--fg);font:17px/1.7 Georgia,"Times New Roman",serif}}
nav{{position:sticky;top:0;z-index:10;background:var(--bg);border-bottom:1px solid var(--line);display:flex;gap:8px;padding:12px 16px;overflow-x:auto;justify-content:center}}
.btn{{font:600 14px/1 system-ui,-apple-system,"Segoe UI",sans-serif;text-decoration:none;color:var(--fg);border:1px solid var(--line);background:var(--card);padding:10px 16px;border-radius:999px;white-space:nowrap;transition:.15s}}
.btn:hover,.btn.on{{background:var(--accent);color:var(--accent-fg);border-color:var(--accent)}}
header{{text-align:center;padding:72px 20px 48px;max-width:760px;margin:0 auto}}
header .kicker{{font:600 13px/1 system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--accent)}}
header h1{{font-size:clamp(40px,8vw,68px);line-height:1.05;margin:14px 0}}
header p{{color:var(--mute);font-size:19px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;max-width:900px;margin:0 auto 40px;padding:0 20px}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;text-align:center}}
.stat b{{display:block;font-size:28px;color:var(--accent)}}
.stat span{{font:13px/1.3 system-ui,sans-serif;color:var(--mute)}}
main{{max-width:820px;margin:0 auto;padding:0 20px 80px}}
section{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:36px clamp(20px,5vw,48px);margin:0 0 28px}}
h2{{font-size:34px;margin-top:0;line-height:1.15}}
h3{{font-size:22px;margin-top:1.8em}}
h4{{font-size:18px}}
a{{color:var(--accent)}}
.tw{{overflow-x:auto;margin:1em 0}}
table{{border-collapse:collapse;width:100%;font:15px/1.5 system-ui,sans-serif}}
th,td{{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--mute);font-weight:600}}
footer{{text-align:center;color:var(--mute);font:14px system-ui,sans-serif;padding:0 20px 60px}}
.top{{display:inline-block;margin-top:14px}}
</style>
</head>
<body id="top">
<nav>{nav}</nav>
<header>
<div class="kicker">1871 – 1918</div>
<h1>The Empire</h1>
<p>The Second Reich was what could be considered the most prosperous time of Germany. Under imperial rule, German science and business flourished. Explore this world of many wonders.</p>
</header>
<div class="stats">
<div class="stat"><b>1871</b><span>Empire proclaimed at Versailles</span></div>
<div class="stat"><b>41M → 67M</b><span>Population, 1871 to c. 1913</span></div>
<div class="stat"><b>1883</b><span>First national health insurance</span></div>
<div class="stat"><b>1918</b><span>Abdication of the Kaiser</span></div>
</div>
<main>{body}</main>
<footer>Figures are approximate. Text released under CC BY 4.0.<br><a class="btn top" href="#top">Back to top</a></footer>
<script>
const links=[...document.querySelectorAll("nav .btn")];
function update(){{
  let cur=links[0];
  const line=window.innerHeight*0.35;
  for(const l of links){{
    if(l.dataset.t==="top")continue;
    if(document.getElementById(l.dataset.t).getBoundingClientRect().top<=line)cur=l;
  }}
  if(window.innerHeight+window.scrollY>=document.body.scrollHeight-4)cur=links[links.length-1];
  links.forEach(l=>l.classList.toggle("on",l===cur));
}}
addEventListener("scroll",update,{{passive:true}});
addEventListener("resize",update);
update();
</script>
</body>
</html>"""
(ROOT / "index.html").write_text(page, encoding="utf-8")
print("Wrote index.html")
