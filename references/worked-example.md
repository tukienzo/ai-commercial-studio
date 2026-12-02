# Worked example

For density and tone. A complete pass through the pipeline on a small film, showing how little
should be on screen and how much should be written down.

---

## What the user brought

> *"Something about a watchmaker finishing a watch really late at night. That's it, that's the
> feeling I want."*

That is the right amount of input. A premise and a feeling. Everything below is refinement, not
invention - the watchmaker, the lateness and the finishing are all theirs.

---

## Gate 1 - the concept

```
WORKING TITLE    "The Last Turn"
PREMISE          An old watchmaker works past midnight on a movement he has almost
                 finished, and the last component will not seat - until it does.
EMOTIONAL SHAPE  0s    absorbed    - we are inside his concentration
                 mid   thwarted    - the part will not go, and his hands are tired
                 end   released    - it seats, and he sits back
THE TURN         0:19 - the component drops into place. Sound falls away for one
                 beat, then the movement starts ticking.
```

Absorbed -> thwarted -> released. Three different words, so it develops. The product is the payoff,
not the subject: the watch is the answer to a problem the film spends nineteen seconds building.

---

## Gate 2 - the element budget

```
CHARACTERS    1   the watchmaker
HERO OBJECTS  3   the movement, the tweezers, the finished watch
LOCATIONS     1   the workshop bench
```

**One character. One room.** No apprentice, no customer, no wife bringing tea, no city outside the
window. Every one of those was considered and cut, and the film is better for each cut - because a
film about concentration cannot afford anything on screen that is not being concentrated on.

The tweezers are a hero object rather than a prop **because they are held for eleven seconds**.
Anything the camera looks at that long gets a sheet.

Everything else in the room - the loupe, the tray, the lamp - lives in the location plate and is
never described separately, because the camera never isolates it.

---

## Gate 3 - the scene sheet

**Five scenes. 28 seconds.**

| ID | Time | Dur | Elements | Internal cuts | Action | Ends on |
|---|---|---|---|---|---|---|
| S1 | 0.0-6.0 | 6.0* | CHAR, LOC, OBJ-movement | 2 - wide, then macro on the loupe | He is already working. The bench, the lamp, the loupe, his hands. | his eye behind the loupe |
| S2 | 6.0-13.0 | 7.0 | CHAR, OBJ-tweezers, OBJ-movement | 3 - macro tweezers, CU face, back to macro | He tries to seat the component. It will not go. | the component slipping free |
| S3 | 13.0-19.0 | 6.0 | CHAR, LOC | 2 - CU face, wide of the bench | He stops. Sets the tweezers down. Sits back. | his hands flat on the bench |
| S4 | 19.0-24.0 | 5.0* | OBJ-movement, OBJ-tweezers | 2 - extreme macro, then wider macro | He tries once more. It seats. **THE TURN** | the movement beginning to tick |
| S5 | 24.0-28.0 | 4.0 | CHAR, LOC, OBJ-watch | 1 - slow wide push | He sits back in the lamplight. The finished watch on the bench. | him still, the room still |

`*` long on purpose - S1 sets the register, S4 is the turn.

**Note what this is not.** It is not eighteen shots. It is five generations, containing ten angles
between them. The cuts that matter most - macro to face and back inside S2 - happen *inside* a
single generation, where they are seamless by construction.

**Note S2 in particular.** Its three moments are roughly two, three and two seconds. As separate
clips that is three generations, three times the cost, two boundaries the model never saw, and six
seconds of generated footage discarded to the four-second floor. As one seven-second generation it
is one price, no waste, and two cuts the model authored itself. **That is the merge rule doing its
job** - and it is why the sheet was written as moments first and grouped into scenes second.

**Note the boundaries.** S2 ends on a macro of a slipping component; S3 opens on his face. S3 ends on
a wide of his hands; S4 opens on an extreme macro. Every boundary is a **contrast** - distance,
subject or height changes across it. None of them tries to continue the previous shot.

---

## Stage 2 - the sheets

Five sheets total: one character, one location, three objects.

**The character sheet** is the fixed three panels - face close-up, full body front, full body back -
on plain grey, flat ambient, identical clothing. Anchors, four of them:

```
REFERENCE - THE WATCHMAKER: seventies, small and spare, close-cropped white hair,
wire-rimmed glasses pushed up onto his forehead, a faded grey work coat over a
collarless shirt, bare forearms. Visible natural skin texture, real ageing, no beauty
filter. Absorbed and unhurried, never theatrical. 100% matches the reference.
```

**The location plate** is shot from a three-quarter angle - the bench running diagonally away, two
walls and the corner visible, the lamp in frame. Straight-on would have given a flat wall and
nowhere for the camera to move.

It is lit deliberately, and that lighting becomes the LIGHT LOCK restated in all five scenes:

```
LIGHT LOCK: the only light in this room comes from two fixed visible sources - the
articulated brass bench lamp directly over the movement, and a dim warm bulb on the
far wall behind him. Everything beyond the bench falls into warm brown shadow that
retains detail and is never crushed to black. No daylight, no window light, no
ceiling light.
```

**The STYLE BLOCK** is then written from that plate and pasted verbatim into all five scene prompts.

---

## Stage 3 - the loop, scene by scene

### S2 in full, as an example

**3.1 Frames.** Four of them, because S2 has three internal cuts:

1. START - macro, the tweezers approaching the movement, his fingers in frame
2. cut 1 - CU, his face behind the loupe, jaw tight
3. cut 2 - back to macro, the component at the edge of its seat
4. END - macro, the component slipping free, the tweezers lifting away

Each built with the character and object sheets attached. Each carries the two clauses that stop a
figure reading as pasted on - *he is inside this light, not in front of it*, and an occluder: the
lamp arm crosses the near corner of frame in the two macros.

**3.2 Board.** The four frames in a labelled strip. The check: cut 2 is not a repeat of the start -
it is closer, and the component has moved. If it were a repeat, the fix would be in the scene sheet.

**3.3 Generate.** One prompt, one generation, seven seconds, three internal cuts, `start_image` and
`end_image` attached, two references, audio on, 480p. Preflight, show the number, get a yes.

**3.4 Verify.** Motion first - do his hands complete an action, does he breathe and blink, do the
cuts land as cuts. Then identity, then integration, then hands. Clean: lock it, and carry forward
whatever S2 taught into S3's frames before building them.

---

## What the whole build cost

| | |
|---|---|
| 5 sheets, mostly Soul | ~18 |
| 14 scene frames | ~95 |
| 5 scene generations plus 2 repairs | ~85 |
| Upscale of the finished cut | ~1 |
| **Total** | **~199 credits** |

Two repairs across five scenes. Both were composition failures found on the first take of their
scene, and both were fixed by rebuilding a start frame rather than rewriting a prompt.

---

## The four things this example is demonstrating

**The idea is the user's.** "A watchmaker finishing a watch late at night" is entirely theirs. The
turn, the curve, the ending and the scene structure are the refinement.

**One character, one room, three objects.** The temptation to add an apprentice was real and wrong.
A film about concentration cannot afford anything that is not being concentrated on.

**Five generations, ten angles.** The cuts that carry the film happen inside generations, not
between them. Between scenes, every boundary is a deliberate contrast.

**Frames are the cheap half and they buy the expensive half.** Fourteen frames at roughly 95 credits
prevented an unknown number of failed 10-credit generations and, more importantly, prevented the
round trips - which are the real cost of getting a scene wrong.
