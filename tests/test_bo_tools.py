"""The parts added on top of the patch: safe reading, the claim, the gate, the picture check, the voice and the numbers. No network, no credits."""
import contextlib, datetime as dt, io, json, os, pathlib, shutil, subprocess, sys, tempfile, unittest
from unittest import mock
ROOT = pathlib.Path(__file__).resolve().parents[1]; TOOLS = ROOT / "channels/tools"; V2 = ROOT / "lab/odd_little_town/v2"
sys.path.insert(0, str(TOOLS))
import bo_gate, bo_look, bo_metrics as metrics, bo_slot as slot
HEAD = "# Bo Bolt: log of posts\n\n| Date | Story |\n|---|---|\n"
def git(*a, cwd=None): return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()

class Remote(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.dir = pathlib.Path(t.name)
        p = mock.patch.dict(os.environ, BO_NOW="2026-12-31T05:41:00"); p.start(); self.addCleanup(p.stop)
        self.a, self.remote = self.dir / "a", self.dir / "r.git"; git("init", "--bare", "-b", "main", str(self.remote)); git("init", "-b", "main", str(self.a))
        for k, v in (("user.name", "T"), ("user.email", "t@example.invalid")): git("config", k, v, cwd=self.a)
        log = self.a / slot.LOG; log.parent.mkdir(parents=True)
        for text in (HEAD, HEAD + "| 5 Jan 2027 17:00 | Every Lie Grows A Flower (lie_flower) |\n| extra, 30 Dec 2026 | The Sea (sea_school) |\n"):
            log.write_text(text); git("add", ".", cwd=self.a); git("commit", "-m", "x", cwd=self.a)
        git("remote", "add", "origin", str(self.remote), cwd=self.a); git("push", "origin", "main", cwd=self.a)
    def claim(self, day, story):
        with contextlib.redirect_stdout(io.StringIO()): return slot.claim(self.a, dt.date.fromisoformat(day), story)

class SlotTests(Remote):
    def test_reading_leaves_a_full_clone_alone(self):
        before = git("rev-list", "--count", "HEAD", cwd=self.a); slot.check(self.a, dt.date(2027, 1, 6))
        self.assertEqual((before, git("rev-list", "--count", "HEAD", cwd=self.a), git("rev-parse", "--is-shallow-repository", cwd=self.a)), ("2", "2", "false"))
    def test_works_from_the_shallow_sparse_clone_of_the_scheduled_task(self):
        b = self.dir / "b"; git("clone", "--depth", "1", "--filter=blob:none", "--sparse", self.remote.as_uri(), str(b)); git("sparse-checkout", "set", "channels", cwd=b)
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(slot.claim(b, dt.date(2027, 1, 6), "lend_name"), [])
        self.assertEqual(slot.held(self.a, "lend_name"), "2027-01-06"); self.assertEqual(git("status", "--porcelain", cwd=b), "")
    def test_next_skips_taken_and_claims_but_not_weekends(self):
        self.assertEqual(slot.next_free(self.a), dt.date(2026, 12, 31))
        with mock.patch.dict(os.environ, BO_NOW="2027-01-02T05:41:00"):
            self.assertEqual(slot.next_free(self.a), dt.date(2027, 1, 2)); [self.claim(f"2027-01-0{d}", f"s{d}") for d in (2, 3, 4)]; self.assertEqual(slot.next_free(self.a), dt.date(2027, 1, 6))
    def test_weekend_yes_past_no(self):
        self.assertEqual(self.claim("2027-01-09", "x1"), []); self.assertIn("over", self.claim("2026-12-30", "x2")[0])
        with mock.patch.dict(os.environ, BO_NOW="2026-12-31T15:00:00"): self.assertIn("over", self.claim("2026-12-31", "x2")[0])
    def test_a_made_story_is_never_made_again(self):
        self.assertIn("already made", self.claim("2027-01-06", "lie_flower")[0]); self.assertIn("already made", self.claim("2027-01-06", "sea_school")[0])
        (self.a / "lab/odd_little_town/cats").mkdir(parents=True); self.assertIn("already made", self.claim("2027-01-06", "cats")[0])
    def test_one_day_per_story(self):
        self.assertEqual(self.claim("2027-01-06", "lend_name"), []); self.assertIn("already has a claim", self.claim("2027-01-07", "lend_name")[0])
    def test_branch_without_a_log_does_not_block(self):
        git("checkout", "--orphan", "old", cwd=self.a); git("rm", "-rfq", ".", cwd=self.a); (self.a / "x").write_text("x"); git("add", ".", cwd=self.a); git("commit", "-m", "o", cwd=self.a); git("push", "origin", "old", cwd=self.a); git("checkout", "main", cwd=self.a)
        self.assertEqual(slot.check(self.a, dt.date(2027, 1, 6)), [])
    def test_the_real_log(self):
        log = (ROOT / slot.LOG).read_text(); self.assertTrue(slot.story_rows(log, "lie_flower")); self.assertTrue(slot.taken_rows(log, dt.date(2027, 1, 5)))

class GateTests(Remote):
    def folder(self):
        f = self.dir / "w"; f.mkdir(exist_ok=True); (f / "story.js").write_text("// sets: a\n1"); (f / "t.json").write_text('{"T": 100}'); return f
    def test_needs_day_trends_and_look_and_a_change_needs_a_new_look(self):
        f = self.folder(); learn = self.a / "channels/bo-bolt/LEARNINGS.md"; learn.write_text("## Trends seen 30 Dec, used for lend_name_two\n")
        self.assertEqual(len(bo_gate.problems(self.a, "lend_name", f)), 3); self.claim("2027-01-06", "lend_name"); learn.write_text("## Trends seen 31 Dec 2026, used for lend_name\n")
        (f / "look.json").write_text(json.dumps(dict(key=bo_look.key(f)))); self.assertIn("nobody has approved", bo_gate.problems(self.a, "lend_name", f)[0])
        (f / "look.json").write_text(json.dumps(dict(key=bo_look.key(f), answer="shot 3 is a bit dark but clear"))); self.assertEqual(bo_gate.problems(self.a, "lend_name", f), [])
        for name in ("story.js", "sets_a.js", "t.json", "engine.js"):
            old = (f / name).read_text() if (f / name).exists() else None; (f / name).write_text((old or "") + " "); self.assertIn("changed after", bo_gate.problems(self.a, "lend_name", f)[0], name)
            (f / name).write_text(old) if old is not None else (f / name).unlink()
    def test_voice_kind(self):
        f = self.folder(); self.assertEqual(bo_gate.voice(f), "draft"); (f / "t.json").write_text('{"T":1,"voice":"anatoly"}'); self.assertEqual(bo_gate.voice(f), "anatoly")
        (f / "t.json").write_text('{"T":1}'); (f / "raw.mp3").write_text("x"); self.assertEqual(bo_gate.voice(f), "anatoly", "folders from before this change")

class LookTests(unittest.TestCase):
    def test_pixels(self):
        import cv2, numpy as np
        with tempfile.TemporaryDirectory() as d:
            r = np.random.default_rng(1); good = cv2.resize(r.integers(40, 220, (24, 14, 3), np.uint8), (1080, 1920)); half = good.copy(); half[:900] = 255
            P = dict(a=good, b=good, c=np.zeros_like(good), d=half, e=good[::-1]); [cv2.imwrite(f"{d}/{k}.png", v) for k, v in P.items()]
            out = {}; [out.setdefault(n[0], []).append(w) for n, w in bo_look.pictures([f"{d}/{k}.png" for k in P])]
        self.assertEqual(set(out), {"b", "c", "d"}); self.assertIn("same picture", out["b"][0]); self.assertIn("dark", out["c"][0]); self.assertIn("burnt", out["d"][0])

class VoiceTests(unittest.TestCase):
    def test_final_voice_gives_the_same_timing_as_the_finished_video(self):
        try: import numpy, soundfile, scipy
        except ImportError: self.skipTest("sound packages are not installed")
        src = ROOT / "lab/odd_little_town/lie_flower"
        if not (src / "al.json").exists(): self.skipTest("no saved alignment")
        with tempfile.TemporaryDirectory() as d:
            for n in ("al.json", "keep.json", "voice.py"): shutil.copy(src / n, d)
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(src / "raw.mp3"), "-ac", "1", "-ar", "48000", d + "/raw.wav"], check=True)
            subprocess.run([sys.executable, str(V2 / "voice_final.py")], cwd=d, check=True, capture_output=True); new, old = json.load(open(d + "/t.json")), json.load(open(src / "t.json"))
        self.assertEqual(new["voice"], "anatoly"); self.assertAlmostEqual(new["T"], old["T"], 3); self.assertEqual(new["W"], old["W"])
    def test_final_without_the_recording_stops(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "cck_env.sh").write_text(f"export CCK_REPO={ROOT}\n")
            r = subprocess.run(["bash", str(TOOLS / "bo_voice.sh"), "final"], cwd=d, env=dict(os.environ, HOME=d), capture_output=True, text=True)
        self.assertEqual(r.returncode, 1); self.assertIn("raw.mp3 is missing", r.stdout)

