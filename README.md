# Infinite Information

A weekly, calm, carefully sourced video essay about new frontiers in math, science,
physics, art, psychiatry, psychology and music. Dreamlike generative visuals, original
ambient music, Chris's voice, and a full transcript with sources for every episode.

This repo is the production system: the plan for each week, every episode's research,
script and code, and the tools that turn a recorded voiceover into a finished video.

## How a week works
See [docs/weekly-cycle.md](docs/weekly-cycle.md). In short:
Sunday Claude writes 20 topic ideas and Chris picks one, Monday Claude researches and
drafts, Tuesday Chris reviews the script, Wednesday Chris
records, Wednesday/Thursday Claude builds everything else, Thursday Chris renders and
watches, Friday Chris publishes. [TODO.md](TODO.md) always says what is next and whose it is.

## Where things live
| Path | What |
|---|---|
| `TODO.md` | The running to-do list, split into Chris and Claude |
| `EPISODES.md` | One short entry per episode: what it was, what worked, what didn't, numbers. Read before planning each new episode |
| `docs/show-bible.md` | What the show is, tone, brand, topic rules |
| `docs/sources-policy.md` | What counts as a source and how claims are checked |
| `docs/voiceover-guide.md` | How to record so the tools can line the voice up with the script |
| `docs/weekly-cycle.md` | The day-by-day rhythm |
| `docs/style-log.md` | How the visual and music style evolves, episode by episode |
| `docs/setup-mac.md` | One-time setup to render on a Mac |
| `topics/YYYY-MM-DD.md` | Each Sunday's list of 20 topic ideas, with Chris's pick |
| `topics/backlog.md` | Ideas that carry over, ranked |
| `episodes/_template/` | Copied for each new episode |
| `episodes/epNNN-slug/` | One folder per episode: script, research, code, transcript PDF, packaging |
| `tools/` | The pipeline (Python + ffmpeg, no paid services) |

## Build an episode
```
python3 tools/build_episode.py episodes/ep001-slug --preview   # quick 480p check
python3 tools/build_episode.py episodes/ep001-slug             # full 1080p + shorts
```
Put the voiceover in `episodes/<episode>/audio/voice.wav` first. Audio and video files
stay on your computer and are never committed (see `.gitignore`).

Check the pipeline any time with `python3 tools/selftest.py` (uses a fake voice).
