# Post-production chain

Stage 4. The clips are locked; this is everything between a folder of clips and a delivered film.
Scene-level problems belong in `revision-playbook.md` - by this point you are past re-rolling.

Order matters: assemble → strip music → place dialogue → score → master.

## Contents
- [Assemble](#assemble)
- [Stripping the generated music](#stripping-the-generated-music)
- [Dialogue and ADR](#dialogue-and-adr)
- [Ducking music under dialogue](#ducking-music-under-dialogue)
- [Choosing music by measurement](#choosing-music-by-measurement)
- [Beat-syncing music to the cuts](#beat-syncing-music-to-the-cuts)
- [Mastering and delivery](#mastering-and-delivery)

---

## Assemble

If every clip came from the same model at the same settings, they share codec
parameters and can be concatenated **losslessly** — no re-encode, no generation loss:

```bash
printf "file 'S1.mp4'\nfile 'S2.mp4'\n..." > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy FINAL.mp4
```

Verify first with `ffprobe` that width, height, frame rate, pixel format and audio
sample rate match across all clips.

One quirk: concatenation can leave a container timebase claiming an absurd frame rate
(e.g. `r_frame_rate=120/1`). Check `avg_frame_rate` and the actual frame count instead
— editors read those. Audio may also land at an odd sample rate; normalise to 48 kHz
for delivery.

---

## Stripping the generated music

Video models add music you cannot prompt away. Demucs separates it — but **naively
dropping the musical stems deletes the sound effects too**, because Demucs is trained
on music, not on film audio.

```bash
ffmpeg -i film.mp4 -vn -ac 2 -ar 44100 -c:a pcm_s16le raw.wav
python -m demucs -n htdemucs_6s -o . --filename "{stem}.{ext}" raw.wav
```

Use **htdemucs_6s** (six stems: drums, bass, other, guitar, piano, vocals) rather than
the four-stem default — the extra melodic stems pull musical content out of `other`,
leaving it cleaner for room tone.

**Then diagnose before you subtract.** Measure per-second RMS of each stem and read
the *shape*:

- **Music is continuous** — steady energy across a long span with little variation.
- **SFX are events** — silence punctuated by spikes.

On one film, `drums` was silent through three whole scenes and spiked only during
walking and ice — those spikes were footsteps and ice cubes, not percussion. Dropping
drums would have deleted exactly the sound the director had praised. The music was
sitting in `other` at a dead-flat −38 dB.

So: identify the flat stem, keep the spiky ones. If music and SFX share a stem, duck
that stem with a time-varying gain over the affected span rather than removing it:

```bash
ffmpeg -i other.wav -af "volume='if(lt(t,2.2),0.05, if(lt(t,3.0),0.05+0.95*(t-2.2)/0.8, 1))':eval=frame" ducked.wav
```

Verify the transients survived by measuring them before and after.

---

## Dialogue and ADR

Generated speech is usually replaced by locked TTS takes. Two things to get right:

**Fit.** Measure the line and the cut. If a 2.28 s line has to sit in a 2.17 s cut, it
does not fit — and trimming pauses destroys naturalness. **Pre-lap instead**: start
the line ~0.15 s before the cut so it begins over the tail of the previous shot. This
is standard practice and inaudible.

**Placement against picture.** Before committing a timestamp, check what is actually
on screen there. Detect the scene cuts, and where a specific action matters (a button
press, a screen waking) find it by measuring the image:

```bash
# find the frame where a screen lights: sample brightness/saturation densely
ffmpeg -ss 14.10 -t 1.75 -i film.mp4 -vf "fps=24,scale=160:90" f%03d.png
```
Then read the frames for the jump. On one film this located a screen bloom at 14.89 s,
which anchored the whole music transition.

Arithmetic beats intuition here: if line A ends at 17.4 s and line C must be heard by
27.7 s, and line B is 8.3 s long, then B does not fit in the gap — say so and propose
moving both, rather than placing B over A.

---

## Ducking music under dialogue

Build a dialogue-only key track (silence plus the lines at their final positions),
then sidechain the music against it:

```
[music][key]sidechaincompress=threshold=0.02:ratio=9:attack=12:release=380:makeup=1
```

The music pulls back whenever anyone speaks and recovers between phrases. This is what
lets a midrange-heavy track sit under dialogue.

Layer a manual volume envelope on top for structural moments — dropping the bed at a
deliberate silence, lifting it at a payoff:

```
volume='if(lt(t,15.5),0.30, if(lt(t,17.4),0.14, if(lt(t,27.4),0.20, 0.55)))':eval=frame
```

---

## Choosing music by measurement

Auditioning by vibe is slow and produced five rejected tracks on one film. Two
measurements narrow the field fast:

**Build** — dB rise across the window you actually need. Slice the track into
candidate 25-second windows and compare first-half to second-half RMS. A track that
measures +9 dB will lift an ending; one that measures +1.5 dB is a loop and will
flatten it.

**Midrange share** — percentage of spectral energy in 300–3000 Hz, the band dialogue
occupies. Lower is better when someone talks over it. 30–40% sits under dialogue
comfortably; 80% will fight it even with ducking.

Also useful: **onset density** in the first seconds (is there a beat from the top?)
and the **level at the entry point** (does it arrive with presence or creep in?).

---

## Beat-syncing music to the cuts

**AI-generated films sit on no musical grid.** Clip durations are chosen by the model,
so intervals like 1.54 / 2.17 / 3.38 / 4.33 s share no common divisor. No track will
ever sync by luck — which is why music can feel wrong even when the mood is right.

The fix is to find the tempo that fits, then bend the track to it:

1. **Scan tempos against the structural cuts** (not every cut — the 4–6 that carry
   story). For each BPM and phase, compute how far each cut sits from the nearest
   beat. On one film 119.25 BPM put a beat within **48 ms** of every key cut; nothing
   else came under 70 ms.
2. **Time-stretch** a chosen track to that tempo with `atempo`. Under ~2% is inaudible,
   so any track within a couple of BPM is usable.
3. **Phase-lock it** — detect the track's own beat grid, then delay it so its beats
   land on the film's grid.

`scripts/sync_track.py` does steps 2 and 3:

```bash
python scripts/sync_track.py <track.mp3> <native_bpm> <entry_seconds> <out.wav>
```

It prints the delay to place the file at and the per-cut error. Edit `TARGET`,
`FILM_PHASE` and the cut list at the top for a new film.

This makes track selection cheap: any track can be locked to the grid, so the only
remaining question is whether the director likes how it sounds.

---

## Mastering and delivery

Master the full mix to **−14 LUFS** with a true peak ceiling around −1.5 dB — YouTube's
normalisation target.

```
amix=inputs=N:normalize=0,alimiter=limit=0.97,loudnorm=I=-14:TP=-1.5:LRA=11
```

While the score is still being chosen, leave the dialogue-and-SFX mix quieter
(≈ −18 LUFS) so there is headroom for music; master once at the end.

Verify before delivering:

```bash
ffmpeg -i final.mp4 -af ebur128=framelog=quiet -f null - 2>&1 | grep -A4 "Integrated"
ffmpeg -i final.mp4 -af volumedetect -f null - 2>&1 | grep max_volume
```

Upscaling happens last, on the finished film — one pass, rather than paying a
per-second premium on every clip.
