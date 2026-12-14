"""Line up a recorded voiceover with the episode script.

Works without any speech-recognition model. It relies on the recording
protocol in docs/voiceover-guide.md:
  * a pause of about 2 seconds between script sections ([S1], [S2], ...)
  * normal short pauses between sentences

Steps:
  1. ffmpeg silencedetect finds every pause.
  2. The longest pauses become the section boundaries (one fewer than the
     number of sections). If the long pauses don't match the section count,
     it says so and picks the N-1 longest.
  3. Inside each section, sentences get time in proportion to their word
     count, and each boundary snaps to the nearest short pause.

Outputs: timings.json (sections, sentences, flash cues with start/end in
seconds) and captions.srt (one caption per sentence, long ones split).

Usage:
  python tools/align_voiceover.py episodes/ep001-x/script.md voice.wav \
      --out episodes/ep001-x/transcript
"""
import argparse
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_parse import parse  # noqa: E402


def duration(path):
    out = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
        capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def silences(path, noise_db=-38, min_len=0.22):
    proc = subprocess.run(
        ['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af',
         f'silencedetect=noise={noise_db}dB:d={min_len}', '-f', 'null', '-'],
        capture_output=True, text=True)
    starts, out = [], []
    for line in proc.stderr.splitlines():
        m = re.search(r'silence_start: ([\d.]+)', line)
        if m:
            starts.append(float(m.group(1)))
        m = re.search(r'silence_end: ([\d.]+)', line)
        if m and starts:
            s = starts.pop()
            out.append((s, float(m.group(1))))
    return out


def fmt_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def split_caption(text, max_chars=84):
    if len(text) <= max_chars:
        return [text]
    words, parts, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > max_chars:
            parts.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        parts.append(cur)
    return parts


def align(script_path, audio_path, section_gap=1.2, noise_db=-38):
    parsed = parse(script_path)
    sections = parsed['sections']
    total = duration(audio_path)
    sil = silences(audio_path, noise_db=noise_db)
    warnings = []

    # speech starts after any leading silence, ends before trailing silence
    speech_start = sil[0][1] if sil and sil[0][0] <= 0.05 else 0.0
    speech_end = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    inner = [s for s in sil if s[0] > speech_start + 0.01 and s[1] < speech_end - 0.01]

    need = len(sections) - 1
    long_gaps = [s for s in inner if s[1] - s[0] >= section_gap]
    if need > 0:
        if len(long_gaps) != need:
            warnings.append(
                f'Expected {need} section pauses of {section_gap}s or more, found {len(long_gaps)}. '
                'Using the longest pauses instead; check timings.json.')
            long_gaps = sorted(inner, key=lambda s: s[1] - s[0], reverse=True)[:need]
            if len(long_gaps) < need:
                raise SystemExit('Not enough pauses to find the section breaks. '
                                 'Leave about 2 seconds between sections.')
        boundaries = sorted(long_gaps)
    else:
        boundaries = []

    spans = []
    cur = speech_start
    for g in boundaries:
        spans.append((cur, g[0]))
        cur = g[1]
    spans.append((cur, speech_end))

    out_sections, captions, flashes, visuals = [], [], [], []
    for sec, (a, b) in zip(sections, spans):
        sents = sec['sentences']
        words = [max(1, len(s['text'].split())) for s in sents]
        tot_w = sum(words)
        short = [s for s in inner if s[0] >= a and s[1] <= b]
        times, t = [], a
        acc = 0
        for i, w in enumerate(words):
            acc += w
            if i == len(words) - 1:
                end = b
            else:
                guess = a + (b - a) * acc / tot_w
                # snap to the nearest pause within 1.5 s, if any
                near = [s for s in short if abs((s[0] + s[1]) / 2 - guess) < 1.5 and s[0] > t]
                end = min(near, key=lambda s: abs((s[0] + s[1]) / 2 - guess))[0] if near else guess
            times.append((t, end))
            if i < len(words) - 1:
                nxt = [s for s in short if abs(s[0] - end) < 1e-6]
                t = nxt[0][1] if nxt else end
        out_sents = []
        for s, (ts, te) in zip(sents, times):
            item = {'text': s['text'], 'start': round(ts, 3), 'end': round(te, 3)}
            if 'flash' in s:
                item['flash'] = s['flash']
                flashes.append({'kind': s['flash'], 'at': round(ts, 3), 'section': sec['id']})
            if 'visual' in s:
                item['visual'] = s['visual']
                visuals.append({'id': s['visual'], 'at': round(ts, 3), 'section': sec['id']})
            out_sents.append(item)
            pieces = split_caption(s['text'])
            span = te - ts
            plen = sum(len(p) for p in pieces)
            pt = ts
            for p in pieces:
                pe = pt + span * len(p) / plen
                captions.append((pt, pe, p))
                pt = pe
        out_sections.append({'id': sec['id'], 'name': sec['name'], 'start': round(a, 3),
                             'end': round(b, 3), 'sentences': out_sents})

    return {
        'title': parsed['title'], 'audio': os.path.basename(audio_path),
        'duration': round(total, 3), 'speech_start': round(speech_start, 3),
        'speech_end': round(speech_end, 3), 'sections': out_sections,
        'flashes': flashes, 'visuals': visuals, 'warnings': warnings,
    }, captions


def write_srt(captions, path):
    with open(path, 'w', encoding='utf-8') as f:
        for i, (a, b, text) in enumerate(captions, 1):
            f.write(f'{i}\n{fmt_srt(a)} --> {fmt_srt(b)}\n{text}\n\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('script')
    ap.add_argument('audio')
    ap.add_argument('--out', default='.')
    ap.add_argument('--section-gap', type=float, default=1.2,
                    help='shortest pause (s) that counts as a section break')
    ap.add_argument('--noise-db', type=float, default=-38)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    timings, caps = align(args.script, args.audio, args.section_gap, args.noise_db)
    with open(os.path.join(args.out, 'timings.json'), 'w', encoding='utf-8') as f:
        json.dump(timings, f, indent=2, ensure_ascii=False)
    write_srt(caps, os.path.join(args.out, 'captions.srt'))
    for w in timings['warnings']:
        print('WARNING:', w, file=sys.stderr)
    print(f"Aligned {len(timings['sections'])} sections, {len(caps)} captions, "
          f"{len(timings['flashes'])} flashes over {timings['duration']:.1f}s")


if __name__ == '__main__':
    main()
