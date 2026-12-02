# Stage 1 - story, elements, scene sheet

This file exists because of two expensive failures.

The first: a fully locked asset set, a technically clean generation, and a film that was **one idea
photographed from six angles.** Nothing in the prompt was wrong. There was no story to break.

The second, and the more common one: **a story the model invented and the user never wanted.** It
gets built, it gets reviewed, and it gets thrown away - not because the craft was bad but because
nobody was ever attached to it.

Every artifact here is nearly free to change and gets more expensive by an order of magnitude at
each stage after it. Spend time here.

---

## The idea is the user's

**Do not write the premise. Ask for it.**

If someone says "make me a commercial for X" and gives you no story, your first move is one
question: *what do you want it to be about?* Then build on whatever comes back.

What they give you will usually be raw and short - a premise, a vibe, a reference film, a sentence:

> *"a baby coming out of the womb and going through life"*
> *"a cyberpunk assassin escaping the base, everyone chasing her"*
> *"a woman at a dinner who can't hold onto the moment"*

**That is exactly the right level of input, and it is not your job to want more of it.** It is your
job to turn it into a film: find the turn, build the emotional curve, give it an ending, decide what
we see and in what order, and write it down.

### What refining actually means

| You do | You do not |
|---|---|
| Find the turn their idea implies | Replace their premise with a better one |
| Give it a beginning, middle and end | Change the subject, the tone or the world |
| Cut what does not serve it | Add a second idea because one felt thin |
| Name what is missing and ask | Silently substitute your own concept |
| Push back once, with reasons | Push back twice after they have decided |

If you think their idea has a real problem, **say so in a sentence or two, then build it anyway
under stated assumptions.** If they reaffirm it, that is the decision - build it fully and stop
arguing.

### When their idea is genuinely too thin

Sometimes you get three words. Do not fill the gap yourself. Ask **one** question that forces the
story open, and make it about them, not about craft:

- *What happens in it? Walk me through it like you are telling a friend.*
- *Who is it about, and what do they want?*
- *What is the moment you want people to remember?*

One question, then build.

---

## Optional: fifteen minutes of reference

Skip when the user has a clear idea and references. Run it when the category is unfamiliar or they
said "something like that ad".

Pull two or three commercials in the category that worked, and write down four things:

- **The turn.** What changes at the midpoint. Almost every good spot has exactly one.
- **The cadence.** How many shots in thirty seconds, and where the pace peaks.
- **The style words.** Five to ten concrete visual adjectives. These feed the STYLE BLOCK, so vague
  words here cost real credits later.
- **The product's share of screen time.** Usually far less than the client believes.

Fifteen-minute ceiling. This is grounding, not a research project.

---

## Gate 1 - the concept

**Their idea, sharpened. Four lines.**

```
WORKING TITLE
PREMISE          one line, their story, in their world
EMOTIONAL SHAPE  what the viewer feels at 0s / midpoint / end
THE TURN         the single thing that changes, and at what second
```

The emotional shape is the gate. Write it out and read it back:

| Shape | Verdict |
|---|---|
| curious -> surprised -> satisfied | fine, it develops |
| bored -> interested -> impressed | fine |
| impressed -> impressed -> impressed | **this is the turntable.** Send it back |

If all three states are the same word, there is no film yet, and no amount of prompt craft creates
one downstream.

**The product is not the story, the product is the payoff.** A commercial where the product is the
subject of every scene has nowhere to go. The user's idea gives you a problem, a process or a
character - let the product resolve it.

Get approval before the element budget.

---

## Gate 2 - the element budget

**This gate did not exist in the old version of this method, and adding it is the single biggest
quality change in the workflow.**

Before any scene sheet, agree the closed list of everything that will appear:

```
CHARACTERS   name, one line each        default cap: 3
HERO OBJECTS the things the story turns on   default cap: 3
LOCATIONS    default cap: 2
```

Everything on that list gets a locked sheet in Stage 2. **Everything not on that list does not
appear in the film.** No background crowds, no anonymous diners, no incidental props, no extras
walking through.

### Why the cap is not arbitrary

Each additional element costs you in four places at once:

**Identity drift.** Every unsheeted person is a new face in every scene they appear in, and they
will not match. Every sheeted person is another reference competing for the model's attention -
and reference fidelity *drops* as you attach more, so a crowd of sheeted extras degrades the
identity of the leads who actually matter.

**Prompt weight.** Every element must be described in every scene it appears in, because nothing is
inherited between generations. Six characters means six identity blocks in every prompt, which
crowds out the action, the camera and the light.

**Visual noise.** A table with twelve place settings, nine glasses and six people generates as
mush. A table with three settings and two people generates as a photograph. **Density reads as
fake; simplicity reads as real.**

**Repair cost.** When a scene breaks, the fix is finding which of its elements broke. Three elements
is a diagnosis. Nine is a search.

### The test for adding an element

*Does the story stop working without it?* If the answer is no, cut it. A room can be established as
occupied by two people and the sound of others. A dinner does not need twelve guests on screen to
read as a dinner - it needs two people and a long table.

### Where crowds legitimately belong

If the user's story genuinely requires a crowd - a stadium, a street, a party - do not sheet forty
people. Instead:

- Keep the crowd **out of focus and behind the lens plane** - a defocused mass at the frame edge, not
  faces in the middle ground
