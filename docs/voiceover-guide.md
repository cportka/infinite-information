# Recording the voiceover

The tools line your recording up with the script automatically. They don't use speech
recognition; they use your pauses. So two habits matter:

1. **Pause about 2 seconds between sections.** Each `## [S1]`, `## [S2]` heading in the
   script is a section. A 2-second breath there is how the tools find the sections.
2. **Read the sentences in order, as written.** Small wording changes are fine. If you
   change a sentence a lot, edit script.md to match before the build (or tell Claude).

Everything else is normal: natural short pauses between sentences are fine and help.

## If you flub a line
Pause, then re-read the whole sentence. Before exporting, cut the flub and the extra
pause in Logic so only the good take remains. (Leaving the flub in will put that sentence's
captions slightly off, nothing worse.)

## Format to deliver
- **Best:** WAV, 48 kHz, 24-bit, mono. In Logic: File > Bounce > Project or Section,
  PCM, WAV, 24-bit, 48 kHz, mono if offered (stereo is fine too).
- **Also fine:** MP3 at 320 kbps, 48 kHz, if the WAV is too big to upload.
  Avoid lower-bitrate MP3s: the voice is the centre of the show.
- Name it `voice.wav` (or `voice.mp3`) and put it in the Google Drive folder
  **Infinite Information > Voiceover > epNNN** (Claude makes the folder each week).
- Light processing is welcome (gentle EQ, de-ess, light compression, noise reduction).
  Don't normalise loudly or add music; the build does the final loudness (-14 LUFS) and mix.

## Room and mic
Quiet room, soft surfaces, mic about a hand's width away, slightly off-axis. Record 10
seconds of room silence at the start once in a while so noise reduction has a sample.

## Backup: ElevenLabs
If you can't record a week, paste the clean spoken text from the episode's
`transcript/spoken.txt` into ElevenLabs, generate, and download as WAV or
the highest-quality MP3. Use a 2-second break tag between sections: spoken.txt already has `<break time="2s" />` there.
On upload, answer YES to YouTube's "altered or synthetic content" question only if the
voice could be taken for a real person who didn't say it (cloning your own voice is a
minor use under YouTube's current rules; answer honestly when unsure).
