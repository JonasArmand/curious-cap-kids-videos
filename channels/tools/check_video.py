"""check_video.py <file> bo|short|long : technical gate before scheduling. Exit 1 = do not publish.
Also writes /tmp/check.jpg (one picture every 2 s, or 40 in all). The eye check of that sheet is still yours."""
import sys, subprocess as sp, json, re, os
f, kind = sys.argv[1], sys.argv[2]
want = {'bo': (1080, 1920, 50, 100), 'short': (1080, 1920, 18, 60), 'long': (1920, 1080, 60, 720)}[kind]
j = json.loads(sp.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f], capture_output=True, text=True).stdout)
v = next((s for s in j['streams'] if s['codec_type'] == 'video'), None); a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None)
bad = []; ok = lambda c, m: (print(('ok    ' if c else 'FAIL  ') + m), None if c else bad.append(m))
if not v or not a: sys.exit('FAIL  picture or sound is missing')
dv, da = float(v['duration']), float(a['duration']); n, d = map(int, v['r_frame_rate'].split('/'))
ok((v['width'], v['height']) == want[:2], f"size {v['width']}x{v['height']}"); ok(n / d == 30, f'{n/d:g} fps'); ok(want[2] <= dv <= want[3], f'length {dv:.1f} s')
ok(abs(dv - da) < .25, f'picture {dv:.2f} s, sound {da:.2f} s'); ok(v['pix_fmt'] == 'yuv420p' and v['codec_name'] == 'h264', f"{v['codec_name']} {v['pix_fmt']}")
mb = os.path.getsize(f) / 1e6; ok(mb < 95, f'{mb:.0f} MB')
e = sp.run(['ffmpeg', '-hide_banner', '-i', f, '-vf', 'scale=270:-2,blackdetect=d=0.2:pix_th=0.06,freezedetect=n=0.0002:d=1.5', '-af', 'volumedetect,silencedetect=n=-50dB:d=1.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
mean, mx = (float(re.search(k + r'_volume: (-?[\d.]+)', e)[1]) for k in ('mean', 'max'))
ok(-19 <= mean <= -12, f'mean volume {mean} dB'); ok(mx <= -.8, f'max volume {mx} dB')
for k, m in (('black_start:([\\d.]+)', 'black picture'), ('freeze_start: ([\\d.]+)', 'picture stands still'), ('silence_start: ([\\d.]+)', 'silence')):
    x = re.findall(k, e); ok(not x, m + (' at ' + ', '.join(x) + ' s' if x else ': none'))
st = max(2, dv / 40); c = 10
sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-vf', f"fps=1/{st},scale={192 if kind != 'long' else 320}:-2,tile={c if kind != 'long' else 6}x{int(dv/st)//(c if kind != 'long' else 6)+1}", '-frames:v', '1', '/tmp/check.jpg'])
print('PASS: now look at /tmp/check.jpg' if not bad else f'{len(bad)} problem(s): do not publish'); sys.exit(bool(bad))
