"""raw_words.py <slug> [slug...]: script words of each newest raw clip that are not heard in it.
Run it as soon as a video's clips are in, before the first render. Numbers and foreign food names
are often only spelled differently ("20" / "twenty"); a real missing word needs a new take."""
import sys, json, os, re, subprocess, tempfile
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b = os.environ.get("KIT_BATCH") or open(os.path.join(KIT, ".batch")).read().strip()
nz = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ")).split()
num = lambda f: int((re.search(r"_r(\d+)", f) or [0, 1])[1])
for s in sys.argv[1:]:
    job = os.path.join(KIT, "jobs", f"{b} - {s}")
    for c in json.load(open(job + "/input/pack.json"))["clips"]:
        fs = [f for f in os.listdir(job + "/clips") if re.match(r"C%02d(_r\d+)?\.mp4$" % int(c["n"]), f)]
        if not c.get("line") or not fs:
            continue
        with tempfile.NamedTemporaryFile(suffix=".wav") as w:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", job + "/clips/" + max(fs, key=num), "-ac", "1", "-ar", "16000", w.name], check=True)
            heard = subprocess.run([sys.executable, KIT + "/tools/words.py", w.name], capture_output=True, text=True, check=True).stdout.strip().split("\nfirst")[0]
        miss = [x for x in nz(c["line"]) if x not in set(nz(heard))]
        if miss:
            print(s, "clip", c["n"], "NOT HEARD", miss, "| heard:", heard)
print("checked")
