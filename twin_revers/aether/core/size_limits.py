"""Fail-closed source payload size gate for Reverse main and arena target."""
from __future__ import annotations
import json, os, subprocess, sys
from pathlib import Path
from aether.core.source_size_guard import check

ROOT=Path(__file__).resolve().parents[2]
TITLE="Aether paused: source payload size limit reached"

def status(root=ROOT, token=None, config=None):
    old=os.environ.get("ECOOORG_DATA_TOKEN")
    if token is not None: os.environ["ECOOORG_DATA_TOKEN"]=token
    try: return check(root, require_data=(token is None))
    finally:
        if token is not None:
            if old is None: os.environ.pop("ECOOORG_DATA_TOKEN",None)
            else: os.environ["ECOOORG_DATA_TOKEN"]=old

def notify_once(state, repo=None):
    repo=repo or os.environ.get("GITHUB_REPOSITORY","")
    if not repo or state.get("ok"): return False
    listing=subprocess.run(["gh","api",f"repos/{repo}/issues?state=open&per_page=50","--jq",".[].title"],capture_output=True,text=True,timeout=30,check=False)
    if TITLE in listing.stdout.splitlines(): return False
    body="@ecooorg Evolution is paused: "+"; ".join(state["reasons"])+". Reduce source payload below the hard ceiling. No automatic limit increase."
    result=subprocess.run(["gh","api","-X","POST",f"repos/{repo}/issues","-f",f"title={TITLE}","-f",f"body={body}"],capture_output=True,text=True,timeout=30,check=False)
    return result.returncode==0

if __name__=="__main__":
    result=status()
    print(json.dumps(result,ensure_ascii=False))
    if not result["ok"]: notify_once(result)
    sys.exit(0 if result["ok"] else 3)
