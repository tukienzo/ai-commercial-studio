# The fix playbook

When a scene comes back wrong: **name the failure, apply the fix, rewrite only that scene, re-run
only that scene.** Never re-roll an unchanged prompt.

In an agile loop a defect has a location and a moment. It is scene 3, and scenes 4 onward do not
exist yet. Fix it once, fold the lesson forward, and it never happens again.

Variance between generations is real, but it will not fix a structural defect. If the object drifts,
it will keep drifting, because nothing in the prompt told it not to.

## The master rule

> **If something keeps breaking, stop describing it better inside the prompt. Give it its own lock,
> and restate that lock verbatim in every scene it governs.**

Position, orientation, facing, speed, who is in the room - anything that must survive multiple
scenes gets promoted out of the description into a hard rule of its own, stated in absolutes.

**Separate generations mean the model has never seen the previous clip and can inherit nothing from
it.** A lock that appears in four scenes but is omitted from the fifth will break in the fifth,
every time.

## The second rule

> **Composition failures are fixed with a frame, not with a sentence.**

If the thing that went wrong is *where something is* - wrong furniture, wrong posture, wrong
placement, a room that generated empty, a character that reads as pasted on - do not rewrite the
paragraph. Build or rebuild the **start frame** and generate from that. A frame removes composition
from the model's hands entirely.

Rewriting prose to fix composition is the most common way to spend three generations on a problem
one still would have solved.

---

## Failure catalogue

### Composition and integration

| Symptom | Cause | Fix |
|---|---|---|
| Character reads as a pasted cutout, a "PNG on a background" | Flat-lit sheet, nothing re-lighting them, nothing overlapping them, alone in frame | Build a start frame. In it: state the room's own sources fall on them with the same warmth and direction, close with *she is inside this light, not in front of it*, and put an occluder in the near foreground - a candle, a shoulder, a chair back |
| Character is at the wrong table, chair, door, machine | The prompt named a category, not an instance | Name the specific thing: *the long dining table*, never *a table*. Given a category the model invents an instance |
| Character stands when they should sit | Abstract lock with no body mechanics | Both: keep the lock, and write the posture physically - *seated low in a dining chair, forearms on the table edge, shoulders below the chair back*. Then build a start frame showing it |
| Room generates empty | The location plate is empty by design and the model rendered the plate | Place your sheeted characters explicitly in the ACTION line. With a closed cast this is correct behaviour, not a bug |
| A crowd of invented faces appears | No CAST LOCK | Add it and restate it in every scene: *the only people in this film are A and B. No other person appears in this scene* |
| Secondary characters change face between scenes | They are not on a sheet | They should not exist. Cut them, or if the story truly needs them, sheet them and count them against the element budget |
| Scene generated a wide when a macro was asked for | A wide reference was attached; the reference dictated framing | Drop the reference and describe the materials in text. Lead the prompt with the framing and what the image is **not** |

### Motion

| Symptom | Cause | Fix |
|---|---|---|
| Character is frozen, eyes dead, a mannequin | The prompt said "she does not move" and the model obeyed | Never write stillness without the second half: *but she is alive - she breathes, she blinks once slowly, a strand of hair settles, her eyes track slightly. Composed and still, not frozen* |
| Scene reads as an animated photograph | Locked frame, no completed action, nothing evolving | A real camera move with parallax, an action that begins and ends inside the shot, something changing during it |
| Camera drifts more than specified | Seedance treats a start frame as a starting point, not a rail | Tighten the CAMERA line: name the move, the distance in centimetres, and add *no pan, no tilt, no lens drift, no re-framing* |
| Body mechanics look wrong | Action written as intent, not mechanics | Direct it: *one knee bending forward into a shallow lunge - never a deep squat* |
| Camera re-centres a subject that should leave frame | Model correcting composition | *The camera does not slow, does not stop and never re-centres her. Do not follow her, do not pan back to her* |

### Continuity between scenes

| Symptom | Cause | Fix |
|---|---|---|
| The join between two scenes looks soft, smeared or stitched | Scene 2 tried to continue scene 1's shot | **Never continue from the previous last frame.** Cut to a different angle, distance or subject. If the two moments must flow, put them in one generation |
| Object drifts or rotates between scenes | No dedicated rule; it is being re-described per scene | Its own GEOMETRY LOCK in caps, with explicit negation of every drift mode |
| Object still drifts after a geometry lock | Lock anchored to screen coordinates, which move with the camera | Re-anchor to a world landmark. Add *the anchor is a place on the floor, not a place in the frame* |
| A duplicate of the hero object appears | Never stated that only one exists | *There is only ever ONE of this object in the film* |
| Object teleports to a new position | It legitimately moves, but the move was never shown | Show the transit inside one scene. An unshown move is worse than drift |
| Grade jumps between scenes | STYLE BLOCK paraphrased rather than pasted | Paste it verbatim, identical words, every scene. Re-generate the scenes that drifted |
| Wardrobe or face drifts | Sheet not attached to that scene, or the reference line was rewritten | Attach the sheet to every scene that element appears in, and keep the anchor line identical |
| Object jumps position between scenes | Anchor omitted from one scene | Restate the full anchor in every scene containing it. Nothing is inherited |

### Story and structure

