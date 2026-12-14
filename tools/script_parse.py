"""Parse an episode script.md into sections, sentences and visual cues.

Script format (see docs/voiceover-guide.md):

    # Episode title
    ## [S1] Section name
    ::flash attractor
    Spoken sentence one. Spoken sentence two.

Lines starting with '#', '::' or '>' and HTML comments are not spoken.
A '::flash <kind>' line attaches a flash to the next spoken sentence.
A '::visual <id> | description' line starts that animated visual on the next spoken
sentence (drawn by the episode's code/visuals.py; see episodes/ep001-*/visuals.md).
Citation markers like [1] or [^2] are stripped from the spoken text.
"""
import json
import re
import sys

SENT_SPLIT = re.compile(r'(?<=[.!?])["”’)]?\s+(?=[A-Z0-9“"(])')
CITE = re.compile(r'\s*\[\^?\d+(?:[,\-–]\s*\d+)*\]')


def parse(path):
    text = open(path, encoding='utf-8').read()
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    title = None
    sections = []
    pending_flash = None
    pending_visual = None
    para = []

    def flush():
        nonlocal para, pending_flash, pending_visual
        if not para:
            return
        if not sections:
            sections.append({'id': 'S0', 'name': 'Opening', 'sentences': []})
        body = CITE.sub('', ' '.join(para)).strip()
        for i, s in enumerate(SENT_SPLIT.split(body)):
            s = s.strip()
            if not s:
                continue
            item = {'text': s}
            if pending_flash and i == 0:
                item['flash'] = pending_flash
                pending_flash = None
            if pending_visual and i == 0:
                item['visual'] = pending_visual
                pending_visual = None
            sections[-1]['sentences'].append(item)
        para = []

    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith('# ') and title is None:
            title = line[2:].strip()
            continue
        m = re.match(r'##\s*\[(\w+)\]\s*(.*)', line)
        if m:
            flush()
            sections.append({'id': m.group(1), 'name': m.group(2).strip(), 'sentences': []})
            continue
        if line.startswith('::flash'):
            flush()
            parts = line.split(maxsplit=1)
            pending_flash = parts[1].strip() if len(parts) > 1 else 'auto'
            continue
        if line.startswith('::visual'):
            flush()
            body = line[len('::visual'):].strip()
            pending_visual = body.split('|')[0].strip() or None
            continue
        if not line or line.startswith('#') or line.startswith('::') or line.startswith('>'):
            flush()
            continue
        para.append(line)
    flush()
    sections = [s for s in sections if s['sentences']]
    return {'title': title, 'sections': sections}


def word_count(parsed):
    return sum(len(s['text'].split()) for sec in parsed['sections'] for s in sec['sentences'])


if __name__ == '__main__':
    p = parse(sys.argv[1])
    print(json.dumps(p, indent=2, ensure_ascii=False))
    print('words:', word_count(p), file=sys.stderr)
