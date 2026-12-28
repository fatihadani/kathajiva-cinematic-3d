#!/usr/bin/env python3
"""Check a draft/final shot ledger; does not certify animation quality."""
import argparse
import json
from pathlib import Path
import sys

def validate(data):
    errors=[]
    warnings=[]
    fps=data.get("fps")
    if not isinstance(fps,int) or fps <= 0:
        return ["fps must be a positive integer"],warnings
    duration=data.get("duration_seconds")
    if not isinstance(duration,(int,float)) or duration <= 0:
        return ["duration_seconds must be positive"],warnings
    if duration>178: warnings.append("Duration exceeds 178s; confirm user's runtime cap and platform.")
    if (data.get("width"),data.get("height"))!=(1080,1920): warnings.append("Output is not 1080x1920 unless overridden.")
    if fps!=30: warnings.append("Output is not 30 FPS unless overridden.")
    total=round(duration*fps)
    if abs(total-duration*fps)>.001: errors.append("Duration must land on a frame boundary.")
    cast_ids={s.get("id") for s in data.get("cast",[])}
    source_ids={s.get("id") for s in data.get("source_ledger",[])}
    shots=data.get("shots",[])
    if not shots: errors.append("No shot entries.")
    cursor=0
    seen=set()
    for s in shots:
        name=s.get("id") or "<unnamed>"
        if name in seen: errors.append(f"Duplicate shot ID {name}")
        seen.add(name)
        start,end=s.get("start_frame"),s.get("end_frame")
        if not isinstance(start,int) or not isinstance(end,int) or start<0 or end<=start:
            errors.append(f"{name}: expected valid integer frame bounds")
            continue
        if start!=cursor: errors.append(f"{name}: gap/overlap at frame {cursor}, found {start}")
        cursor=end
        for key in ("visual","action","camera","lighting","continuity"):
            if not isinstance(s.get(key),str) or not s[key].strip(): errors.append(f"{name}: missing {key}")
        if s.get("cue") and s.get("speaker") not in cast_ids:errors.append(f"{name}: unknown speaker")
        refs=s.get("source_ids",[])
        if set(refs)-source_ids:errors.append(f"{name}: unknown source ID(s)")
        if not refs and not s.get("dramatization"):warnings.append(f"{name}: no source IDs; verify claims")
        if (end-start)/fps>9: warnings.append(f"{name}: >9s; justify need for a long hold")
    if cursor!=total: errors.append(f"Last frame {cursor} != planned {total}")
    if 150<=duration<=178 and not 25<=len(shots)<=35: warnings.append("Expected roughly 25–35 shots; use actual story pacing.")
    return errors,warnings

def main():
    p=argparse.ArgumentParser();p.add_argument("episode",type=Path);args=p.parse_args()
    try:
        data=json.loads(args.episode.read_text(encoding="utf-8"))
        errors,warnings=validate(data)
    except (OSError,ValueError,TypeError) as exc:
        print("ERROR:",exc);return 2
    for line in warnings: print("WARNING:",line)
    for line in errors: print("ERROR:",line)
    print(f"{'FAILED' if errors else 'OK'}: {len(data.get('shots',[]))} shots, {len(errors)} errors, {len(warnings)} warnings.")
    return int(bool(errors))
if __name__=="__main__":sys.exit(main())
