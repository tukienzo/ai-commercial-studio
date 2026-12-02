# Stage 3 - the scene loop

**One scene at a time. Frames, then board, then one generation, then verify, then lock.**

This replaces the old beat-by-beat waterfall, where sixteen prompts were written up front and
generated in bulk. That shape produced the same defect sixteen times before anyone saw it once.

The loop, per scene:

```
3.1  FRAMES       start frame, end frame, and one frame per internal cut
3.2  BOARD        assemble them, walk the user through, get approval
3.3  GENERATE     ONE Seedance generation for the whole scene
3.4  VERIFY       judge, then lock or repair - this scene only
```

Finish each step before the next. Finish each scene before the next. **What you learn in scene 1
applies to every scene after it** - fold it forward, and the error rate falls as the film builds.

---

## 3.1 Frames

**Be heavy here. Frames are cheap, video is not.**

Every scene gets:

- a **start frame** - the exact first frame of the scene
- an **end frame** - the exact last frame of the scene
- **one frame per internal cut** - the opening frame of each new angle inside the scene

A four-second scene with no internal cuts needs two frames. A ten-second scene with three angles
needs four or five. That is correct and it is cheap.

### Why frames, and what they actually fix

A frame takes **composition** out of the video model's hands. Every one of these is a composition
failure, and none of them is fixable by a better sentence:

- a character seated at the wrong table, or at a table of their own
- a character standing when the scene called for them seated
- a room that generates empty because the plate was empty
- a figure that reads as **pasted onto** the scene rather than standing in it
- an object placed somewhere the story does not put it

Given a start frame, none of those can happen. The model animates what you approved.

### Building a frame

Frames are stills. Generate them with the locked sheets attached as references, using the image
model, following `asset-prompts.md` - especially **lead with the framing** and **describe what is
there, not what is absent.**

Three things a frame prompt must always carry, because they are the ones that silently fail:

**Name the specific object, never the category.** *"seated at the long dining table"*, not *"seated
at a table"*. Given a category, the model invents an instance - often a second table.

**Put the character inside the light.** State that the room's own sources fall on them, from where,
with the same warmth and falloff as everything else, and close with the clause that does the work:

```
She is lit by exactly the same sources as everyone else in the room, with the same
warmth, the same direction and the same falloff. She is inside this light, not in
front of it.
```

**Give the frame an occluder.** Something in the near foreground that crosses or overlaps the
subject - a candle, a shoulder, a chair back, a passing body. A figure that nothing overlaps reads
as a cutout no matter how well it is lit. This is the single cheapest fix for the pasted-on look.

### What Seedance can and cannot take

Seedance accepts `start_image` and `end_image`, and `image_references`. **It does not accept
mid-scene frames.**

So the internal cut frames are not fed to the model. They exist to:

- let the user approve the scene's whole shape on the board
- let you write the cut descriptions in the prompt precisely, from a picture rather than from
  imagination

That is worth their cost. A cut you have seen is a cut you can describe.

---

## 3.2 The scene board

Assemble the scene's frames into one image or strip, in order, labelled with the shot and its time
range. One board per scene, not one board for the film.

Walk the user through it and check three things, in this order:

1. **Does the scene develop?** If shot 3 is doing what shot 1 did, the scene is one idea from three
   angles and the fix is upstream in the scene sheet, not in a prompt.
2. **Are the internal cuts real cuts?** Each must be a genuinely different angle, distance or
   subject. A cut between two similar framings reads as a glitch.
3. **Is every element on the approved list?** Anything that appeared in a frame and is not on the
   list is either a missing sheet or something to remove now.

**Do not pass this without approval.** Board changes are nearly free. Generations are not.

---

## 3.3 The generation

**One prompt, one generation, the whole scene.**

### The two rules that define this stage

> **A scene generation may contain rough cuts.**

