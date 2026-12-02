# Models, settings and cost

Two ways to run this pipeline. Use the MCP path when the connector is available, the manual path
otherwise. The method is identical either way - only the button-pressing changes.

---

## Path A - the Higgsfield MCP connector

If the Higgsfield connector is available, generate directly. Check first with
`models_explore(action:'list', type:'image')` - if it returns a catalog, you have it.

**Model catalogs change. Call `models_explore` at runtime rather than trusting any table**, including
this one. Every rate below was measured with `get_cost` in a real build; re-measure before quoting.

### Model IDs

| Use | Model ID | Notes |
|---|---|---|
| Product, objects, multi-reference frames | `gpt_image_2` | takes **multiple** references; best at layout and text |
| Character sheets | `soul_2` | Higgsfield Soul 2.0; **one** reference max |
| Locations, cinematic frames | `soul_cinematic` | Soul Cinema; **one** reference max |
| Video | `seedance_2_5` | |

**GPT Image 2 is exposed through the MCP as `gpt_image_2`.** Older versions of this file said it was
not and told you to substitute Seedream - that was wrong. Use it when a prompt needs more than one
reference image, which is most scene frames.

### Measured rates

| Model | Setting | Credits |
|---|---|---|
| `gpt_image_2` | 2K, quality high | **8.5 per image** |
| `gpt_image_2` | 4K, quality high | **14 per image** |
| `gpt_image_2` | 2K, quality medium | 2.5 per image |
| `soul_2` | 2k | **0.12 per image** |
| `soul_cinematic` | 2k | **0.12 per image** |
| `seedance_2_5` | 480p, 4s, omni_reference | **10** |
| `seedance_2_5` | 1080p, 4s, omni_reference | **36** |
| `upscale_video` | bytedance, 1080p | ~0.02 per second |

**Image cost is per image, not per request.** `count: 4` on `gpt_image_2` bills four times. It does
not on the Soul models in any way that matters, because they cost almost nothing.

**Seedance costs the same with audio on or off.** There is no saving in turning it off, and turning
it off removes the sound effects. Always generate with audio on.

**Seedance cost scales with duration, but the curve is unmeasured.** The 4-second rate above does
not extrapolate reliably to a 10-second scene. **Preflight every scene individually.**

**Measure the curve once, on your first scene, before the scene sheet is final.** Run `get_cost` at
4s and at 10s and compare:

- If ten seconds costs roughly 2.5x four seconds, duration is priced linearly and scene length is a
  free creative choice - bias toward longer scenes with more internal cuts, because they flow better
  and drift less.
- If ten seconds costs materially more than 2.5x, long scenes carry a premium - bias the sheet
  toward **5 to 6 second scenes with two internal cuts** rather than 10 to 12 second scenes with
  four.

Either way, tell the user the number before the sheet is locked. Scene length is the one structural
decision that is cheap to change on paper and expensive to change after frames are built.

**Never generate below the four-second floor and trim.** A two-second moment costs the same as a
four-second one, so generating it alone wastes half a clip's worth of credits *and* produces a worse
cut. Merge short moments into one longer generation with internal cuts - see `story.md`.

### Batch size is decided by cost, not by habit

- **Expensive models - generate one at a time.** `gpt_image_2` at 8.5-14 credits per image means a
  batch of four costs four times as much. Default `count: 1`. If a take misses, re-roll a single
  image with a changed prompt: two sequential singles still cost less than one batch of four.
- **Cheap models - batch freely.** At 0.12 per image, `count: 4` on `soul_2` or `soul_cinematic`
  costs half a credit and gets options in front of the user faster.
- **Video - always one at a time.** Not for cost reasons but architectural ones: this is an agile
  loop, and you cannot fold scene 1's lesson into scene 2 if you generated both at once.

### Generating stills

```
generate_image({params: {
  model: "gpt_image_2",
  prompt: "<the full structured prompt>",
  aspect_ratio: "16:9",
  resolution: "2k",
  quality: "high",
  count: 1,
  medias: [{role: "image", value: "<media_id>"}]
}})
```

**Media roles differ by model.** `gpt_image_2` uses role `image`. Most others use `image_references`.
Check `models_explore(action:'get', model_id:...)` rather than guessing - a wrong role is a hard
error.

For several *different* prompts at once, use `generate_image_batch`.

### Generating a scene

```
generate_video({params: {
  model: "seedance_2_5",
  mode: "omni_reference",
  prompt: "<the scene prompt>",
  duration: 8,
  resolution: "480p",
  aspect_ratio: "16:9",
  generate_audio: true,
  medias: [
    {role: "start_image", value: "<media_id or job_id>"},
    {role: "end_image",   value: "<media_id or job_id>"},
    {role: "image_references", value: "<media_id>"}
  ]
}})
```

- **`mode: "omni_reference"`** is what makes reference images work. The default `t2v` ignores them.
- **`start_image` and `end_image` are core to this method**, not exotic. Every scene has both.
  Earlier versions of this file called `start_image` a last resort for endcards; that advice is
  superseded - it is the main mechanism for controlling composition.
- **There is no mid-scene frame role.** Internal cut frames are for the board and for writing the
  prompt, not for the model.
