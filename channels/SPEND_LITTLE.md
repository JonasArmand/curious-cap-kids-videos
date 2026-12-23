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

## Gemini as a helper (not connected yet)
Tested 23 Dec 2026: the shell may not reach `generativelanguage.googleapis.com`, and there is no key. The Vercel connector reaches Gemini, but only with text and it costs credits: do not use it without Jonas' yes.
Worth it when connected: Gemini can watch the finished Bo video WITH sound, which we cannot. It answers the ten questions in QUALITY.md; you decide what to change. It does not write or publish. Bo only: Google's terms do not allow the API in services aimed at people under 18, so keep it away from Curious Cap Kids.