You are not restricted to one continuous angle. Write the cuts into the prompt and let one
generation carry them. Cuts authored inside a single generation flow far better than cuts between
generations, because the model built both sides and the grade, the light and the identity are
continuous by construction.

> **Short moments are merged into one generation, never generated separately and trimmed.**

Seedance's floor is four seconds. Generating four seconds to keep two is paying full price for half
a clip and cutting the result together yourself across a boundary the model never saw.

Three two-second moments are **one six-second generation with two internal cuts.** The model
authors all three and both cuts, so they are continuous by construction. This is the same principle
as the rule above, applied to pace instead of continuity: **anything that must flow belongs in one
generation.**

A merged scene needs a frame for every internal moment plus the end frame. Four moments, five
frames. Be heavy - that board is the only place the internal structure is visible before it exists.

> **A scene never begins on the previous scene's last frame.**

Attempting to resume a shot, a camera move or a gesture across two generations produces a soft,
mismatched, obviously-stitched join almost every time. It looks low quality and it does not flow.

**Every new scene cuts to a different angle.** If two moments must flow continuously, they belong in
the *same* scene - which means the same generation. If they can cut, make the cut deliberate: change
the distance, the height or the subject across the boundary.

This is why the scene sheet's "ends on" column designs a **contrast** at scene boundaries rather
than a match. Match-cutting is done *inside* a generation, never across one.

### Format

```
SCENE <ID> - <duration>s

FRAMES
START FRAME - <what it is>
END FRAME - <what it is>

REFERENCES
<one line per attached sheet>

SHOT 1  (0.0 - 2.5s)
ACTION
CAMERA

CUT

SHOT 2  (2.5 - 6.0s)
ACTION
CAMERA

SCENE LOCKS
ANCHOR
LIGHT
PHYSICS        (only if mass, contact or material behaviour is the point)
AUDIO
STYLE
```

Shots repeat; the scene locks appear **once**, at the end, because it is one generation and they
apply throughout. That is the one economy this architecture buys you - within a scene, you do not
restate.

**Across scenes you still restate everything.** A scene inherits nothing from the scene before it.
The model has never seen the previous clip.

### Reference lines

Attach **only the sheets this scene contains.** Two or three. Not the whole set.

Fewer references per generation is measurably higher identity fidelity. A macro of an object does
not need both characters and the location competing for attention.

Each reference gets one line: anchors only, then the fidelity phrase.

```
<<<image_1>>>: older male scientist, thin build, oversized round thick clear-frame
safety glasses, greying dark hair swept back, white lab coat, blue nitrile gloves.
Deadpan-serious, never smiling. Visible natural skin texture, no beauty filter.
100% matches the reference.
```

`100% matches the reference.` closes every line, verbatim. Number handles per scene, in attach
order for that scene, and say so when delivering.

**Describe what generated, not what was planned.** A reference line describing a moustache that did
not generate is worse than no reference line at all.

### What each section does

**ACTION** - 40 to 60 words per shot. What happens, start to finish, in this shot only. It must
contain a **completed action**: something begins and ends inside the shot.

Write body mechanics the way a director gives a note - *one knee bending forward into a shallow
lunge, the other leg braced behind, torso leaning over, never a deep squat* - because "he puts it
down" produces a model-default crouch every time.

Open on the action. The scene sheet already deleted the run-up; do not quietly restore it.

**Every character must be alive.** This is not optional and it is the most common way a scene dies:

```
She stays exactly where she is and does not stand, turn away or change position. But
she is alive: she breathes, her shoulders rising and settling; she blinks once,
slowly; a loose strand of hair drifts and settles; her eyes track very slightly. She
is composed and still, not frozen and not a photograph.
```

**Never write "she does not move" or "he stays still" without the second half.** The model obeys
literally and returns a mannequin with frozen eyes.

**CAMERA** - the lens, the position, and the move, per shot. **Field of view in degrees, never
millimetres** - millimetres work on image models, video models want the observable optical outcome.

