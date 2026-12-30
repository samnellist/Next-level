# Zack D Films: the study (copy this exactly for What Would Happen If)

Source: 30 of his newest Shorts (Dec 2026), the 1080x1920 cover frame plus frames at about 25%, 50% and 75%
of each video, studied frame by frame. (YouTube blocks full downloads and transcripts from the cloud machine,
so the script notes come from his burned-in captions and titles.)

## 1. What his pictures look like
- **3D CG people, not photos and not cartoons.** Game-engine style characters: realistic proportions, smooth
  skin, clean soft lighting. Slightly stylised so nothing looks uncanny. Never AI glow, neon, sparkles or effects.
- **Bodies are always normal.** People stand, sit, crouch, hold things, talk to each other. Feet are on the
  ground, arms bend the normal way, two hands, five fingers. When something big happens (a fall, a sting, a crash),
  he shows the **moment before or the face reacting**, or a close-up of the hand/object, not a contorted body.
- **One plain outfit per character**: plain white or one-colour t-shirt, jeans, trainers. Solid colours only.
  The same man appears again and again, so the viewer knows him.
- **Bright clean sets.** About half the shots are on a plain **sky-blue / teal studio wall**. The rest are simple real
  places: a street, a kitchen, a car, a classroom, a prison, a pitch. Uncluttered, no fake text on things.
- **Lots of people and objects doing things**: handshakes, a queue, an arrest, a taxi ride, a graduation. Each shot
  tells one small piece of the story.

## 2. How he shoots it
- **A new shot every 1.5-2.5 s, and every shot is a different picture** (new place, new angle, or new subject).
  He never holds the same picture for two lines.
- Shot mix, roughly: 35% **close-ups** (a face reacting, a hand doing the thing, an object), 40% **medium**
  (waist-up person doing an action, two people interacting), 25% **wide** (the whole scene/place).
- **Insert shots** explain the fact: a macro of the thing, a cut-away inside the body, a simple diagram, a
  number shown big ("22", "122,000,000,000 Calories"), a white arrow drawn over the picture, a name in
  handwriting. Used sparingly, once or twice per video.
- **Faces carry the emotion**: shock (hands on head), pain (eyes shut, teeth gritted), smug, crying. Big clear
  expressions, but the body stays normal.
- The camera moves gently on every shot (slow push-in or drift). No shake, no flashes, no glitch effects.

## 3. Captions and text
- **Small-medium white text, sentence case, soft dark shadow**, 2-4 words at a time, in the lower middle
  (about 75% down). No yellow highlight boxes, no outline-heavy meme font. Clean and calm.
- No hook pill, no emoji on screen. The first spoken line plus the first picture is the hook.

## 4. Scripts
- Titles: a plain sentence and one emoji at the end. "Why Pigeons Bob Their Heads 🤔", "What If Every Dead Person
  Came Back? 😱", "Could Cyclops Roast A Marshmallow 🤔", "He Pushed Ice Until It Melted 🤨".
- Formats: **What if / Could X / Why X / How X works / a true story about one person** ("He thought stars were holes in the sky").
- Narration: calm, matter-of-fact, one storyteller voice. It starts on the question or the person straight away:
  "Imagine...", "This man...", "If you...". Every line moves the story on, there is a twist or a punchline near the end,
  and the last line is short.
- Quiet soft music only.

## 5. Topics that fit us (Sam's brief: fun, sport, funny everyday, "how good would you get")
Funny relatable situations, sport skills you could train, challenges, everyday "what if" moments.
**Not**: bugs, gross body science, abstract science.

## 6. Our recipe (what the pipeline does)
- Model: **Juggernaut XL Lightning** (OpenRAIL-M, outputs OK for monetised use), 5-6 steps, guidance ~1.5.
- Style line on every prompt: realistic 3d cgi character render, game engine quality, soft studio lighting,
  clean simple set. One main man: early 30s, short brown hair, short beard, **plain white t-shirt, blue jeans**.
- **Safe framing only**: waist-up or seated for the man (legs out of frame = no floating, no bent knees);
  close-ups of faces and hands; wide shots only of places/objects or a man standing still far away.
  **Never** prompt jumping, falling, running, kneeling or "mid-air" bodies.
- Every candidate image is checked **at full size, one at a time**: two arms, two hands, five fingers, normal
  joints, feet on the ground (if visible), one head, clothes one colour, no fake text. Any doubt, reject it.
- 8-12 different pictures per video, one per line, cycling close / medium / wide.
- Captions: white, sentence case, soft shadow (`"cap_style": "zack"`). No flashes or caption zoom punches.
- We keep our yellow hook pill for the first 2.5 s (our own retention data says it helps); everything else follows Zack.