- **`medias[].value` accepts a media_id or a prior job_id.** A frame you just generated can be passed
  straight in by its job_id - no upload needed. Local files go through `media_upload`; web URLs
  through `media_import_url`.
- **Duration is 4 to 30 seconds, minimum 4.** A scene shorter than 4s is generated at 4 and trimmed
  in the edit.
- **Aspect ratios:** `auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16`.

### Preset interception

If a submission comes back recommending a preset instead of generating, **nothing was billed.**
Resubmit the identical request with `declined_preset_id` set to the offered preset id. Batch
submissions report this per item.

### Always preflight

```
generate_video({params: {..., get_cost: true}})
```

Returns the credit cost without submitting. **Do this before every scene and show the user the
number.** Video is where the entire budget goes.

---

## Path B - the Higgsfield web UI

**Product and multi-reference frames** - image generator -> **GPT Image 2** -> `16:9`, quality
`High`, `2K`.

**Character sheets** - image generator -> **Higgsfield Soul** -> press **CHARACTER** (Character Sheet
mode, not a normal generation) -> `2k`, batch `4/4`.

**Locations and cinematic frames** - image generator -> **Soul Cinema** -> `16:9`, `2k`, batch of 4.

**Video** - video generator -> **Seedance 2.5** -> attach the scene's **start frame** and **end
frame**, plus only that scene's references -> `16:9` -> **`480p`** -> the scene's duration -> paste
the scene prompt -> generate one. Repeat per scene. Final resolution pass at the end.

Organise assets into folders in the tool: `Characters`, `Locations`, `Objects`, `Logo`, `Product`,
`Frames`.

---

## What a film actually costs

A 30-second film under this architecture is roughly **5 scenes** and **12 to 20 frames.**

| | Typical |
|---|---|
| Character sheets, 2-3 characters, Soul | ~1 credit |
| Location plates, 1-2 locations, Soul Cinema | ~1 credit |
| Product and object sheets, GPT Image 2 | 20-40 |
| Scene frames, 12-20 at mixed models | 60-120 |
| Scene generations, 5 at 480p, with repairs | 60-120 |
| Final upscale of the cut | ~1 |
| **Total** | **~150-280 credits** |

**Frames are the cheap half of the budget and they buy the expensive half.** A frame at 8.5 credits
that prevents one bad 480p generation at 10-25 has already paid for itself, and it prevents the
round trip as well.

### Where the money actually goes

**Video generation is most of it. Soul stills are effectively free.**

- Iterate freely on characters and locations. At 0.12 a shot it barely registers.
- Be deliberate on `gpt_image_2` frames. At 8.5-14 each they are cheap relative to video but not
  free - one at a time, and make each one count.
- Guard the video stage. Every generation should be fixing a named defect or building an approved
  scene, never testing a hunch.

**Every rejection belongs at a free gate.** The concept, the element list, the scene sheet and each
scene's board cost nothing to change and each one catches a class of failure that is expensive
everywhere downstream.

### The resolution decision

Seedance supports `480p`, `720p` and `1080p`, and cost scales steeply - 1080p measured at **3.6x**
480p for the same clip.

**Generate every scene at 480p.** You are judging motion, geometry, identity, cuts and continuity,
all of which read perfectly at 480p. Never judge realism there, and never judge prettiness anywhere.

Then one final pass, chosen by deliverable:

| Deliverable | Final pass | Why |
|---|---|---|
| Client master | **re-generate locked scenes at 1080p** | true native resolution |
| Social, paid, organic, YouTube | **upscale the finished cut once** | ~0.02 cr/second - about 1 credit for a 30-second film, preserves the audio mix, and cannot change the take you approved |

Re-generating at 1080p introduces new variance - **the take you loved at 480p is not the take you
get.** Generate two, not one, and keep the 480p as fallback. If that variance is unacceptable,
upscale instead and say why.

**Deciding structure at low resolution and paying for pixels once is the single largest saving in
this pipeline.**

---

## Cost log

Keep a running line per scene: estimate, actual, generations. The user should always know what the
film has cost so far and where it went over. Nearly all overruns trace to one or two scenes that
fought, and naming them early is usually what triggers the decision to cut around a scene instead of
buying it.

---

## Runtime settings for the orchestration itself

Run in the Claude desktop app or Claude Code on a large model at high effort, with the skill
attached. Scene prompts are long, the lock set is restated across scenes, and the attachment list
changes per scene. A smaller model drops lock restatements between scenes, which is exactly the
failure mode this architecture is most exposed to.


---

## Two corrections from a measured build

**The resolution premium persists across later generations.** Requesting `width`/`height` of
1920x1080 on one clip did not just raise that clip's price - it moved the account's Seedance rate
from **2.5 to 6.5 credits per second and left it there**, on every subsequent generation, including
ones that passed no resolution parameters at all. Across a 55-second film that was **204 wasted
credits**. And the returned file was **1280x720 every time, at both rates**. Never pass
`width`/`height`; upscale the finished film once instead.

**Read the transaction log, not the balance.** Inferring a generation's cost from a balance delta
folds in everything else happening on the account. On one film this produced a reported cost of 10
credits for a run that actually cost 26, and every later estimate inherited the 2.6x error. Use
`get_cost` to preflight and `transactions` to verify. When a quoted figure later turns out wrong,
correct it plainly - the correction is more useful to the director than the original estimate was.
