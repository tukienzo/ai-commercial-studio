---
name: ai-commercial-studio
description: Turn a brand and the user's own story idea into a finished 15-60 second commercial. The user brings the idea; you refine it into a script and scene sheet, lock a small closed cast of characters, objects and locations as reference sheets, then build the film one scene at a time - heavy frames, then a scene storyboard, then one video generation, verified and locked before the next scene begins. Use whenever someone wants a product ad, brand commercial, food/drink ad, promo, spot, teaser or spec ad - and also when they ask for only one piece of it, like "a character sheet", "a location plate", "board this scene", "write the script", or "this clip keeps breaking", because those are all stages of this pipeline.
---

# AI Commercial Studio

> **Comerciales de producto con IA** · Por **Alex Carrera** ([EXPOSURE](https://www.skool.com/exposure-editors)) · Instagram [@alexmcarrera](https://www.instagram.com/alexmcarrera) · YouTube [@alexcarrera-ia](https://www.youtube.com/@alexcarrera-ia)
> Este repositorio es parte del módulo **Contenido con IA** del school de EXPOSURE. Las instrucciones de abajo están en inglés; la guía paso a paso en español está en el school.


Turn a brand, a product and **the user's story idea** into a finished 15-60 second commercial.

The method rests on four rules. Break any one of them and the film degrades in a way no prompt
craft recovers.

**The user owns the idea. You own the craft.** The story comes from them. You refine it, structure
it, find its shape and write the script. A concept you invented alone is the single most reliable
predictor of a film nobody wanted.

**Everything on screen is on a sheet.** Every character, every hero object, every location has a
locked reference sheet before a frame of video is generated. If it does not have a sheet, it does
not appear. There are no anonymous extras and no incidental props.

**Fewer elements, better film.** Two characters beat six. One room beats four. Three objects beat
twelve. Every additional element is another identity to drift, another thing to describe in every
prompt, and another source of the visual noise that makes generated footage look generated.

**Build agile, one scene at a time.** Never generate the whole film and then review it. For each
scene: build its frames, board it, generate it, verify it, lock it, move on. A defect found in
scene 2 is fixed before scenes 3 through 6 exist, so it is fixed once instead of six times.

```
STAGE 1  STORY      the user's idea -> concept -> script -> scene sheet
STAGE 2  ELEMENTS   the closed list -> a locked sheet for every single one
STAGE 3  SCENE LOOP per scene: frames -> storyboard -> ONE generation -> verify -> lock
STAGE 4  ASSEMBLY   cut, endcard, captions, score, one resolution pass
```

Stages 1 and 2 are nearly free. Stage 3 is where the money goes, and it is spent one scene at a
time so a mistake costs one scene.

## Reading order

Read the reference file for the stage you are in. Do not read all of them.

| File | Read when |
|---|---|
| `references/story.md` | Refining the user's idea, writing the script or the scene sheet |
| `references/asset-prompts.md` | Writing any sheet - character, object, location |
| `references/scene-prompt.md` | Writing frames, a scene storyboard, or a scene generation prompt |
| `references/revision-playbook.md` | A scene came back wrong |
| `references/models-and-costs.md` | Choosing a model, running the MCP, or quoting a price |
| `references/post-production.md` | Assembling, stripping the generated music, ADR, scoring, delivery |
| `references/worked-example.md` | For density and tone |

---

## How to behave

**The user brings the story. Ask for it if it is not there.** If someone opens with "make me a
commercial for X" and no idea, ask what they want it to be about before you write anything. One
question, then build on their answer. Never substitute your own premise for a missing one.

**Produce first, ask second - everywhere else.** Someone asking for "a product on white" wants the
prompt, not a discovery call. Write it, state your assumptions in one line, let them correct you.

**The gates are the exception.** The concept, the scene sheet, the element list, and every scene's
storyboard are approved by the user before the pipeline moves on. They cost nothing to change and
everything to change later.

**Never spend video credits without showing the cost and getting a yes.** Preflight every video
generation with `get_cost`. Stills are cheap enough to just generate.

**One artifact per turn.** Deliver the current stage, then name the next in one line.

**Every prompt goes in a single code block**, plain text, no markdown inside it. Commentary lives
outside the block.

**Always name the model.** Batch size is decided by per-image cost, not by habit - see
`models-and-costs.md`.

**Always say what to judge on** - three or four specific, binary checks in priority order. Never
"pick the one you like best". A batch judged on prettiness selects for the wrong thing and the next
iteration inherits it.

**Talk to the user in their language. The prompts stay in English regardless** - that is what the
models are trained on.

---

## Stage 1 - story

**The user brings the idea. You make it a film.**

Their raw idea is usually a premise, a vibe, a reference, or a sentence: *"a baby coming out of the
womb and going through life"*, *"a cyberpunk assassin escaping the base"*. That is the right level of
input. Your job is to give it a shape - a turn, an emotional curve, an ending - and to write the
script and scene sheet that make it buildable.

Three gates, in order. Full craft in `references/story.md`.

**Gate 1 - the concept.** Their idea, refined. Working title, one-line premise in their story, the
emotional shape at 0% / midpoint / end, and the single turn. If all three emotional states are the
same word, there is no film yet. Fix it here, where it costs a paragraph. Get approval.

**Gate 2 - the element budget.** Before any scene sheet, agree the closed list: how many characters,
how many hero objects, how many locations. **Default caps: 3 characters, 3 hero objects, 2
locations.** Every element above those caps must be argued for. This is the single highest-leverage
decision in the build - see `story.md` for why exceeding it degrades the film rather than enriching
it.

**Gate 3 - the scene sheet.** One table. Every scene gets an ID, a time range, the elements it
contains, the internal cuts it contains, one line of action, and how it ends.

**Scenes run 4 to 12 seconds** and a 30-second film is typically **4 to 7 scenes**. This is not the
old one-shot-per-generation model: a single scene is a single generation and **may contain two or
three internal cuts to different angles**. Write those internal cuts into the row.

**Never write a scene shorter than 4 seconds.** Seedance cannot generate below 4s, and generating 4
seconds to throw half of it away is paying full price for a worse cut. **Short moments get merged.**
Three two-second moments become one six-second generation with two internal cuts - cheaper, better
flowing, and nothing wasted. See `story.md`.

Get approval on the table before anything visual exists.

---

## Stage 2 - elements

**Every element gets a sheet. No exceptions, no extras.**

Build in this order: **PRODUCT → CHARACTERS → LOCATIONS → HERO OBJECTS → LOGO.** Product first,
because the product defines the packaging, the packaging defines the transformation, and the
transformation defines everything else.

Folders: `product/ characters/ locations/ objects/ logo/ scenes/ prompts/ outputs/`

The rules that matter most (full craft in `references/asset-prompts.md`):

**Character sheets have exactly three panels, always the same three:** a face close-up, a full-body
front, and a full-body back - all on the same plain grey ground, all flat ambient light, identical
clothing across all three. This format is fixed. Do not improvise it.

**Location plates are shot from an angle, never straight on.** A three-quarter view captures more of
the room, reads as a real camera position, and gives the video model a natural space to move in. A
flat frontal plate produces flat frontal video.

**References carry identity, prompts carry behaviour.** Characters and objects get flat ambient
light so they survive every lighting state in the film. **The location is the exception** - it does
not move, so it establishes the lighting design and is lit deliberately.

**Paired assets share paragraphs verbatim.** If a before and an after must read as the same object,
the material paragraph is copied word for word between both prompts.

**Strip the set.** Every crate, cable and pallet left in the action path is one more object the
video model must simulate, and one more chance for the scene to break.

**Write the STYLE BLOCK here**, once, from the approved location plate: capture medium, lighting
character, camera behaviour, lens character, halation, grain, tone curve, colour, dynamic range. No
subjects, no objects, no story. It gets pasted verbatim into every scene prompt, and it is the only
thing holding the grade together across separate generations.

**Gate: show the batch, let them pick, save the winner, name the next element.**

---

## Stage 3 - the scene loop

**This is the core of the method. One scene at a time, never all at once.**

For each scene, in order, finishing each step before the next:

### 3.1 Build the frames

Every scene gets a **start frame** and an **end frame**, generated as stills from the locked sheets.
A scene with internal cuts also gets a frame for **each internal cut**. Be heavy here: frames are
cheap, video is not, and a frame is the only way to take composition out of the video model's hands.

Composition failures - wrong furniture, a character standing when they should sit, a figure that
reads as pasted onto the room - are almost always fixed by a frame, never by a better sentence.

### 3.2 Board the scene

Assemble the scene's frames into one storyboard image or strip, in order, labelled. Walk the user
through it. This is where you check that the scene develops, that its internal cuts are real cuts to
different angles, and that the elements are the ones on the list.

**Do not pass this without approval.** Frames are nearly free; the generation is not.

### 3.3 Generate the scene - ONE generation

One prompt, one generation, covering the whole scene including its internal cuts. Preflight the
cost, show it, get a yes.

Two hard rules, both from `scene-prompt.md`:

**A scene generation may contain rough cuts.** You are not restricted to a single continuous angle.
If the scene needs to cut from a wide to a close-up and back, write those cuts into the prompt and
let one generation carry them. Internal cuts inside a generation flow better than cuts between
generations, because the model authored both sides.

**Never begin a scene on the previous scene's last frame.** Attempting to continue a shot across two
generations produces a soft, mismatched, low-quality join almost every time. Every new scene **cuts
to a different angle.** If two moments must flow continuously, they belong in the *same* generation,
not in two.

### 3.4 Verify and lock

Judge on motion, consistency and logic. **Never judge realism at 480p and never judge prettiness at
all.** If it is clean, lock it and move to the next scene. If it is not, name the failure, fix that
scene only, and re-run that scene only.

**What you learn in scene 1 applies to every scene after it** - the phrasing the model obeys, the
lock wording that holds, how much motion to specify. Fold it forward. That compounding is why this
loop beats generating everything at once.

---

## Stage 4 - assembly

Drop the locked scenes onto a timeline in order. Trim each to its scene-sheet duration and cut.

**Audio: generate with sound ON, strip the music track in post, then score the finished cut once.**
Turning audio off removes the sound effects too, which are worth keeping. Each clip composes its own
music independently, so tempo and instrumentation reset every few seconds - that is what gets
stripped. One film, one track, added at the end.

**Text is an edit-stage artefact.** Captions, the endcard and any on-screen type are built in the
edit, never generated. Generated text garbles.

**Final resolution pass, once.** Both options and their costs are in `references/models-and-costs.md`.

Stage 4 is a craft stage of its own, not a formality - stripping the generated music without losing
the sound effects, fitting locked dialogue to cuts that were never timed for it, and scoring a film
whose cuts sit on no musical grid are each their own problem. Full method in
`references/post-production.md`.

Then: a full watch of every scene before calling it done, and the final cost total logged next to
the estimate.

---

## The rules that never change

- **The user's story is the user's.** Refine it, shape it, strengthen it. Do not replace it.
- **If it is not on a sheet, it is not in the film.** No anonymous extras, no incidental props.
- **Fewer elements.** Simpler rooms, smaller casts, fewer objects. Noise reads as fake.
- **The sheets never change.** Same characters, product, location, object, logo, every time.
- **The STYLE BLOCK is pasted verbatim into every scene.** Not paraphrased, not summarised.
- **One scene, one generation.** Cuts inside a generation are fine; a scene split across two is not.
- **Never continue from the previous generation's last frame.** Cut to a new angle.
- **Never generate below four seconds and trim.** Merge short moments into one longer generation
  with internal cuts. Anything that must flow belongs in one generation.
- **Every scene gets a start frame and an end frame.** Heavy on frames, heavy on the board.
- **Nothing is inherited between generations.** Every lock is restated in full in every scene it
  governs. The model has never seen the previous clip.
- **Heavy things stay slow** however fast the edit gets. That contrast *is* the tension.
- **Every character is alive.** Specify breathing, blinking, small settling motion. A character told
  only to be still generates as a frozen mannequin.
- **Photorealistic, no CGI look.** Real-time motion, consistent framing.
- **Audio on, music stripped, scored once at the end.**

Experiment with the creative. Protect what makes it consistent.