Rough map: **8°** super-telephoto observation - **18°** classic telephoto or macro insert - **29°**
short telephoto and product macro - **47°** standard normal - **84°** classic wide - **107°** wide
rectilinear.

For macro shots, give the **camera distance and downward angle** explicitly. This is what stops six
product shots collapsing into the same shot six times:

```
CAMERA
29 degree field of view, macro at bench height, camera 25 cm out, angled DOWN at 20
degrees - a low skimming angle travelling laterally across the toppings.
```

**Give every shot a real camera move with parallax** - push, dolly, track, tilt, slow orbit. A
locked frame is a deliberate choice, not a default, and when you use one, say why in the prompt:
*the camera is locked; the motion in this shot belongs to the screen.*

Weight cues live here: *the frame carries a low continuous vibration caused by the machine's mass
transmitting through the floor - machine weight, not handheld shake.*

**CUT** - between shots, on its own line. Then state the new angle explicitly. Do not let the model
guess where the cut goes.

**ANCHOR** - the geometry lock, in full. See the lock catalogue below.

**LIGHT** - the named state, with its dominant sources, written out in full. Not a mood word, and
not just the label - the model has not read the other scenes.

**PHYSICS** - only when the scene turns on mass, inertia, contact or material behaviour. Viscosity,
parabolic arcs, what deforms and what does not.

**AUDIO** - the sound of this scene as a sound-design note. **Generate with audio ON.** Ask for
ambience and effects and exclude music explicitly:

```
AUDIO
A room full of overlapping voices and laughter, cutlery on china, a chair shifting,
the soft crackle of a fire. Warm, close and full. Ambient sound and effects only.
No music, no score, no singing, no instruments, no voiceover, no subtitles.
```

The model may bake a score anyway; that gets stripped in assembly. **Do not turn audio off to
prevent it** - that removes the sound effects too, and the effects are worth keeping.

**STYLE** - the STYLE BLOCK from Stage 2, **pasted verbatim.** Same words in every scene, every
time. End on the hard ones: `NO CGI. NON-IP. No text, no logos, no captions in frame.`

---

## The lock catalogue

A lock is a named rule stated in absolutes and **restated in full in every scene it governs.**

### GEOMETRY LOCK

For any object that must hold position across scenes.

**Anchor to a world landmark, never to screen coordinates.** Screen coordinates move when the camera
moves, so an object locked to `x 68%, y 75%` gets dragged around the floor by a model trying to
satisfy the coordinate. Anchor to a floor joint, a distance from another object, an alignment with a
door.

Four clauses earn their place:

- **A definition clause** - only ONE of the object exists in the film. Without it a duplicate
  appears somewhere.
- **Explicit negation of drift** - *it does not slide, rotate, shift, tilt, settle or get nudged.*
  Listing the failure modes works better than asserting that it stays put.
- **"Do not re-centre it"** - models correct composition and think they are helping.
- **Restatement in every scene.** Nothing is inherited.

If the object legitimately moves once, give it a **second anchor and show the transit inside one
scene.** An object that changes place between scenes without a visible move reads as a teleport.

### SPEED LOCK

```
SPEED LOCK: the machine NEVER moves fast. In this scene it creeps at a slow, heavy,
inevitable pace, slower than a person strolls. No speed-up, no lurch, no fast pass.
```

### LIGHT STATES

Declare two to four states in Stage 1, each defined by its **dominant sources** rather than a mood
word, then tag every scene sheet row. The scene prompt carries the full state description, not the
label.

**Bind the change to a scene, not to a range.** The state changes in the scene where the story
turns, and that scene contains the change on screen. Tell the change with light - the shadow slides
off, the beam sweeps across, the screen wakes - then: `No glow effects, no magic.`

### CAST LOCK

New, and it exists because of the element budget:

```
CAST LOCK: the only people in this film are <A> and <B>. No other person appears in
this scene - no guests, no staff, no passers-by, no figures in the background.
```

Restate it in every scene. Without it the model populates rooms with invented faces that change
every generation.

