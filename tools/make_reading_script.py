"""Make a clean reading script from a production script.

Keeps only the spoken words: no visual cues, flashes, source markers or comments.
Sections are numbered, with a pause mark between them, and paragraphs stay short
so the script can be read aloud straight through.

  python tools/make_reading_script.py episodes/ep001-slug   -> <episode>/reading-script.md
"""
import os
import re
import sys


def clean(text):
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    return text


def build(ep):
    src = open(os.path.join(ep, 'script.md'), encoding='utf-8').read()
    src = clean(src)
    title = re.search(r'^# (.+)$', src, re.M).group(1).strip()
    parts = re.split(r'^## \[(S\d+)\]\s*(.*)$', src, flags=re.M)
    out = [f'# {title}', '',
           'Reading script. Only the words to say. Leave about two seconds of silence at each',
           '"pause" line, so the animations can line up with your voice.', '']
    n = 0
    for i in range(1, len(parts), 3):
        name, body = parts[i + 1].strip(), parts[i + 2]
        n += 1
        paras = []
        for para in re.split(r'\n\s*\n', body):
            lines = [l for l in para.splitlines() if l.strip() and not l.lstrip().startswith('::')]
            if not lines:
                continue
            t = ' '.join(l.strip() for l in lines)
            t = re.sub(r'\s*\[\d+\]', '', t)
            t = re.sub(r'\s{2,}', ' ', t).strip()
            paras.append(t)
        if n > 1:
            out += ['— pause —', '']
        out += [f'## {n}. {name}', '']
        for t in paras:
            out += [t, '']
    words = sum(len(l.split()) for l in out[5:] if l and not l.startswith(('#', '—')))
    out.insert(4, f'About {words} words, roughly {round(words / 140)} minutes at an easy pace.')
    out.insert(4, '')
    dst = os.path.join(ep, 'reading-script.md')
    open(dst, 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')
    return dst, words


if __name__ == '__main__':
    d, w = build(sys.argv[1].rstrip('/'))
    print(f'{d}: {w} words')