class NumberTests(unittest.TestCase):
    def post(self, **k): return {"node": {"id": "p1", "status": "sent", "text": "", "sentAt": "2026-12-25T08:00:00Z", "channelService": "tiktok", "assets": [{"video": {"durationMs": 0}}], "metricsUpdatedAt": "2026-12-30T12:00:00Z", "metrics": [{"type": "views", "value": 300}, {"type": "averageTimeWatched", "value": 15}], **k}}
    def test_import_is_repeatable_and_missing_stays_missing(self):
        known = {"p1": dict(story="a", format="f", seconds=60)}; text = json.dumps(dict(edges=[self.post(), self.post(id="p2")])) + "\nmore text"
        rows, unknown = metrics.from_buffer(text, known); self.assertEqual([p["id"] for p in unknown], ["p2"]); self.assertEqual(rows[0]["shares"], "")
        all_, n = metrics.merge([], rows); self.assertEqual((n, metrics.merge(all_, rows)[1]), (1, 0)); self.assertEqual(metrics.report(all_)["snapshots"][0]["watched_pct"], 25)
    def test_verdicts(self):
        row = lambda s, w, v="300": dict(story_id=s, platform="TikTok", format="f", measured_at="2027-01-05T12:00:00Z", duration_s="60", views=v, avg_watch_s=str(w), shares="0")
        t = dict(platform="TikTok", measure="avg_watch_s", baseline=13.0, stories=list("abcde"))
        self.assertEqual(metrics.judge(t, [row(s, 20) for s in "abcd"])[0], "too early"); self.assertEqual(metrics.judge(t, [row(s, 20, "100") for s in "abcde"])[0], "too early")
        for w, v in ((20, "keep"), (12, "drop"), (14, "unclear: keep testing")): self.assertEqual(metrics.judge(t, [row(s, w) for s in "abcde"])[0], v)
    def test_the_saved_files(self):
        rows = metrics.read(ROOT / "channels/bo-bolt/stats.csv"); known = json.load(open(ROOT / "channels/bo-bolt/posts.json")); metrics.report(rows)
        self.assertTrue(rows); self.assertTrue({r["post_id"] for r in rows} <= set(known)); [metrics.judge(t, rows) for t in json.load(open(ROOT / "channels/bo-bolt/tests.json"))]
if __name__ == "__main__": unittest.main()
