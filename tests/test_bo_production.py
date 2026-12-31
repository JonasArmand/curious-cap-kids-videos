import concurrent.futures, datetime as dt, importlib.util, os, pathlib, shutil, subprocess, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/"channels"/"tools"/(name+".py"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
slot=module("bo_slot"); metrics=module("bo_metrics")

class SlotTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.dir=pathlib.Path(self.tmp.name)
        self.remote=self.dir/"remote.git"; self.a=self.dir/"a"; self.b=self.dir/"b"
        self.git("init","--bare",str(self.remote))
        self.git("init","-b","main",str(self.a))
        self.git("config","user.name","Test",cwd=self.a); self.git("config","user.email","test@example.invalid",cwd=self.a)
        p=self.a/slot.LOG;p.parent.mkdir(parents=True)
        p.write_text("# Bo Bolt: log of posts\n| 5 Jan 2027 17:00 | lie_flower | TAKEN |\n")
        self.git("add",".",cwd=self.a);self.git("commit","-m","fixture",cwd=self.a)
        self.git("remote","add","origin",str(self.remote),cwd=self.a)
        self.git("push","origin","main",cwd=self.a)
        self.git("clone","-b","main",str(self.remote),str(self.b))
    def tearDown(self): self.tmp.cleanup()
    def git(self,*a,cwd=None):
        return subprocess.run(["git",*a],cwd=cwd,check=True,capture_output=True,text=True).stdout
    def test_jan5_taken(self):
        self.assertIn("lie_flower",slot.check(self.a,dt.date(2027,1,5))[0])
    def test_real_log_jan5(self):
        self.assertTrue(any("lie_flower" in s for s in slot.taken_rows((ROOT/slot.LOG).read_text(),dt.date(2027,1,5))))
    def test_other_branch_taken(self):
        self.git("checkout","-b","other",cwd=self.a)
        with (self.a/slot.LOG).open("a") as f:f.write("| 6 Jan 2027 | another-story | draft |\n")
        self.git("add",".",cwd=self.a);self.git("commit","-m","branch only",cwd=self.a)
        self.git("push","origin","other",cwd=self.a)
        self.assertTrue(any("another-story" in x for x in slot.check(self.b,dt.date(2027,1,6))))
    def test_race_exactly_one(self):
        date=dt.date(2027,1,7)
        def attempt(repo):
            try:return not slot.claim(repo,date,"test")
            except slot.Blocked:return False
        with concurrent.futures.ThreadPoolExecutor(2) as ex: results=list(ex.map(attempt,[self.a,self.b]))
        self.assertEqual(results.count(True),1)
        self.assertTrue(slot.check(self.b,date))
    def test_missing_remote_fail_closed(self):
        self.git("remote","set-url","origin",str(self.dir/"missing"),cwd=self.a)
        with self.assertRaises(slot.Blocked):slot.check(self.a,dt.date(2027,1,6))
    def test_failed_log_still_reserved(self):
        self.assertEqual(slot.taken_rows("| 5 Jan 2027 | failure | failed |",dt.date(2027,1,5)),["failure"])

class MetricsTests(unittest.TestCase):
    def row(self,**kw):
        return dict(story_id="a",platform="TikTok",format="world",measured_at="2027-01-05T12:00:00+01:00",duration_s="40",views="300",avg_watch_s="20",shares="3",**kw)
    def test_math_and_independent_platforms(self):
        a=self.row();b=dict(a,platform="YouTube Shorts",views="100");c=dict(a,measured_at="2027-01-06T12:00:00+01:00",views="400",shares="4")
        out=metrics.report([a,b,c]);self.assertEqual(len(out["snapshots"]),2)
        t=next(x for x in out["snapshots"] if x["platform"]=="TikTok")
        self.assertEqual(t["watched_pct"],50);self.assertEqual(t["shares_per_1000"],10)
        self.assertTrue(all(x["interpretation"]=="too early" for x in out["groups"]))
    def test_missing_is_not_zero(self):
        r=metrics.report([dict(self.row(),shares="",avg_watch_s="")])["snapshots"][0]
        self.assertIsNone(r["shares_per_1000"]);self.assertIsNone(r["watched_pct"])
    def test_bad_values(self):
        for v in ["nan","-1","inf"]:
            with self.assertRaises(ValueError):metrics.report([dict(self.row(),views=v)])
class ScriptTests(unittest.TestCase):
    def test_literal_parser_no_execution(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"voice.py";stamp=pathlib.Path(d)/"stamp"
            p.write_text(f"L = [__import__('pathlib').Path({str(stamp)!r}).touch()]")
            r=subprocess.run(["python3",str(ROOT/"channels/tools/bo_script_check.py"),str(p)],capture_output=True)
            self.assertNotEqual(r.returncode,0);self.assertFalse(stamp.exists())
    def test_single_sentence(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"voice.py";p.write_text('L = ["In my town, cats talk."]')
            r=subprocess.run(["python3",str(ROOT/"channels/tools/bo_script_check.py"),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,0,r.stderr);self.assertIn("RESULT:",r.stdout)
if __name__=="__main__":unittest.main()
