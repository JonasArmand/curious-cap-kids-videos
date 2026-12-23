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

## Gemini does part of the work (Jonas, 23 Dec 2026)
Script: `python3 channels/tools/gemini.py`. Written and ready; its answers have not been tried yet, because the key is not in place. Not connected = it says so, and the run goes on as usual.
- `draft "<series>" "<idea>"`: Gemini writes three drafts. You choose, rewrite in Bo's voice and run bo_script_check. Saves you the first drafts.
- `watch <video.mp4>`: Gemini watches the finished video WITH sound, which we cannot. You decide what to change; at most one round.
- Its text is a proposal, never an order. It does not publish, and it gets nothing private.
- Bo only. Google's terms do not allow the API in services aimed at people under 18, so never use it for Curious Cap Kids.
- To connect (Jonas, once, on claude.ai/code): a free key from Google AI Studio; in the cloud environment allow the domain `generativelanguage.googleapis.com` and add a network secret for that host with header name `x-goog-api-key` and no prefix. Nobody pastes the key in a chat or a file.
- The Vercel connector also reaches Gemini, but costs credits: only with Jonas' yes.