- Keep it in **one scene**, not spread across the film, so there is nothing to stay consistent with
- Write it as **texture** in the prompt (*a defocused mass of bodies at the edges of frame*), never
  as individuals

That is the only sanctioned exception, and it is a lighting and framing solution, not a cast
solution.

Get approval on the list before the scene sheet.

---

## Gate 3 - the scene sheet

One table. Every second of runtime assigned to exactly one scene.

| ID | Time | Dur | Elements | Internal cuts | Action | Ends on |
|---|---|---|---|---|---|---|
| S1 | 0.0-6.0 | 6.0 | CHAR-A, LOC-1, OBJ-1 | 2 - wide, then CU on hands | She enters, sets the case down, opens it | her hand lifting the lid clear |
| S2 | 6.0-13.0 | 7.0 | CHAR-A, CHAR-B, LOC-1 | 3 - OTS, reverse, wide | He arrives; they argue across the case | him turning away |
| S3 | 13.0-18.0 | 5.0 | OBJ-1, LOC-1 | 1 - slow push | The case alone, light moving across it | the lid closing |

### The scene is the generation

**One row = one Seedance generation.** This is the change that matters most in the whole pipeline.

A scene is **4 to 12 seconds** and **may contain internal cuts.** A 30-second film is typically
**4 to 7 scenes**, not sixteen shots.

Write the internal cuts into the row. *"3 - OTS, reverse, wide"* means one generation containing
three angles. The model authors all three, so they cut together cleanly - far more cleanly than two
separate generations ever will.

### The four-second floor is a design constraint, not a trimming problem

**Seedance cannot generate below four seconds.** The wrong response to that is to write a
two-second scene, generate four, and throw half away. That pays the full price of a generation for
half a usable clip, and it produces a worse cut than the alternative.

**The right response: merge short moments into one generation.**

> Three moments of two seconds each do not become three generations. They become **one six-second
> generation containing two internal cuts.**

This is better on every axis at once:

- **Cost.** One generation instead of three.
- **Flow.** The model authored all three moments and both cuts, so the grade, the light and the
  identity are continuous by construction. Three separate generations would have to be cut together
  by you, across boundaries the model never saw.
- **Waste.** Nothing is generated to be discarded.
- **Consistency.** Three short clips is three chances for a face or an object to drift. One clip is
  one.

**So the scene sheet is built the other way round from a traditional shot list.** Do not write the
shots and then group them. Write the *moments* the story needs, then **group any run of moments that
totals four seconds or more into a single scene**, and write their boundaries in as internal cuts.

A scene row for merged moments looks like any other row - the moments live in the internal cuts
column:

| ID | Time | Dur | Elements | Internal cuts | Action | Ends on |
|---|---|---|---|---|---|---|
| S4 | 18.0-24.0 | 6.0 | CHAR-A, OBJ-1 | 3 - macro on the hands, CU her face, wide of the room | Three fast moments: she grips it, she reacts, the room notices | the room turning toward her |

**A scene that would still be under four seconds after merging everything adjacent to it does not
belong in the film.** Cut it, or fold its content into the scene beside it.

**The storyboard carries the weight here.** A six-second scene holding three moments needs a frame
for every one of them plus the end frame - four frames minimum. Be heavy. That board is the only
place anyone sees the internal structure before it is generated.

### The rule that governs every scene boundary

> **A new scene never continues the previous scene's shot. It cuts to a different angle.**

Trying to resume a camera move, a gesture or a framing across two generations produces a soft,
mismatched, obviously-stitched join. If two moments must flow continuously, **put them in the same
scene**, which means the same generation. If they can cut, put them in different scenes and make the
cut deliberate.

This inverts the old advice about designing frame-matched handoffs between shots. Handoffs are now
designed **inside** a scene, not between scenes.

### The "ends on" column

It is what makes the cut land at the scene boundary - but as a **contrast**, not a match. A scene
that ends on stillness hands off well to a scene that opens on motion. A scene that ends tight hands
off well to a scene that opens wide. Design the change, not the continuity.

### The duration column is the acceleration curve

Tension comes from the edit and the subject moving at different rates: **the cutting gets faster
while the heavy thing stays slow.**

Shorten the scene durations as the sheet progresses, and **name the two or three scenes that stay
long on purpose** - without named exceptions the curve eats exactly the scenes that needed to
breathe. Inside a long scene, the internal cuts can accelerate even while the scene itself is long.

### The element column is the consistency check

Read it top to bottom before doing anything else. Every entry must be on the approved element list.
If a scene needs something that is not on the list, you have found either a missing sheet or an
element that should be cut - decide which now, not at generation time.

Get approval on the table before anything visual exists.

---

## What each stage hands to the next

| Artifact | Consumed by |
|---|---|
| Style words | the STYLE BLOCK in Stage 2 |
| Emotional shape + the turn | the LIGHT states - the turn is where the light changes |
| The element list | one sheet per element in Stage 2 |
| Scene sheet: durations | clip trims in Stage 4 |
| Scene sheet: elements | the reference attachment list per scene |
| Scene sheet: internal cuts | the cut structure inside each scene prompt |
| Scene sheet: action + ends on | the ACTION line and the scene boundary contrast |
| Scene storyboard | the visual contract; the scene prompt is written to its frames |

If a stage cannot fill its inputs from the stage before, the earlier artifact is incomplete. Go back
rather than inventing it in the prompt.
