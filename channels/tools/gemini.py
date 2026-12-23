"""Gemini as Bo's helper. No key in here: the network secret in the cloud environment adds it to requests for generativelanguage.googleapis.com.
gemini.py watch <video.mp4>          : watches AND listens, answers the review questions
gemini.py draft "<series>" ["idea"]  : 3 story drafts with different twists, to choose from and rewrite
Not connected = says so and ends normally; go on without it. Bo only, never Curious Cap Kids (Google's terms: not for services aimed at under 18)."""
import sys, os, json, base64, subprocess, tempfile, urllib.request, urllib.error
B = 'https://generativelanguage.googleapis.com/v1beta/'; D = os.path.dirname(os.path.abspath(__file__)); R = lambda p: open(os.path.join(D, '..', p)).read()
def call(path, body=None):
    q = urllib.request.Request(B + path, json.dumps(body).encode() if body else None, {'Content-Type': 'application/json'}); return json.load(urllib.request.urlopen(q, timeout=240))
try: names = [m['name'] for m in call('models?pageSize=200')['models'] if 'generateContent' in m.get('supportedGenerationMethods', [])]
except Exception as e: sys.exit(print('Gemini is not connected (' + str(e)[:90] + '). Go on without it.'))
flash = sorted(n for n in names if 'flash' in n and not any(x in n for x in ('lite', 'image', 'tts', 'live', 'preview', 'audio', 'latest'))); model = flash[-1]
if sys.argv[1] == 'watch':
    t = tempfile.mktemp('.mp4'); subprocess.check_call(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[2], '-vf', 'scale=540:-2', '-c:v', 'libx264', '-crf', '30', '-c:a', 'aac', '-b:a', '96k', t])
    parts = [{'inline_data': {'mime_type': 'video/mp4', 'data': base64.b64encode(open(t, 'rb').read()).decode()}}, {'text': 'You see this short 3D cartoon for the first time, on a phone, with sound. Be a strict editor.\nA) Answer each question below in one line, with the time of the worst place.\nB) Sound: is every word of the narrator clear? Any effect too loud, early, late or annoying? Does the voice say a word wrongly?\nC) Where would you swipe away, and why?\nD) The three changes that would help most, each as: t=..s, where, problem -> change. Say "nothing" if nothing matters.\n\n' + R('QUALITY.md').split('## The look review')[1]}]
else:
    parts = [{'text': 'Write 3 different drafts for a 35-45 s story told by the cartoon boy Bo about his town. Series: ' + sys.argv[2] + ('. Idea: ' + sys.argv[3] if len(sys.argv) > 3 else '') + '. Per draft: the twist in one line, then the spoken lines (90-120 words, one line per beat), then 3 new funny things to see. No brands, games, real people or known stories. Different from everything in the log.\n\n' + R('bo-bolt/PLAYBOOK.md').split('## The week')[0] + R('QUALITY.md').split('## Acting')[0].split('## Story')[1] + R('bo-bolt/LOG.md') + R('bo-bolt/IDEAS.md')}]
try: r = call(model + ':generateContent', {'contents': [{'parts': parts}]})
except urllib.error.HTTPError as e: sys.exit(print('Gemini said no:', e.code, e.read().decode()[:200], '. Go on without it.'))
print(model + '\n' + ''.join(p.get('text', '') for p in r['candidates'][0]['content']['parts']))
