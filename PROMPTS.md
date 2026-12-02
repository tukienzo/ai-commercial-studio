# Every prompt from the video, in order

Paste these into Claude Code with the `ai-commercial-studio` skill installed. Replace anything in
[brackets] with your own product. Wherever the video attached an image, attach yours the same way.

---

## 1. Setup

```
Set up the repository to work on our commercial.
```

Claude creates the folder structure (characters / locations / product / objects / scenes /
prompts / outputs / audio, each with LOCKED and archive subfolders) and sets up the video watcher
tool for the research step.

## 2. The idea

```
Here's my idea: [an iPhone 18 trailer commercial.]
[A girl walks into a coffee shop happy. She looks at the menu, can't decide what to order and
gets overwhelmed. She then asks her new iPhone, and Siri already knows her day. She gets her
drink and ends by smiling with her new phone.]

Before we write anything, study these references so you understand the creative direction:
[paste 5 to 7 YouTube links of real commercials in the style you want]
```

## 3. The hero character

```
Create the character sheet for our hero. Use Soul 2.0 and generate a batch of variants so we can
pick the best one. Three panels: face close-up, full body front, full body back. Flat ambient
light, plain grey ground, identical wardrobe in all three, visible skin texture, no airbrushing.
```

The fix from the video, when her white top merged into the white background:

```
Keep this image exactly as is, only replace the background with a grey background.
```

## 4. The product

```
Create an object sheet for [the unreleased iPhone 18]: front, back, side, bottom. Plain light
grey seamless background.
```

When the first output was wrong:

```
That's not the product. Here are real reference images. [attach 3 to 4 photos]
Use these as the identity source and try again.
```

## 5. The location

First attempt (no references, and it failed):

```
I'm going for a warm, dark wood, cozy environment similar to Starbucks, well lit so we can see
the main characters and their interactions inside. One coffee bar with coffee and espresso
machines, cups, etc. Then a sitting area with relaxing, comfy leather chairs and sofas.
```

The fix: attach 2 to 3 reference photos of real cafes with the vibe you want, then:

```
Here are references for the vibe I'm going for. Study them, describe what makes them feel this
way, and generate ten location plates with Soul Cinema. Three-quarter angle, two walls and a
corner, a clear lane from the door to the counter, menu board above the counter.
```

## 6. Location adjustments

The menu board first, as its own asset:

```
For the menu, instead of a chalkboard, let's use GPT Image 2 to create a single image menu
showing different drinks, with no text. Some traditional drinks and some Starbucks plastic cup
style drinks.
```

Then the plate:

```
Replace the window view since it currently shows a sidewalk with cars and real people. Swap it
for something easier to deal with, like an empty nice sidewalk with a tree, nothing too busy.
Add a front door that fits the branding of the coffee shop, positioned close to the sitting area
since that's where our hero will walk towards after entering. And use this menu image as a
reference to replace the chalkboard on the wall.
```

## 7. The side characters

```
Generate the barista, as well as a few characters that would be sitting and enjoying their time
at the coffee shop, at the sofas and tables. Test a few variants and we can pick the best ones.
Every costume low-chroma: charcoal, olive, oatmeal, denim, brown. The hero stays the only
saturated thing in the film.
```

## 8. The objects

The lit screen:

```
Use this reference image. I want you to add "18" next to it on the right so it spells
"iPhone 18", and output the image in landscape mode to fit the phone's screen. Then paste it on
the screen and send me a new object sheet.
```

The Siri screen:

```
Use the iPhone 18 product sheet as the base, keep the phone portrait, body and geometry unchanged,
and put the Siri logo at the top of the screen with a colorful glow underneath it.
```

The drink:

```
Create an object sheet of an iced matcha latte in a plain unbranded clear plastic cold cup.
Front, three-quarter and top-down views. Nothing printed on the cup.
```

## 9. The script and the shotlist

```
Every asset is locked. Refine the script using the skill: lock the dialogue word for word, then
build the scene sheet with exact timings derived from the audio, and write the video prompt for
every scene. Output the director's shotlist as an HTML page.
```

## 10. The voices

```
Build me an HTML page of Higgsfield voices that could work for each of the three roles, with a
preview for each so I can hear them before choosing.
```

## 11. Storyboards and fixes

Scene 1, when the cafe came back empty:

```
Very good. The barista and the customers do not appear anywhere in the storyboard. Also ditch
frame 2, it won't be needed.
```

Scene 2:

```
Frame 2 would look better as a close-up shot from the back. Redo that frame.
```

Scene 4:

```
For frame 3 keep everything the same, just let Katy look at her phone instead of the menu.
```

Scene 6:

```
For the end scene I want you to extend her arm to bring the phone closer to camera so it appears
bigger, and use the iPhone 18 screen reference since right now the phone shows an empty white
screen.
```

## 12. Assembly

```
All 6 final clips are locked, but each one has its own background music. Merge all scenes
together into one final video, then use the Python script inside our skill to strip the
background music, so the final result is all the clips merged with no background music but
keeping every sound effect and voice line intact.
```

## 13. Sound design

```
Analyze the final video and add Siri's voice and the barista's voice, since these didn't make it
into the film by Seedance, placing each at the timestamp that actually fits without talking over
Katy's line. Then, start the video with [track 1] as the background soundtrack, and once we reach
the scene where her expression changes, bring in a fantasy emotional drone swell that builds up
and then decays as her expression settles. Right as it decays, switch into [track 2], and
continue that track all the way to the end of the video.
```

## 14. Upscale

```
Take the final merged video and upscale it to 1080p, keeping every sound effect, voice line, and
music track exactly as they are.
```
