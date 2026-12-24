"""Conservative release screening: report locations/categories, never matched values.

This cannot establish rights, confidentiality, peer-review status or absence of every
kind of personal information. Historical findings must be reviewed before publication.
"""
import argparse
import collections
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]
PATTERNS={
    "credential_candidate": re.compile(r"(?i)\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[A-Z0-9]{16}|sk-(?:proj-)?[A-Za-z0-9_-]{32,})\b|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "local_path": re.compile(r"(?i)(?:[A-Z]:\\(?:Users|Documents|Desktop)\\|/home/(?!runner/)|/Users/|/mnt/data/|sandbox:/)"),
    "conversation_metadata": re.compile(r"(?i)\b(?:conversation_id|message_id)\s*[\"']?\s*[:=]|chatgpt\.com/c/"),
    "personal_study_wording": re.compile(r"(?i)내 답변|학습자(?:의|는|가)|CV_Inuk|ResearchSummary_Inuk|Interview_QA|지원 동기|면접관|PhD goal|my PhD|interview-oriented|interview-study notes"),
    "confidential_review_candidate": re.compile(r"(?i)JAP26-AR-|Reviewer\s*#\s*1|결정 서신|JAP 리뷰어|JAP Review Critique"),
    "private_repository_reference": re.compile(r"(?i)github\.com/youinuk/(?:phd-interview-study|micromagnet-control-phase)(?:\b|/)"),
    "author_clearance_required": re.compile(r"(?i)(?:R8 private|R8 source reference|R8 소스|frozen YAML|JAP submission manuscript|JAP manuscript|2026-11-22 원고|source-code excerpts|manuscript-specific)")
}
def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)
def scan(data):
    try:
        text=data.decode("utf-8")
    except UnicodeDecodeError:
        return None
    if "\x00" in text:
        return None
    result=collections.defaultdict(list)
    for i,line in enumerate(text.splitlines(),1):
        for category,pattern in PATTERNS.items():
            if pattern.search(line):
                result[category].append(i)
    return dict(result)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--history",action="store_true")
    args=p.parse_args()
    current=git("ls-files","-z").decode().strip("\0").split("\0")
    counts=collections.Counter()
    binary=[]
    print("CURRENT TRACKED TREE:",len(current),"files")
    for name in current:
        path=ROOT/name
        if not path.is_file():
            continue
        hits=scan(path.read_bytes())
        if hits is None:
            binary.append(name);continue
        for kind,lines in hits.items():
            counts[kind]+=len(lines)
            print(f"CURRENT {kind}: {name}: lines {','.join(map(str,lines[:15]))} ({len(lines)})")
    print("CURRENT TOTALS",dict(counts),"non-text",binary)
    hist=collections.Counter()
    if args.history:
        seen=set()
        for line in git("rev-list","--objects","HEAD").decode().splitlines():
            oid,sep,name=line.partition(" ")
            if not sep or oid in seen:continue
            seen.add(oid)
            if git("cat-file","-t",oid).strip()!=b"blob":continue
            hits=scan(git("cat-file","blob",oid))
            if hits is None:continue
            for kind,lines in hits.items():
                hist[kind]+=len(lines)
                if kind!="author_clearance_required":
                    print(f"HISTORY {kind}: {name} blob={oid[:12]}: lines {','.join(map(str,lines[:10]))} ({len(lines)})")
        print("HISTORY TOTALS",dict(hist))
    print("Review findings in private; automated screening is not publication approval.")
    if counts["credential_candidate"] or hist["credential_candidate"]:
        raise SystemExit("Credential candidate detected: investigate before release.")
if __name__=="__main__":
    main()
