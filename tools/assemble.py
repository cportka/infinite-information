"""Mix voice and music under the visuals and export the final video.

  * music is ducked under the voice (sidechain compression)
  * the mix is normalised to about -14 LUFS (YouTube's playback level)
  * H.264 video + AAC 320k audio, captions added as a soft subtitle track

Usage:
  python tools/assemble.py --visuals v.mp4 --voice voice.wav --music music.wav \
      --captions captions.srt --out final.mp4 [--voice-offset 2.0]
"""
import argparse
import subprocess


def _duration(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', path], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def assemble(visuals, voice, music, out, captions=None, voice_offset=0.0, music_db=-20):
    delay_ms = int(voice_offset * 1000)
    fc = (
        f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={delay_ms}|{delay_ms},'
        f'apad,asplit=2[vo][vkey];'
        f'[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={music_db}dB[mu];'
        f'[mu][vkey]sidechaincompress=threshold=0.02:ratio=8:attack=40:release=600[duck];'
        f'[vo][duck]amix=inputs=2:normalize=0:duration=first,'
        f'loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    )
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', visuals, '-i', voice, '-i', music]
    if captions:
        cmd += ['-i', captions]
    cmd += ['-filter_complex', fc, '-map', '0:v', '-map', '[a]']
    if captions:
        cmd += ['-map', '3:s', '-c:s', 'mov_text', '-metadata:s:s:0', 'language=eng']
    # length comes from the visuals; -shortest would also stop at the last
    # caption, which cut off the last words and the music tail
    cmd += ['-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000',
            '-t', f'{_duration(visuals):.3f}', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--visuals', required=True)
    ap.add_argument('--voice', required=True)
    ap.add_argument('--music', required=True)
    ap.add_argument('--captions')
    ap.add_argument('--out', required=True)
    ap.add_argument('--voice-offset', type=float, default=0.0)
    ap.add_argument('--music-db', type=float, default=-20)
    a = ap.parse_args()
    assemble(a.visuals, a.voice, a.music, a.out, a.captions, a.voice_offset, a.music_db)


if __name__ == '__main__':
    main()
