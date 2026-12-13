"""Make the public transcript (HTML) from script.md and research/sources.md.

The HTML is what Claude uploads to Google Drive as the transcript Google Doc;
Drive's PDF export of that Doc is saved as transcript/transcript.pdf.
Also writes transcript/spoken.txt (clean spoken text for the ElevenLabs backup).
Cue lines, notes and comments are dropped; citation markers stay as [n]
and link to the numbered source list. If timings.json exists, each section
gets its timestamp (so readers can jump to it in the video).

  python tools/make_transcript.py episodes/ep001-the-hat
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_parse import parse  # noqa: E402


def stamp(t):
    t = int(t)
    return f'{t // 60}:{t % 60:02d}'


def build(ep):
    raw = open(os.path.join(ep, 'script.md'), encoding='utf-8').read()
    raw = re.sub(r'<!--.*?-->', '', raw, flags=re.S)
    tpath = os.path.join(ep, 'transcript', 'timings.json')
    starts = {}
    if os.path.exists(tpath):
        starts = {s['id']: s['start'] for s in json.load(open(tpath))['sections']}
    title, body, para = 'Transcript', [], []

    def flush():
        if para:
            text = html.escape(' '.join(para))
            text = re.sub(r'\[\^?(\d+)\]', r'<sup>[\1]</sup>', text)
            body.append(f'<p>{text}</p>')
            para.clear()

    for line in raw.splitlines():
        s = line.strip()
        if s.startswith('# ') and title == 'Transcript':
            title = s[2:].strip()
            continue
        m = re.match(r'##\s*\[(\w+)\]\s*(.*)', s)
        if m:
            flush()
            ts = f' ({stamp(starts[m.group(1)])})' if m.group(1) in starts else ''
            body.append(f'<h2>{html.escape(m.group(2))}{ts}</h2>')
            continue
        if not s or s.startswith(('::', '>', '#')):
            flush()
            continue
        para.append(s)
    flush()

    src = open(os.path.join(ep, 'research', 'sources.md'), encoding='utf-8').read()
    src = src.split('## Checked but not used')[0]
    items = re.findall(r'^\s*(\d+)\.\s+(.+)$', src, flags=re.M)
    refs = []
    for n, txt in items:
        t = html.escape(txt.strip())
        t = re.sub(r'\*(.+?)\*', r'<i>\1</i>', t)
        t = re.sub(r'(https?://\S+)', r'<a href="\1">\1</a>', t)
        refs.append(f'<p>[{n}] {t}</p>')

    doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>body{{font-family:Georgia,serif;font-size:12pt;line-height:1.5}}
h1{{font-size:22pt}} h2{{font-size:14pt;margin-top:18pt}} sup{{font-size:8pt}}</style></head><body>
<h1>{html.escape(title)}</h1>
<p><i>Infinite Information. Full transcript with sources.</i></p>
{''.join(body)}
<h2>Sources</h2>
{''.join(refs)}
</body></html>'''
    # plain spoken text, for the ElevenLabs backup (2 s breaks between sections)
    spoken = []
    for sec in parse(os.path.join(ep, 'script.md'))['sections']:
        spoken.append(' '.join(s['text'] for s in sec['sentences']))
    open(os.path.join(ep, 'transcript', 'spoken.txt'), 'w', encoding='utf-8').write(
        '\n\n<break time="2s" />\n\n'.join(spoken) + '\n')

    out = os.path.join(ep, 'transcript', 'transcript.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)
    return out


if __name__ == '__main__':
    print(build(sys.argv[1].rstrip('/')))
