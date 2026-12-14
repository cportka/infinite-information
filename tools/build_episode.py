"""Build an episode from its folder in one command.

  python tools/build_episode.py episodes/ep001-slug            # full 1080p
  python tools/build_episode.py episodes/ep001-slug --preview  # fast 480p check
  python tools/build_episode.py episodes/ep001-slug --align-only

Looks for the voiceover in <episode>/audio/ (voice.wav, voice.mp3, voice.m4a,
voice.aif or the newest audio file there). Steps:
  1. pad the voice (2 s lead-in, 6 s tail) and convert to 48 kHz
  2. align it to script.md      -> transcript/timings.json, captions.srt
  3. generate the music bed     -> audio/music.wav
  4. render the visuals         -> renders/visuals.mp4
  5. mix and export             -> renders/final.mp4 (or preview.mp4)
  6. cut the shorts in shorts.md -> shorts/*.mp4
Audio and video files are not committed to git (see .gitignore).
"""
import argparse
import glob
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_voiceover  # noqa: E402
import ambient_music  # noqa: E402
import assemble  # noqa: E402
import make_shorts  # noqa: E402
import render_visuals  # noqa: E402

LEAD, TAIL = 2.0, 6.0
AUDIO_EXT = ('.wav', '.mp3', '.m4a', '.aif', '.aiff', '.flac')


def find_voice(ep, given=None):
    if given:
        return given
    adir = os.path.join(ep, 'audio')
    for name in ('voice.wav', 'voice.mp3', 'voice.m4a', 'voice.aif', 'voice.aiff', 'voice.flac'):
        p = os.path.join(adir, name)
        if os.path.exists(p):
            return p
    cands = [p for p in glob.glob(os.path.join(adir, '*'))
             if p.lower().endswith(AUDIO_EXT) and not os.path.basename(p).startswith(('music', 'voice_padded'))]
    if not cands:
        raise SystemExit(f'No voiceover found in {adir}. Put the recording there as voice.wav.')
    return max(cands, key=os.path.getmtime)


def step(msg):
    print(f'\n== {msg}', flush=True)


def build(ep, voice=None, preview=False, align_only=False, skip_shorts=False):
    t0 = time.time()
    for d in ('audio', 'renders', 'transcript', 'shorts'):
        os.makedirs(os.path.join(ep, d), exist_ok=True)
    src = find_voice(ep, voice)
    padded = os.path.join(ep, 'audio', 'voice_padded.wav')
    step(f'Preparing voice from {os.path.basename(src)}')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af',
                    f'aresample=48000,adelay={int(LEAD * 1000)}:all=1,apad=pad_dur={TAIL}',
                    '-ac', '1', '-c:a', 'pcm_s24le', padded], check=True)

    step('Aligning voice to script')
    timings, caps = align_voiceover.align(os.path.join(ep, 'script.md'), padded)
    tdir = os.path.join(ep, 'transcript')
    json.dump(timings, open(os.path.join(tdir, 'timings.json'), 'w'), indent=2, ensure_ascii=False)
    align_voiceover.write_srt(caps, os.path.join(tdir, 'captions.srt'))
    for w in timings['warnings']:
        print('WARNING:', w)
    print(f"  {len(timings['sections'])} sections, {len(caps)} captions, "
          f"{len(timings['flashes'])} flashes, {len(timings.get('visuals', []))} visuals, {timings['duration']:.1f}s")
    if align_only:
        return

    style = json.load(open(os.path.join(ep, 'style.json')))
    dur = timings['duration']
    music = os.path.join(ep, 'audio', 'music.wav')
    step('Generating music')
    ambient_music.write_wav(music, ambient_music.generate(style, dur))

    w, h = (854, 480) if preview else (1920, 1080)
    vis = os.path.join(ep, 'renders', 'visuals.mp4')
    step(f'Rendering visuals at {w}x{h}')
    ov = render_visuals.load_overlay(ep, timings, w, h, style)
    if ov is not None:
        print(f"  with {len(timings['visuals'])} animated visuals from code/visuals.py")
    render_visuals.render(style, timings, vis, w, h, 24, crf=23 if preview else 20, overlay=ov)

    out = os.path.join(ep, 'renders', 'preview.mp4' if preview else 'final.mp4')
    step('Mixing and exporting')
    assemble.assemble(vis, padded, music, out, os.path.join(tdir, 'captions.srt'),
                      music_db=float(style.get('music', {}).get('level_db', -20)))
    os.remove(vis)
    print(f'  -> {out}')

    if not skip_shorts and os.path.exists(os.path.join(ep, 'shorts.md')):
        step('Cutting shorts')
        make_shorts.make(ep, preview)
    print(f'\nDone in {(time.time() - t0) / 60:.1f} min')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('episode')
    ap.add_argument('--voice')
    ap.add_argument('--preview', action='store_true')
    ap.add_argument('--align-only', action='store_true')
    ap.add_argument('--skip-shorts', action='store_true')
    a = ap.parse_args()
    build(a.episode.rstrip('/'), a.voice, a.preview, a.align_only, a.skip_shorts)


if __name__ == '__main__':
    main()
