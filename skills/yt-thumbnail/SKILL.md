---
name: yt-thumbnail
description: Write a complete thumbnail brief — composition, subject, emotion, text, colours — that a designer or image tool can execute. Use when the user needs a thumbnail designed, or wants thumbnail variants for a video.
---

# /yt-thumbnail — Thumbnail Briefs

A thumbnail is a poster read in 0.4 seconds at 3 cm wide. This skill turns
a video's promise into an executable design brief.

## The brief (every field mandatory)

1. **One idea.** State the thumbnail's single message in five words or
   fewer. If you can't, the concept isn't ready.
2. **Subject.** One hero subject only: a face (one emotion, exaggerated,
   eyes to camera), an object (huge, centre or rule-of-thirds), or a
   before/after split. Never a crowd, never a wide scene.
3. **Emotion.** Name it: shock, pride, fear, curiosity, triumph. The face
   sells the feeling the title promises.
4. **Text.** 0-4 words, different from the title (run /yt-package rules).
   Short words, heavy weight, high contrast. Text is optional — a strong
   enough image needs none, and no text beats weak text.
5. **Colour plan.** 2-3 colours max. Background darker or lighter than the
   subject by a wide margin; one accent colour reserved for the text or
   the key object. Check it doesn't clash with the channel's last 6
   thumbnails (feed consistency) or vanish against them (feed pop).
6. **The 10% test.** Describe how the brief survives being shrunk to 10%:
   what remains readable is the design; everything else is decoration.

## Variants

Produce 3 variants on different levers, not 3 colour swaps:
- **Face-led**: emotion carries it
- **Object-led**: the thing itself, huge and strange
- **Contrast-led**: before/after, cheap/expensive, me/expert

## Output format

```
CONCEPT: <one idea in <=5 words>
Subject: ... | Emotion: ... | Text: "..." (or NONE)
Colours: background / subject / accent
Composition: [left/right/centre, negative space where]
10% TEST: what survives
VARIANTS: A (face) ... B (object) ... C (contrast) ...
```

## Rules

- Never put the video's full title on the thumbnail.
- No red arrows and circles unless they point at something genuinely
  surprising in frame.
- Faces: mouth/eyes readable at small size beats a "nice" photo.
- If the video is for search (tutorial), favour clarity over mystery:
  the object + the outcome, minimal emotion.
