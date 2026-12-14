"""Erzeugt eine HTML-Seite mit Kopier-Knöpfen für Einsetz-Schritte.
Aufruf: python -I kopierseite.py ziel.html schritte.json
schritte.json: {"titel": "...", "schritte": [{"titel": "...", "text": "Erklärung (HTML erlaubt)", "bloecke": [{"name": "...", "code": "..."}]}]}
"""
import html, json, sys
ziel, quelle = sys.argv[1], sys.argv[2]
d = json.load(open(quelle, encoding="utf-8"))
teile = []
n = 0
for s in d["schritte"]:
    teile.append('<section><h2>%s</h2><div class="txt">%s</div>' % (html.escape(s["titel"]), s.get("text", "")))
    for b in s.get("bloecke", []):
        n += 1
        teile.append('<div class="blk"><div class="kopf"><span>%s</span><span class="info">%d Zeichen</span><button onclick="kop(%d,this)">Kopieren</button></div><textarea id="b%d" readonly spellcheck="false">%s</textarea></div>'
                     % (html.escape(b["name"]), len(b["code"]), n, n, html.escape(b["code"])))
    teile.append('</section>')
seite = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>%s</title><style>
body{font-family:Segoe UI,Arial,sans-serif;margin:24px auto;max-width:1100px;background:#f4f5f9;color:#1b1b2f}
h1{color:#17148f;font-size:24px}h2{color:#17148f;font-size:19px;margin:0 0 8px}
section{background:#fff;border-radius:10px;padding:16px 20px;margin:0 0 16px;box-shadow:0 1px 3px #0002}
.txt{font-size:14px;line-height:1.5}.txt code{background:#eef;padding:1px 4px;border-radius:3px}
.blk{margin:10px 0}.kopf{display:flex;gap:12px;align-items:center;font-weight:600;font-size:14px;margin-bottom:4px}
.info{color:#777;font-weight:400}button{margin-left:auto;background:#17148f;color:#fff;border:0;border-radius:6px;padding:8px 18px;font-size:14px;cursor:pointer}
button.ok{background:#1a7f37}textarea{width:100%%;height:110px;font-family:Consolas,monospace;font-size:12px;border:1px solid #ccd;border-radius:6px;padding:8px;box-sizing:border-box;white-space:pre;background:#fafbff}
</style></head><body><h1>%s</h1>%s<script>
function kop(i,b){var t=document.getElementById('b'+i);t.focus();t.select();var ok=false;
try{navigator.clipboard.writeText(t.value).then(function(){f(b)},function(){document.execCommand('copy');f(b)});ok=true}catch(e){}
if(!ok){document.execCommand('copy');f(b)}}
function f(b){b.textContent='Kopiert ✓';b.className='ok';setTimeout(function(){b.textContent='Kopieren';b.className=''},2500)}
</script></body></html>""" % (html.escape(d["titel"]), html.escape(d["titel"]), "\n".join(teile))
open(ziel, "w", encoding="utf-8").write(seite)
print("ok", ziel, n, "Blöcke")
