---
name: yt-seo
description: Build the full metadata pack for a video — final title, description, tags, chapters, pinned comment and end-screen plan. Use when a video is ready to upload or the user asks for a description/tags.
---

# /yt-seo — Metadata Pack

Metadata serves two audiences: the algorithm (classification) and the
human (trust + clicks). Write for the human first; the algorithm reads
what humans reward.

## Deliverables (all six, every time)

1. **Final title.** From /yt-package's winner. ≤60 chars, keyword
   front-loaded, no clickbait the video doesn't pay off.
2. **Description.**
   - Line 1-2: the promise restated with the primary keyword, written as a
     hook — this is what shows in search results.
   - Paragraph 2: what the viewer gets, as 3-5 concrete bullets.
   - Chapters (if the video is 3+ minutes and sectioned).
   - Resources/links mentioned on screen.
   - One honest line about the channel + subscribe reason.
   - 3 hashtags max, at the very end, actually relevant.
3. **Tags.** 8-15 tags: the exact primary keyword, 3-4 close variants,
   2-3 broader category terms, 1-2 question forms ("how to..."), common
   misspellings only if genuinely searched. Tags are a minor signal —
   spend 3 minutes here, not 30.
4. **Chapters.** Timestamps from the script/edit, named as mini-titles
   (benefit-led, not "Part 1"). First chapter must be 00:00.
5. **Pinned comment.** One of: a genuine question that invites answers, a
   bonus tip not in the video, or a correction/update. Written to be
   replied to — end with a question.
6. **End screen + cards plan.** End screen: the ONE next video that
   continues this topic (not "latest upload" by default). Cards: at the
   moment a related video is mentioned on screen, not at random times.

## Keyword method

- Primary keyword = the exact phrase a viewer would type. Verify it
  exists in autocomplete; if it doesn't, the video is browse-led and the
  title should optimise for curiosity instead — say which mode you're in.
- Secondary keywords go in the description's first paragraph naturally.
  Never stuff; a keyword repeated 5 times reads as spam to both audiences.

## Output format

```
MODE: search-led / browse-led
TITLE: ...
DESCRIPTION: (full text, ready to paste)
TAGS: ...
CHAPTERS: ...
PINNED COMMENT: ...
END SCREEN: ... | CARDS: ...
```

## Rules

- No misleading metadata, ever — a title/description the video doesn't
  deliver is a policy risk and a trust cost (see /yt-safety).
- Don't promise "timestamps in description" for chapters you haven't
  verified against the final edit.
