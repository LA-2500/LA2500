#!/usr/bin/env python3
"""docs/manual/manual.html and docs/quickstart.html -> one-file HTML and PDF.
usage: build_docs.py OUT_DIR      (Microsoft Edge prints; needs pypdfium2 for the page numbers)

{{shot:name|caption}} embeds docs/img/name.png; the swing tables are calculated from the rules."""
import base64, html, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDGE = "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
SP = [50, 54, 58, 63, 67, 71]
M60 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 6, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12]   # 1/16, 50..75


def swing(kind, s, g):
    if kind == 'MPC3000': return ((s - 50) * g + 25) // 50
    if kind == 'MPC60': return (M60[s - 50] * g + 12) // 24
    if kind == 'MPC2000': return (s - 50) * g // 50
    return 2 * next((k for k, v in enumerate(SP) if v >= s), 5) * g // 24


def swing_table(g):
    out = ''
    for r in (range(50, 63), range(63, 76)):
        out += '<table class="sw"><tr><th>Swing %</th>' + ''.join('<th class="n">%d</th>' % s for s in r) + '</tr>'
        for k in ('MPC3000', 'MPC2000', 'MPC60', 'SP-1200'):
            out += '<tr><td>%s</td>' % k + ''.join('<td class="n">%d</td>' % swing(k, s, g) for s in r) + '</tr>'
        out += '</table>'
    return out


def build(src, pages):
    t = src.read_text(encoding='utf-8')
    t = t.replace('@@CSS@@', (ROOT / 'docs/manual/manual.css').read_text()).replace('@@SWING16@@', swing_table(24)).replace('@@SWING8@@', swing_table(48))
    ch = re.findall(r'<h1 class="chapter" id="(\w+)"><small>([^<]+)</small>([^<]+)</h1>', t)
    t = t.replace('@@TOC@@', '<ol>' + ''.join('<li><a href="#%s">%s: %s</a><span class="dots"></span><span class="pg">%s</span></li>' % (i, n, x, pages.get(i, '')) for i, n, x in ch) + '</ol>')

    def fig(m):
        b = base64.b64encode((ROOT / 'docs/img' / (m[1] + '.png')).read_bytes()).decode()
        return '<figure><img src="data:image/png;base64,%s" alt="%s"><figcaption>%s</figcaption></figure>' % (b, html.escape(m[2]), m[2])
    t = re.sub(r'\{\{shot:(\w+)\|([^}]*)\}\}', fig, t)
    assert '@@' not in t and '{{' not in t
    return t, ch


def win(p): return subprocess.run(['wslpath', '-w', str(p)], capture_output=True, text=True, check=True).stdout.strip()


def pdf(h, p):
    p.unlink(missing_ok=True)
    subprocess.run([EDGE, '--headless', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=' + win(p), 'file:///' + win(h).replace('\\', '/')], capture_output=True, timeout=90)
    assert p.exists(), 'no PDF'


def main():
    import pypdfium2
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for src, name in ((ROOT / 'docs/quickstart.html', 'LA2500-Quick-Start'), (ROOT / 'docs/manual/manual.html', 'LA2500-Manual-v2.3')):
        h, p, pages = out / (name + '.html'), out / (name + '.pdf'), {}
        for _ in range(2):
            t, ch = build(src, pages); h.write_text(t, encoding='utf-8'); pdf(h, p)
            doc = pypdfium2.PdfDocument(str(p)); text = [doc[i].get_textpage().get_text_range() for i in range(len(doc))]
            if not ch: break
            for i, n, x in ch:
                pages[i] = next(k + 1 for k, v in enumerate(text) if k > 1 and n.upper() in [l.strip().upper() for l in v.splitlines()[:3]])
        print(name, len(doc), 'pages', pages)


if __name__ == '__main__':
    main()
