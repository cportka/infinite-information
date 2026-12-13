# One-time setup to render on a Mac

The full render runs on your Mac (about 30 minutes for a 10-minute episode, a bit
faster on Apple silicon). Claude makes and checks everything else in the cloud.

1. Install Homebrew if you don't have it: https://brew.sh
2. In Terminal:
   ```
   brew install ffmpeg python git
   git clone https://github.com/cportka/infinite-information.git
   cd infinite-information
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python3 tools/selftest.py
   ```
   The self-test should end with `SELFTEST PASSED`.

## Each week
```
cd infinite-information
git pull
source .venv/bin/activate
# copy your recording into episodes/epNNN-slug/audio/voice.wav
python3 tools/build_episode.py episodes/epNNN-slug
```
The video is at `episodes/epNNN-slug/renders/final.mp4`, the shorts in `shorts/`,
captions in `transcript/captions.srt`.