### STYLE BLOCK

The only lock that appears in **every** scene without exception, pasted verbatim.

---

## A complete scene prompt

```
SCENE S3 - 8.0s

FRAMES
START FRAME - wide, the carton alone on the concrete, machine filling the background
END FRAME - macro, the flattened board, dust settling

REFERENCES
<<<image_1>>>: the loading bay - bare concrete floor, roller door open to daylight
at the left, steel gantry overhead, machine on the right. 100% matches the reference.
<<<image_2>>>: kraft cardboard carton, plain unbranded, one open flap, visible fibre
texture and a soft crease along the near edge. 100% matches the reference.

SHOT 1  (0.0 - 4.5s)
ACTION
The colossal steel drum enters from the left edge and creeps across the carton, its
full width blotting out the daylight behind it. The kraft board buckles inward along
one edge, then folds flat under the drum's leading curve. The drum never speeds up
and never stops. Clean board at the first frame, flattened board by 4.5s.

CAMERA
18 degree field of view, camera 40 cm off the concrete, angled UP at 15 degrees.
Tracking slowly right to left against the drum's travel, holding the carton at frame
right. Continuous move from the first frame.

CUT

SHOT 2  (4.5 - 8.0s)
ACTION
Hard cut to a macro of the crease line. The last of the board settles, one fibre
lifting and falling. Fine grey dust drifts down through the frame and comes to rest.
Nothing else moves.

CAMERA
29 degree field of view, macro, camera 20 cm from the crease at concrete height,
angled DOWN at 25 degrees. One very slow push in of about six centimetres.

SCENE LOCKS

ANCHOR
FLOOR ANCHOR. The carton sits on the concrete eighty centimetres in front of the
machine's leading edge, directly in line with the centre of the doorway, open side
facing SCREEN-LEFT. There is only ever ONE carton in this film. It does not slide,
rotate, shift, tilt, settle or get nudged of its own accord. The anchor is a place on
the floor, not a place in the frame - when the camera moves, the carton does not. Do
not re-centre it.

LIGHT
LIGHT STATE B - ALARM. Overheads at half. The amber beacon is the dominant moving
source, hard turning bars sweeping across the floor at a slow rhythm. Cold daylight
still pours from the doorway behind the machine. Shadows are deep but retain detail
and are never crushed to black.

PHYSICS
The drum carries enormous mass: no bounce, no judder, no acceleration. The board
folds and creases like damp card, it does not shatter or spring back. Fine grey dust
lifts from the concrete ahead of the contact line.

AUDIO
Deep continuous low-frequency rumble, the grind of steel on grit, one dry crumple of
board at contact, then settling dust and room tone. Ambient sound and effects only.
No music, no score, no instruments, no voiceover, no subtitles.

STYLE
<the STYLE BLOCK, verbatim>
NO CGI. NON-IP. No text, no logos, no captions in frame.
```

---

## 3.4 Verify and lock

Judge on **motion, consistency and logic.** Never judge realism at 480p and never judge prettiness
at all.

Per scene, in order:

1. **Motion.** Does every shot contain a completed action? Is the camera really moving? Is every
   character alive - breathing, blinking, settling?
2. **The cuts.** Do the internal cuts land as cuts, to genuinely different angles?
3. **The thing this scene was for.** Whatever the scene sheet said it does - does it do it?
4. **Identity.** Right faces, right wardrobe, right objects, right anchor. **Only the sheeted cast.**
5. **Integration.** Does every character look like they are standing in the room rather than pasted
   onto it?
6. **Hands, faces, physics.** Name every glitch before the user notices it.

**Clean scene: lock it and move on.** A locked scene is finished; do not revisit it because a later
scene gave you a better idea.

**Broken scene: name the failure, apply the fix from `revision-playbook.md`, re-run that scene
only.** Never re-roll an unchanged prompt.

Then fold what you learned into the next scene's frames and prompt before you build them. That is
the entire advantage of the loop.

