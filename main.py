"""Quantum one-liner gate: entangled review entry."""
import json
import os
from pathlib import Path

MAXLEN = 280
CHOICE = "denial-branch"
BASE = Path(__file__).resolve().parent
FLAGS = ("entangled", "observes", "measurement")


def pull():
    return (BASE / "entry.txt").read_text(encoding="utf-8").strip()


def probe(line):
    found = [f for f in FLAGS if f in line.lower()]
    checks = {
        "fits": len(line) <= MAXLEN,
        "one_line": "\n" not in line,
        "quantum_flavored": len(found) >= 2,
    }
    return checks, found


def finalize(line):
    checks, found = probe(line)
    verdict = {k: bool(v) for k, v in checks.items()}
    good = all(verdict.values())
    return {"final": "pass" if good else "review", "pick": CHOICE,
            "hits": found, "checks": verdict}


def deliver(line, outcome):
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes((line + "\n").encode("utf-8"))
    print(json.dumps(outcome))


if __name__ == "__main__":
    text = pull()
    deliver(text, finalize(text))
