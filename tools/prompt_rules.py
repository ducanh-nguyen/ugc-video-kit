#!/usr/bin/env python3
"""Standing prompt rules added to every photo/clip prompt just before flow_api.py sends it (owner, 2026-12-22).
  per character (assets/cast/presets.json): "look" = lines that must hold in every photo and clip (watch wrist, hair...),
                                            "language" = added to the Voice: line of every clip that speaks.
  for everyone (assets/cast/prompt_rules.json): {"rules": [{"kinds": ["photo","clip"], "if": regex, "unless": regex, "text": ...}]}
A rule already in the prompt is not added twice. What was sent is logged in JOB/logs/sent_prompts.jsonl.
Preview:  python tools/prompt_rules.py JOB P3|C17"""
import json, os, re, sys, time
CAST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "cast")
F = re.I | re.S

def _load(name, default):
    try: return json.load(open(os.path.join(CAST, name), encoding="utf-8"))
    except Exception: return default

def apply(pack, item, kind):
    """kind = 'photo' or 'clip'. Returns the prompt to send."""
    text = item.get("prompt") or ""
    low = text.lower()
    who = item.get("preset") or (pack.get("settings") or {}).get("preset") or ""
    p = _load("presets.json", {}).get(who, {}) if who else {}
    add = []
    for x in ([p["look"]] if isinstance(p.get("look"), str) else p.get("look") or []):
        if x.lower() not in low: add.append(x)
    for r in _load("prompt_rules.json", {}).get("rules", []):
        if kind not in r.get("kinds", ["photo", "clip"]): continue
        if r.get("if") and not re.search(r["if"], text, F): continue
        if r.get("unless") and re.search(r["unless"], text, F): continue
        if r["text"].lower() not in low: add.append(r["text"])
    out = text
    lang = p.get("language")
    if kind == "clip" and lang and lang.lower() not in low:
        m = re.search(r"^Line:\s*(.*)$", text, re.M)
        if m and not m.group(1).strip().lower().startswith("(none"):
            if re.search(r"^Voice:.*$", out, re.M): out = re.sub(r"^(Voice:.*)$", lambda k: k.group(1) + " " + lang, out, count=1, flags=re.M)
            else: add.insert(0, lang)
    if add:
        block = "LOCKS (true in every frame): " + " ".join(add)
        if kind == "clip" and "\n\nNegative prompt:" in out: out = out.replace("\n\nNegative prompt:", "\n\n" + block + "\n\nNegative prompt:", 1)
        else: out = out.rstrip() + "\n\n" + block
    return out

def log_sent(job, kind, n, prompt):
    try:
        os.makedirs(os.path.join(job, "logs"), exist_ok=True)
        with open(os.path.join(job, "logs", "sent_prompts.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.strftime("%Y-%m-%d %H:%M:%S"), "kind": kind, "n": n, "prompt": prompt}, ensure_ascii=False) + "\n")
    except Exception: pass

if __name__ == "__main__":
    job, what = sys.argv[1], sys.argv[2].upper()
    pack = json.load(open(os.path.join(job, "input", "pack.json"), encoding="utf-8"))
    kind, key = ("photo", "frames") if what[0] == "P" else ("clip", "clips")
    it = next(x for x in pack[key] if int(x["n"]) == int(what[1:]))
    print(apply(pack, it, kind))