---

## Renumbering

Scene IDs are also filenames. Adding or deleting a scene shifts every ID after it, which touches the
scene sheet, the boards, the prompt file and the clips in `outputs/` at once.

**Prefer inserting `S3a` over renumbering** once generation has started. If a full renumber is
unavoidable, rewrite all four together and say so when delivering.


---

## The from-state law

**The end frame fixes composition. The prompt drives performance.**

This is the highest-value sentence in this file. Seedance holds whatever state its anchor frames
give it and animates nothing, unless the prompt says what the shot starts *from* as well as where it
ends. Three separate failures on one film - a head that never lifted, an expression that never
changed, a screen that never bloomed - were all this same bug. An end frame existed, so the model
started there and stayed there.

Write both states into the cut, and say the change is the point of the shot:

```
HER HEAD MOVES CLEARLY AND VISIBLY ACROSS THIS CUT, AND THIS MOVEMENT IS THE ENTIRE POINT
OF THE SHOT.

AT THE START of the cut her head is LOWERED - chin dropped toward her chest, looking DOWN
at the bottom row of the board. THEN, steadily across the shot, her chin RISES and the back
of her head TIPS BACK as her gaze climbs the board row by row. BY THE END her chin is
clearly raised, her neck extended, and she is looking up at the very top of the board. It is
a large, obvious, continuous upward tilt from down to up.
```

Once this was written properly the model performed every transition asked of it, including
expression arcs it had refused twice before. It works for emotional change, physical movement,
light state and camera-relative scale alike.

**A corollary.** When a specified movement fails, ask whether the framing motivates it before
blaming the model. A "crane upward" reads as unmotivated when the composition already puts the
target at eye height - sometimes the note is wrong, not the generation.

---

## The cast lock trap

Writing a cast lock as an *exclusion* empties the room:

```
CAST LOCK: CHAR-A is the only person in this scene. No queue, no crowd, nobody behind the
counter, nobody at the tables.
```

That produced a cafe with no barista and no customers, reading as abandoned. The intent was "do not
invent extras." The model heard "remove everyone."

Write it by **focus** instead, naming who is present and how sharp they are:

```
CAST LOCK: CHAR-A is the only person in sharp focus in this scene. CHAR-B is behind the
counter working, soft and out of focus. CHAR-C and CHAR-D remain seated at the tables
throughout, soft and absorbed in their own things, never looking at camera. No one else
appears, no queue, no crowd.
```

Reserve absolute exclusions for things you genuinely never want - queues, crowds, faces in the
middle ground. Check every scene's cast lock for this phrasing before generating: on one film the
same wrong sentence had been copied into five scenes at once.

---

## Anchoring a scene with three or more internal cuts

Seedance accepts `start_image` and `end_image` only. In a three- or four-cut scene the middles have
no anchor, and **an unanchored cut invents its own location** - on one film the middle cut relocated
to a glass conservatory while the cuts either side stayed in the cafe.

Pass the middle frames as additional `image_references` alongside start and end, and add an explicit
location lock:

```
LOCATION LOCK - THIS IS THE MOST IMPORTANT RULE IN THIS PROMPT.
ALL FOUR CUTS TAKE PLACE IN EXACTLY THE SAME ROOM: [describe it].
THE LOCATION NEVER CHANGES BETWEEN CUTS. There is NO conservatory, NO greenhouse, NO white
architecture, NO other room anywhere in this film.
```

This held a four-cut scene in one location.

---

## Text at size

Generated text garbles - but the variable is **size**, not luck. Small type failed on 15 of 15
attempts. Type occupying roughly half the frame width rendered cleanly and survived into video,
correctly spelled and kerned.

So: composite anything that must be exact, but if a wordmark has to be generated, make the object
carrying it physically large in frame. And generate screens **lit but blank** - the light spill on
the actor cannot be faked afterwards, while the screen content can be corner-pinned in the edit.
