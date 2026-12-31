# Which skill for which step (Bo Bolt)
Read one or two per step, not all. Our own numbers (`bo_metrics.py`) and "From Jonas" in LEARNINGS.md win over any skill. All were read for safety on 31 Dec 2026: no hidden instructions, no code that sends anything.
The scheduled task leaves `.claude/skills/` out of its clone to save room. Fetch only what you need: `git sparse-checkout add '/.claude/skills/yt-viral/'`.

| Step | Skill (in `.claude/skills/`) | Use it for |
|---|---|---|
| Research, trends | yt-viral | a video against its own channel's normal, not raw views |
| | tiktok-strategist | first 3 seconds, series, watching without sound. Skip ads, influencers and its target numbers (not checked) |
| Story | yt-script, yt-shorts | hooks and self-contained short tests; THE WORLD RECIPE in PLAYBOOK.md is the main one |
| Title, caption | yt-package, short-video-distribution | title, caption and lengths per platform; the approval gate before anything goes out |
| Acting, movement | animation-principles | anticipation, weight, follow-through, easing |
| Camera, look | motion-art-direction, threejs-lighting | one idea per shot, contrast, rhythm. Our engine is its own: take the idea, not the code |
| Effects | sakuga-vfx, threejs-postprocessing | hits, bursts, glow |
| Numbers | yt-retention | a retention curve exported from YouTube Studio by Jonas |

Licences: tiktok-strategist Apache-2.0; short-video-distribution, animation-principles and motion-art-direction MIT; each has its LICENSE file. Copied from JonasArmand/claude-skills.

Looked at and left out: **blocky-3d-story-video** has no licence, so it is read in JonasArmand/claude-skills and not copied into this public repo. **motion-doctrine** says the same as motion-art-direction. **review-animations** is about buttons and web pages. **market-research** is about companies.
