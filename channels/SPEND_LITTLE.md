# Spend little (Jonas, 23 Dec 2026: use the skills that lower the use of credits)
What costs is what you READ and what stays in the conversation, not the rendering. Same quality, less text:
1. **Read the one-page guides, not the engines**: `lab/odd_little_town/v2/API.md` for Bo, `toon/API.md` for Cap and Pip. Do not open whole code files, old stories or old logs. Look up single lines with grep.
2. **Use the scripts** in channels/tools. Do not rebuild what they do, do not print their code.
3. **One contact sheet** instead of many pictures. Full size only for a shot that looks wrong.
4. **Print little**: `| tail -3`, no file dumps, connector answers with `_save_result_to_file` when they are long.
5. **Write each file once**, small edits after that. No plans, reports or summaries nobody asked for.
6. Do not start helper agents. Wait for renders with one long wait, not many checks.
7. Skills in JonasArmand/claude-skills that this comes from: `caveman` (short answers, all facts kept), `ponytail` (the smallest change that solves it fully; reuse before writing), `writing-for-agents` (short guides for the next run). Everything needed is on this page: do not load them again.
8. When a run had to read much code to find something out, add that one line to the API page so that the next run does not have to.
Never save on: looking at every shot, checking facts, the technical check, honesty about what was not checked.

## Gemini is not used (Jonas, 23 Dec 2026)
Do not try it, set it up or suggest it again unless Jonas brings it up. Why: the scheduled tasks have no place to keep the key (Settings > Capabilities > Credentials only takes keys that an enabled plugin asks for), and the key must never be in a chat, a file or this public repo. `channels/tools/gemini.py` is left over and was never tried with a key.
