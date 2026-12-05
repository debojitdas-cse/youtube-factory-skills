---
name: yt-safety
description: Pre-publish safety check — copyright, reused content, misleading metadata, AI disclosure and policy risks. Use before any upload, or when the user asks whether something is allowed, safe, or monetisable.
---

# /yt-safety — Pre-Publish Safety Check

One strike or one reused-content rejection costs more than any single
video earns. Run this check before every publish. Nothing here is legal
advice — it is a risk checklist; when in doubt, the answer is "don't, or
verify on the official policy pages first."

## The checklist

### 1. Copyright
- [ ] Every clip, image, song and sound effect is: original, licensed,
      public domain, or used under a licence you can show (keep receipts)
- [ ] Music: "no copyright" claims from random channels are NOT a licence.
      Prefer the platform's own audio library or licences you hold.
- [ ] Short excerpts of others' work only where genuinely commentary/
      criticism with your own analysis dominating — and still expect
      claims; a claim is not a strike, but plan for it.
- [ ] No watermarks stripped, no re-uploaded content presented as yours.

### 2. Reused content (monetisation)
- [ ] The video adds substantial original commentary, analysis or
      transformation — not a compilation, reaction-by-replay, or
      slideshow of others' material with music over it.
- [ ] Repurposed own content is re-edited with new framing (see
      /yt-repurpose), not re-uploaded as-is.
- [ ] Templates/AI assistance still leave a clearly human creative
      contribution visible in the final work.

### 3. Metadata honesty
- [ ] Title/thumbnail promise = what the video delivers (see /yt-package)
- [ ] No misleading thumbnails (fake screenshots, fake results, people
      who aren't in the video)
- [ ] Description and tags describe THIS video, not a trending stranger's

### 4. AI / synthetic media disclosure
- [ ] Realistic AI-generated or altered content (faces, voices, events)
      is disclosed with the platform's altered-content setting at upload
- [ ] AI voices presenting as a real, named person = never
- [ ] Clearly unrealistic/animation/AI-assisted editing (captions,
      cleanup, B-roll generation that isn't impersonating reality)
      generally needs no label — but when unsure, disclose; the checkbox
      costs nothing.

### 5. Content policy quick scan
- [ ] No dangerous challenges, graphic shock content, or harassment
- [ ] Health/finance claims are careful, sourced, and not guaranteed
      outcomes ("I earned X" needs proof and typical-results honesty)
- [ ] Kids in or targeted by the content? Then made-for-kids and its
      rules apply — set it correctly.
- [ ] Giveaways/contests follow platform contest rules; no engagement
      scams ("sub to win" without a real prize flow).

## Output format

```
SAFETY CHECK: <video>
BLOCKERS (must fix before publish): ...
RISKS (publishable, but know them): ...
DISCLOSURES NEEDED AT UPLOAD: ...
VERDICT: publish / fix first / don't publish
```

## Rules

- A BLOCKER stops the publish. Do not soften a blocker into a risk to be
  agreeable.
- "Other channels do it" is not evidence of safety.
- When a policy question is genuinely ambiguous, name the ambiguity and
  point to the official policy page rather than guessing.
