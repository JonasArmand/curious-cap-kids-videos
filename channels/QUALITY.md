# Quality: what the skills taught us (both channels)
On 23 Dec 2026 all 1,186 skills in JonasArmand/claude-skills were sorted by name and description, and the ones about film, story, sound, 3D and social were read. This page holds what is worth using, so a run does not have to read them all again. Read this page in every production run.

## Where it comes from
| Skill | What we took | Where it lives now |
|---|---|---|
| threejs-skills | rim light, soft highlights, glow, focus blur, shadow in creases | `lab/odd_little_town/v2/post.js` |
| blocky-3d-story-video | rhythm of stories with millions of views, crease shadows, the look sheet | `bo_script_check.py`, checklist below |
| 2d-vintage / 2d-modern / vox-style (`tools/STANDARDS.md`) | voice first, music and effects around it, -14 LUFS | `finish_mix.py` |
| hyperframes (story, motion, sound, review, character) | acting, cause on screen for every sound, how to review | rules below |
| sakuga-vfx | squash, overshoot, impact burst, things leave by shrinking | `take()`, `hop()`, `burst()` in v2/engine.js |
| youtube-agent | hooks, titles, chapters, SEO, retention | Curious Cap Kids, steps 3 and review |
| tiktok-strategist, social | one format until it works, how to read the numbers | weekly review |
| humanizer | captions and descriptions without AI phrases | captions, titles, descriptions |
| animation-principles, motion-art-direction, motion-doctrine (24-25 Dec 2026) | one hero per shot, reaction on the same frame as its cause, 0.3-0.7 s still before the big moment, one wow per video, camera travels with a purpose instead of things wobbling | first used in Bo `look_up` |

Looked at and left out: lemo-opuscar, style-sampling, vintage-dossier (other styles; Jonas has chosen his), the avatars in blocky-3d-story-video (the proportions of another company's game), agnes-video (needs its own AI video service), premiere-pro-mcp (needs Jonas' computer), all advertising skills (paid). When a new video, story, sound or 3D skill turns up in the repo, the weekly review reads it and adds a line here if it makes the videos better.

## Story
- One thing the viewer remembers. Everything else serves it.
- Design the twist first; plant its clue early as a throwaway detail; pay every detail off or cut it.
- The twist explains the start in a new way. It does not add new magic at the end.
- About 3 words a second, typical sentence 5-7 words, a quarter to a half of them 4 words or fewer.
- The strongest characters fail first. Nobody is punished. The last line is a small joke that points back.

## Acting
- A face never snaps to a new mood: small wind-up, squash, new face, settle (`take`).
- Offset the parts: the head leads, arms follow a few frames later. Never both arms, both eyes or a whole crowd in step.
- One read at a time: show where to look, do the action fast, then hold the reaction 0.3-0.7 s.
- Contact sells it: feet on the ground, hands on the prop, eyes on what they look at.
- A picture must not only repeat the word. Show the cause, the result or somebody's reaction.

## Picture
- The subject is clear at once: different brightness from the background, background softer, nothing important behind text.
- The camera always moves a little. Hard cuts. A shot that has said its thing is over.
- Cover the words: do the pictures still tell the story? Look at it at phone width (360 px).

## Sound
- `finish_mix.finish(voice, music, effects, SR, 'mix.wav')`: the voice is on top, always. Effects about 8 dB under it, music about 18 dB under while somebody talks, -14 LUFS in total. No loudnorm afterwards.
- Every effect has a cause on the screen, its hit lands on that frame or one frame later, never early. Few and exact. Not the same sound every time.
- Music may stop dead before the punchline.

## The look review (after the stills AND after the render)
Answer each with the time of the worst place. Write notes as `t=4.2 s, where, problem -> change`. Fix everything that breaks the story or looks wrong before publishing.
1. Would a stranger understand the first picture in one second, without sound?
2. Is there any shot where you must explain what you see?
3. Does each shot cause the next?
4. Heads, hands and props whole, on the ground, not inside each other, not behind text?
5. Does the subject stand out from the background in every shot?
6. Do the faces change with the words? Does anybody stand frozen?
7. Is there a dead second? Anything too short to understand?
8. Does the twist get enough time?
9. Does the last shot make you want to see the first one again?
10. Is it as good as the best one we have made? (Bo: red_button, finished look. Kids: the ant video.)
If helpers can be started, let one that has not seen the work answer the ten questions from the contact sheet alone.

## Bo Bolt regression pass
Before rendering, use the visual, voice and rights checks in bo-bolt/PRODUCTION_GATE.md; review starting frame, season reset, face/prop intersections, light clipping, necklace position and safe captions. Log shot/time and manual reviewer approval. A technical pass or sampled contact sheet is never proof of visual quality.