| Symptom | Cause | Fix |
|---|---|---|
| Film is one idea from several angles | No story shape; the emotional state is the same at 0%, midpoint and end | Not a prompt defect. Go back to Gate 1 in `story.md`. No prompt change fixes this |
| The film feels like it was not what the user wanted | The premise was invented rather than refined from theirs | Go back and ask for their story. This is unrecoverable downstream |
| Everything looks noisy, busy, obviously generated | Too many elements - people, props, place settings, objects | Cut the element list. Density reads as fake. Two characters and three objects generate as a photograph; nine of each generate as mush |
| Nothing feels like it changes | One lighting state across the whole film | Named light states, defined by dominant sources, tagged per scene and written out in full in each prompt |
| Middle drags | Time spent on setup and travel | Start scenes on the action. Delete the run-up entirely rather than shortening it |
| No tension | Edit and subject move at the same rate | Shorten the scene durations down the sheet, and accelerate the internal cuts inside the long scenes |
| Acceleration eats the big scenes | Curve applied without exceptions | Mark the two or three long scenes on the sheet as long on purpose |
| Cuts inside a scene feel arbitrary | The cut was not described, only implied | Write `CUT` on its own line and state the new angle explicitly. Do not let the model choose |

### Craft and mechanics

| Symptom | Cause | Fix |
|---|---|---|
| The thing you negated appeared anyway | Naming a thing in a negative can summon it | Write the positive form. *A plain empty breast pocket*, not *no pocket square* |
| Every clip has different background music | Seedance composes audio per clip | Expected. Generate with audio **on**, strip the music track in post, score the finished cut once. **Do not turn audio off** - that removes the sound effects too |
| Clip is completely silent | `generate_audio: false` | Regenerate with audio on. The effects are worth keeping |
| Submission returned a preset recommendation instead of a job | Preset interception. **Nothing was billed** | Resubmit the identical request with `declined_preset_id` set to the offered id |
| Product shot looks cheap | Product on the floor, camera below it | Onto a surface, camera slightly **above** looking down. *Never shot from below* |
| Product shots all look the same | Same distance and angle every time | Give each its own camera distance and downward angle in degrees |
| Skin looks waxy or airbrushed, reads as CGI | Beauty-editorial rendering, worse the more attractive the brief | Carry *visible natural skin texture, no beauty filter, no airbrushed look* into every scene prompt, not just the sheet |
| Logo comes out mangled | Generated rather than composited | Never generate a logo. Use the client file, composite in the edit |
| Text on screen is garbled | Generated text always garbles | Generate blank or dim screens and composite the type in the edit |
| Transformation looks fake | Model asked to morph | Hide it: A before the cut, B after, never both in one shot. Tell the change with light, then *no glow effects, no magic* |
| Version got worse after improvements | Complexity budget spent | Revert to the last clean version of that scene and lock it |

---

## How the iteration actually goes

There are no passes any more. There is one loop, run once per scene.

**For each scene:** frames, board, generate, verify, lock. Then the next scene.

The compounding is the point. Scene 1 teaches you the phrasing this model obeys, how much motion to
specify, which lock wording holds, and how heavy the frames need to be. Fold that into scene 2
before you build it. By scene 4 the first-take hit rate is materially higher than it was at scene 1,
which is not true of any workflow that generates everything at once.

**Expect one to two generations per scene**, with roughly one prompt change on a difficult one. If a
scene needs a third, the problem is almost always composition and the answer is almost always a
better start frame.

**Assemble as you go.** Once three scenes are locked, cut them together and watch. Defects that only
exist between scenes - a jump, a grade shift, a dead join - are invisible until the clips sit next
to each other, and half turn out to be fixable with a trim rather than a generation.

> **Every prompt has a complexity budget.** Once a scene is generating clean, one more brilliant idea
> often just gives the model one more thing to get wrong.

A practical test before adding anything to a working scene: *does this fix a named defect, or is it
an improvement I thought of?* Fixes earn their budget. Improvements usually do not. And if a change
made a scene worse, **revert to the last clean version rather than fixing forward.**

---

## Reviewing the assembled cut

Per-scene review catches most things. These only appear in sequence:

1. **Development.** Is the film going somewhere, or is it the same idea repeated? This is the failure
   that costs a whole build, and it is only ever visible in order.
2. **Scene joins.** Does every boundary read as a deliberate cut, or does one look like a failed
   continuation?
3. **Continuity.** Does every object hold position, orientation and facing?
4. **Cast.** Is the cast still closed, or did someone invent a person in scene 5?
5. **Grade.** Do the scenes look shot on the same day?
6. **Lighting.** Does anything change visually when the story turns?
7. **Pacing.** Where does it drag? Usually fixable with a trim, not a generation.
8. **Scale.** Does the hero object still feel as big at the end as at the start?

Write defects as a numbered list with a category and a scene ID each. Then rewrite **only** those
scenes.


---

## Additions to the failure catalogue

**The room came back empty.** Cast lock written as an exclusion - "the only person in this scene."
Rewrite it by focus, naming who is present and how sharp. Full fix in `scene-prompt.md`. Check the
other scenes before regenerating: this phrasing tends to have been copied across the whole sheet.

**The subject holds still when the prompt asked for a change.** No start state was given, so the
model sat on the end frame. Write both states into the cut - see the from-state law in
`scene-prompt.md`. This is the most common cause of a "lifeless" generation, and no amount of
adjective-tuning fixes it.

**A middle cut changed location.** Only start and end were anchored. Pass the middle frames as
`image_references` and add a LOCATION LOCK paragraph.

**The clip is right but you cannot tell.** Do not judge a generation by watching it once. Extract a
contact sheet and read it:

```bash
ffmpeg -i out.mp4 -vf "fps=2.5,scale=560:-1" f%03d.png
ffmpeg -i f%03d.png -filter_complex "tile=5x4:margin=6:padding=6" CONTACT.png
```

For a change that happens *over time* - an expression, a light level, a head angle - crop the same
region at several timestamps and stack them. A four-panel strip settles in seconds what re-watching
argues about for minutes.
