"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    sha=d["sha256"]; rev=integer(d["revision"],1)
    digest(sha)
    r=d["review"]
    digest(r["sha256"]); integer(r["revision"],1)
    reasons=[]
    if r["sha256"]!=sha or r["revision"]!=rev: reasons.append("stale_review")
    for k in ("video_complete","audio_complete","approved"):
        if r.get(k) is not True: reasons.append(k)
    for k in ("rights","technical"):
        if d["checks"].get(k) is not True: reasons.append(k)
    if d.get("correction_open") is not False: reasons.append("correction_open_or_unknown")
    return {"allowed":not reasons,"reasons":reasons,"sha256":sha,"revision":rev}
