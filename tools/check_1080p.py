"""check_1080p.py <job>: delete any clips_1080p file ffprobe cannot read (a download cut off part way, 2026-12-14)
and clear its 'up' record so the next upscale run fetches it again. Prints the clip numbers it reset."""
import sys, os, json, subprocess, glob
j = sys.argv[1]; S = os.path.join(j, 'flow_api.json'); st = json.load(open(S)); bad = []
for f in sorted(glob.glob(os.path.join(j, 'clips_1080p', 'C*.mp4'))):
    if subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True).returncode:
        n = str(int(os.path.basename(f)[1:3])); os.remove(f)
        t = os.path.join(j, 'takes', os.path.basename(f))
        if os.path.exists(t): os.remove(t)
        (st.get('clips', {}).get(n) or {}).pop('up', None); bad.append(n)
if bad: json.dump(st, open(S, 'w'), indent=1)
print('BROKEN_1080P_RESET', bad if bad else 'none')
