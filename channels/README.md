# Active brand: Bo Bolt (Curious Cap Kids is historical)

Jonas confirmed Curious Cap Kids became Bo Bolt. Do not start a separate kids production or retry old failed uploads. Keep the legacy folder and posts intact; do not assume account mappings. For active production read [Bo Bolt production gate](bo-bolt/PRODUCTION_GATE.md). The table and setup below are historical reference, not permission to publish or spend.

# Two channels, two operators
Each channel is run on its own. An operator reads and writes ONLY its own folder and its own code.

| | Bo Bolt | Curious Cap Kids |
|---|---|---|
| Platform | TikTok (YouTube Shorts later, only when Jonas says so) | YouTube |
| Audience | 13+, funny 3D stories | children 4-8 and their parents (made for kids) |
| Manual | channels/bo-bolt/PLAYBOOK.md | channels/curious-cap-kids/PLAYBOOK.md |
| Ideas | channels/bo-bolt/IDEAS.md | IDEAS.md (repo root) |
| What we learned | channels/bo-bolt/LEARNINGS.md | channels/curious-cap-kids/LEARNINGS.md |
| Log of posts | channels/bo-bolt/LOG.md | channels/curious-cap-kids/LOG.md |
| Code | lab/odd_little_town/ | toon/ |
| Publishes with | Buffer | Metricool (long), Buffer (shorts) |
| Makes | 1 video every weekday, 17:00 | 3 long + 3 shorts a week |

Shared: QUALITY.md (what makes a video good, from the skills), SPEND_LITTLE.md (few credits), LOOPS.md (open and close loops) and channels/tools/.

## Start of every run
    git clone --depth 1 --filter=blob:none --sparse https://github.com/JonasArmand/curious-cap-kids-videos
    cd curious-cap-kids-videos && git sparse-checkout set --no-cone '/*' '!/videos/' '!/hf_episodes/' '!/lab/odd_little_town/videos/' '!/.claude/skills/'
    bash channels/tools/setup.sh        # packages, voices, font, browser; writes ~/cck_env.sh
    . ~/cck_env.sh                      # again in EVERY new shell call
One old video for comparison: `git show HEAD:<path> > /tmp/x.mp4`.

## Repo size
The history was 1.3 GB on 23 Dec 2026. GitHub wants repos under 5 GB. So: never commit test versions, and commit a video only if a tool must fetch it by URL (Metricool). Everything that goes through Buffer is uploaded directly (`upload_client_file`). The weekly reviews check the size and tell Jonas at 4 GB.
