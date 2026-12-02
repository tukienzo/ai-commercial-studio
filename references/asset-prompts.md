# Stage 2 - element sheets

Reference images carry identity. The scene prompt carries behaviour. Everything a sheet gets wrong
has to be fought in every scene afterwards - so **the cheapest place to fix a film is here.**

**Every element on the approved list gets a sheet. Nothing without a sheet appears in the film.**
That includes objects a scene "just needs" and people who "are only in the background". If it is on
screen, it is on a sheet or it is cut.

## House format

Plain text in one code block. Section labels in CAPS on their own line, prose underneath. No
markdown, no bullets, no bold inside the prompt.

```
[one declarative opening line - what this image is]
FRAMING              [what kind of shot this is, before any content]
BACKGROUND LOCK
SUBJECT
[MATERIAL or WARDROBE LOCK]
[PERFORMANCE LOCK - characters only]
LIGHTING
COMPOSITION
STYLE
NEGATIVE
ASPECT RATIO
```

**Order does not vary.** Locations add `SETTING`, `LAYOUT`, `PROPS`, `COLOR PALETTE` and `CAMERA`.

---

## The five rules that matter

### 1. Lead with the framing, not the content

The first line decides what kind of image you get. A prompt that opens by describing candles and
linen produces a wide shot of a room with candles in it. A prompt that opens *"an extreme close-up
macro taken from just above a tablecloth - this is a tight detail shot of a surface, not a
photograph of a room"* produces the macro you asked for.

State the shot type, the distance and what the image is **not**, before naming a single object.

### 2. A reference image dictates framing as hard as it dictates content

Attach a wide plate to a prompt asking for a macro and you will get a wide. The model matches the
reference's *composition* as readily as its materials.

**So: when you want a new framing of an established world, describe the world in text and attach
nothing.** Attach references when you want identity - a face, a product, a material - and accept
that they will pull the framing toward themselves.

### 3. Describe what is there, not what is absent

Naming a thing in a negative can summon it. `no pocket square` produced pocket squares in three out
of four takes; the model reads the token, not the negation.

**Write the positive form.** `a plain empty breast pocket` works. `the floor is bare polished wood,
clear and unobstructed from wall to wall` works better than a list of things that are not on it.

Keep negatives for genuine style exclusions - `no lens flare, no 3D render, no illustration` - and
for the specific failure modes you have already seen from this prompt.

### 4. Flat light on anything that travels

Characters and objects appear under every lighting state in the film. Bake a dramatic key into a
sheet and the model fights it in every scene - or worse, carries the sheet's lighting into a scene
lit the opposite way, which is what makes a character read as **pasted onto** the room rather than
standing in it.

```
LIGHTING
This is not a studio photoshoot. No studio lights, no softboxes, no flash, no hard
directional key, no dramatic highlights. Plain ordinary soft ambient light wrapping
the subject evenly from all sides, gentle and uniform, no visible light direction,
no hotspots, no deep shadows. The only shadow in the image is a faint soft natural
contact shadow directly beneath the subject.
```

**The location is the exception.** It does not move through the film, so it is where the lighting
design gets established, and it is lit deliberately and dramatically.

### 5. Paired assets share paragraphs verbatim

If a before and after must read as the same object transformed, the paragraph describing the shared
material is **copied word for word into both prompts.** Same sentences, same order, same adjectives.

Two separately-written descriptions of "plain kraft cardboard" produce two different cardboards, and
the reveal looks like a swap instead of a change.

**Identify the shared paragraph explicitly when delivering**, and match the aspect ratio between the
pair so they cut together.

---

## Character sheets - the fixed three-panel format

**Every character sheet has exactly three panels, always these three, always in this order:**

```
1. FACE CLOSE-UP        head and shoulders, straight on
2. FULL BODY FRONT      standing straight on, whole figure
3. FULL BODY BACK       standing straight on, whole figure
```

All three on **the same plain grey ground**, all three in **flat ambient light**, all three in
**identical clothing, hair and shoes.** This format is fixed. Do not improvise a four-view sheet, a
three-quarter turnaround or an expression grid.

The face close-up is first and largest because it carries the identity the film actually uses. The
back view exists for over-the-shoulder framings, which every dialogue or observation scene needs.

```
A character reference sheet of the same person shown three times in one image, on a
plain light grey background.

FRAMING
Three panels in one horizontal row, evenly spaced, none overlapping, none cropped.
Left panel: a head and shoulders close up from the front. Middle panel: the whole
figure from the front, standing straight on, head to feet. Right panel: the whole
figure from the back, standing straight on, head to feet. Identical clothing, hair
and shoes in all three panels.
```

### Identity anchors - four or five, no more

The same anchors get repeated verbatim in the reference line of every scene this character appears
in, so they must be things the image can actually carry: hair, one distinctive garment, glasses
shape, gloves, a held prop.

**Write the anchor line once, at approval time, and paste it.** Retyping it per scene is how a
character slowly becomes a different person.

### The performance lock

Costs nothing and is where character lives: *deadpan, never smiling, no exaggerated reactions* -
or whatever this character is.

### Realism clauses that earn their place

```
no digital smoothing, no beauty filter, no airbrushed look, visible fine skin
texture and natural asymmetries
```

