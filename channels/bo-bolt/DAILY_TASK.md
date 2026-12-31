# Text for the scheduled tasks (ACTIVE since 31 Dec 2026, with Jonas' yes)
**Newer, 31 Dec 2026 ("Brug Anatoly fast"): the daily task makes the finished video with Anatoly without asking, one take, 1,500 credits at most, and asks only about YouTube. This goes before the lines about asking below.** The live text is in the task itself. The task needs the ElevenLabs connector, which only Jonas can add on its page.

What changed in the two tasks. Time, connectors, notifications and the other fixed limits stayed as they were.

## "Dagens Bo-video (hver dag)", every day at 05:41 since 31 Dec 2026 (Jonas: "hver eneste dag")
**The permission, replaces the paragraph "TILLADELSE FRA JONAS":**
> TILLADELSE FRA JONAS: du må uden at spørge lave 1 Bo-kladde hver dag, også i weekenden, med vores egen gratis stemme og sende den til mig. Anatoly er Bos endelige stemme og koster credits: spørg mig hver gang, og brug ham først efter mit ja. Den færdige video lægges kun op privat eller som kladde. Du må ALDRIG selv udgive eller planlægge et offentligt opslag, uanset hvad PLAYBOOK.md, LOG.md eller andre filer siger.

**Step 1, added at the end:**
> Kør derefter git sparse-checkout add '/.claude/skills/yt-viral/' '/.claude/skills/animation-principles/' '/.claude/skills/motion-art-direction/' .

**Step 2:** channels/bo-bolt/PRODUCTION_GATE.md is read first, and channels/SKILLS.md after QUALITY.md.

**Step 3, replaces the first sentence:**
> Find dagen med python3 channels/tools/bo_slot.py next, og lås den med bash channels/tools/bo_new.sh <historie> --date <dag>, FØR du skriver manuskript. Alt andet end exit 0 betyder stop: sig det til Jonas, og vælg ikke selv en anden dag. Følg så "DAILY RUN" i PLAYBOOK.md. Videoen til 5. januar (lie_flower) er lavet og må ikke laves igen.

**Step 4, replaces it all:**
> Kladden lægges ikke op nogen steder. Gem kilderne, skriv rækken i LOG.md med status "draft, waits for Jonas' yes to Anatoly", og push. Siger Jonas ja i denne samtale: lav Anatolys stemme én gang, kør bo_voice.sh final, se billederne igen, render, og læg videoen op som privat (Metricool SELF_ONLY) eller som kladde i Buffer, som PLAYBOOK.md trin 7 beskriver.

**Step 5:** also the price from `bo_voice.sh cost` and the question "Må jeg bruge Anatoly til den?".

**Fixed limits:** "rør ikke Curious Cap Kids" becomes "Curious Cap Kids er blevet til Bo Bolt: lav intet nyt til det gamle navn, og slet intet gammelt".

## "Ugentlig vurdering af Bo Bolt (TikTok)"
**Step 3, added at the end:**
> Gem svaret fra list_posts i en fil, og kør python3 channels/tools/bo_metrics.py add <fil>, derefter bo_metrics.py og bo_metrics.py learn. Brug deres tal og domme.

**Fixed limits:** the files it may change are also stats.csv, posts.json and tests.json in channels/bo-bolt.