**Carry this clause into every scene prompt as well as the sheet.** Retouched skin is the single
thing that most reliably reads as CGI once a character is put into low or coloured light. The more
conventionally attractive the character brief, the harder the model pushes toward beauty-editorial
rendering, and the more this clause is needed.

### Known failure

Character sheets frequently generate with a **missing or malformed head on a full-body panel.** The
face close-up carries the identity so this is usually survivable - but check it, and flag it.

---

## Location plates - always from an angle

**Generate the location from a three-quarter angle, never straight on.**

A frontal, symmetrical plate produces frontal, symmetrical, flat-looking video. An angled plate:

- **captures more of the room** - two walls instead of one, real depth, the corner geometry
- **reads as a real camera position** rather than an architectural elevation
- **gives the video model somewhere to move**, because there is depth to move through
- **establishes the geography** you will refer to in every scene prompt

```
CAMERA
A wide shot from a three-quarter angle, camera at standing chest height, positioned
so that two walls and the corner between them are visible and the room recedes
diagonally away from the lens. Medium wide lens, deep enough focus that the far side
of the room stays legible. Level, no tilt, no perspective distortion.
```

### The rest of the location rules

**Lit deliberately.** This is the one asset that establishes the grade everything else inherits.
Name every light source, say where it is, and say that there are no others - that named list becomes
the LIGHT LOCK restated in every scene.

**Generated empty of the action.** The playing area must be clear end to end. Write the emptiness as
description, not as a list of negatives: *the floor is bare polished wood, clear and unobstructed
from wall to wall.*

**No people in the plate.** But know the consequence: **the model will render the room empty in every
scene unless the scene prompt puts people in it.** With a closed cast, that is a feature - your two
or three sheeted characters are placed explicitly, and no one else appears.

**Judge a location on four things, not prettiness:**

1. **Angle** - is it genuinely three-quarter, with depth and a corner?
2. **Layout** - a clear open lane through the action area
3. **Lighting** - every source in the design actually present and visible in frame
4. **Floor** - smooth, clean, nothing in the action path

Aspect: match the film. `16:9`.

---

## Product and object sheets

Pure ground, catalogue cutout, flat light, no branding unless the brand asset is the point. If the
product sits in or on something, **that container gets its own LOCK paragraph**, because it is the
thing most likely to drift.

**Note the ground.** Premium product photography uses **light grey seamless, not pure white**, with a
soft top source, no rim light, and the shadow directly beneath.

**A multi-view sheet beats a single hero angle** for anything seen from more than one side across the
film: front, back, and one edge, in one row, on the same ground.

If the *relationship* between two objects is the idea, write a **SCALE LOCK** stating the contrast in
physical terms - what reaches where, what overflows, what cannot close - rather than adjectives like
"huge" and "tiny". **Generate the object at real size**; the size override rides on the object's
reference line inside each scene prompt.

**No text, no branding, no decals, no numbers.** Text baked into a sheet gets redrawn - badly - in
every scene that sheet appears in.

**Real material wear** - chipped paint, dust in the seams, oxidised metal - because clean CAD-looking
objects read as CGI immediately.

This is the asset class with **the widest spread between image models.** If budget allows, run the
same prompt through three or four models and compare before locking one.

---

## Logo

**Never generate it.** Use the client file. A regenerated logo is wrong in a way everyone at the
client notices instantly.

Check its colourway against the film's endcard early: a black-on-transparent mark needs inverting to
white for a dark endcard, and discovering that at assembly is an avoidable annoyance.

---

## The STYLE BLOCK

Written once, immediately after the location plate is approved, **from that plate.** It is not an
image prompt - it is the paragraph pasted verbatim into every scene prompt for the rest of the film,
and it is the only mechanism holding the grade together across separate generations.

One paragraph, in this order: **capture medium, lighting character, camera behaviour, lens
character, halation, grain, tone curve, colour, dynamic range.**

**Describe the look only. No subjects, no objects, no story.** It has to apply equally to a wide of a
hangar and an eight-centimetre macro of a pickle. If any sentence only makes sense for one shot, it
belongs in a scene prompt instead.

```
STYLE
Shot on 35mm motion picture film, photorealistic, no CGI look. Naturalistic mixed
lighting with visible sources and honest falloff. Steady operated camera, real
handheld weight only where scripted. Mild anamorphic character, gentle halation on
specular highlights, fine organic grain. Slightly lifted blacks, filmic highlight
rolloff, restrained saturation with cool steel neutrals and warm daylight
interruption. Wide dynamic range, no crushed shadows, no clipped whites.
No gradients banding, no lens flare, no 3D render, no illustration.
```

Ask the user for one reference still if the look is not already implied by the location plate.
Save it and paste it. **Never paraphrase it, never trim it to fit, never improve it between scenes.**

---

## Delivering a Stage 2 artifact

Four things, every time:

1. **The prompt**, in a single plain-text code block.
2. **The model name**, and the batch size - decided by per-image cost, see `models-and-costs.md`.
3. **Three or four specific things to judge on** - binary checks that test what the prompt was
   fighting for, in priority order. Never "which looks best".
   > *is the plateau one horizontal pill with three lenses in a row, is the back free of text, is
   > the ground seamless grey to every edge, is the metal neutral with no colour cast*
4. **One line of assumptions**, and which paragraph is the shared one if the asset is half of a pair.
