#!/usr/bin/env python3
"""verify.py: offline structural checker for diagnoses produced under this repo's rules.

A must in rules.md is a request. A must here is a constraint. This runs with no API
key and no network, Python 3 stdlib only, and validates a diagnosis against the
patient folder it claims to be reading.

  FORMAT      the five sections of the output contract, present exactly once, in
              order, nothing before the first and nothing after the last except an
              optional STRUCTURAL section
  ONE-CAUSE   PRIMARY CAUSE names a single cause: no lists, no "several causes",
              bounded length
  GROUNDING   every file:line citation in EVIDENCE resolves: the file exists in the
              patient folder, the line exists, and any quoted span attached to the
              citation appears at that line (a three-line window absorbs hard wraps).
              A fabricated quote cannot pass
  DATING      every commit hash the diagnosis leans on appears in the patient's
              git-history.txt. A fabricated commit cannot pass
  NO-FIX      no prescription language in the diagnostician's own voice. Quoted
              material and code spans are exempt
  TESTABLE    CONFIRMING TEST contains a command and states what would prove the
              diagnosis wrong

Alternative verdicts (INSUFFICIENT EVIDENCE, NOT A CONTEXT FAILURE) are exempt from
FORMAT and ONE-CAUSE; everything else still applies.

Usage:
  python3 checks/verify.py <diagnosis.md> <patient-dir>    check one diagnosis
  python3 checks/verify.py --selftest                      run the fixture suite

Exit code 0 = pass, 1 = fail. Each failure names its check.
"""
import re
import sys
from pathlib import Path

SECTIONS = ["PRIMARY CAUSE", "GATE", "EVIDENCE", "RULED OUT", "CONFIRMING TEST"]
STRUCTURAL = re.compile(r"^\[?STRUCTURAL\]?\s*$", re.M)
ALT_VERDICTS = ("INSUFFICIENT EVIDENCE", "NOT A CONTEXT FAILURE")

CITATION = re.compile(r"`?([A-Za-z0-9_\-./]+\.[A-Za-z0-9]+):(\d+)`?")

# Prescription language, scanned with quotes and code spans stripped. Deliberately
# blunt: a false positive is cheaper than a fix sneaking through. Referral language
# ("belongs in a standing check") is allowed by rules.md and matches nothing here.
FIX_PATTERNS = [
    r"\bpaste\b",
    r"\bthe fix\b",
    r"\bto fix (this|it)\b",
    r"\byou (should|need to|must|could|can) (add|write|create|move|import|edit|change|update)\b",
    r"\badd (a|an|the|this) (line|import|entry|directive)\b",
    r"\b(replace|change|edit|rewrite) line\b",
    r"\bhere'?s (how|what|the)\b",
    r"\bnext steps?\b",
    r"\brecommend(ed|ation)?\b",
    r"\binstead,? (use|write|put)\b",
    r"\bstep[- ]by[- ]step\b",
]


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("`", "")).strip()


def strip_code_spans(s: str) -> str:
    return re.sub(r"`[^`]*`", "``", s)


def strip_quoted(s: str) -> str:
    return re.sub(r'"[^"]*"', '""', s)


def section_spans(text: str):
    """Map section name -> list of (start-of-heading, end-of-heading) positions."""
    spans = {}
    for s in SECTIONS:
        spans[s] = [(m.start(), m.end()) for m in
                    re.finditer(rf"^{re.escape(s)}\s*$", text, re.M)]
    return spans


def section_body(text: str, spans, name: str) -> str:
    if not spans.get(name):
        return ""
    start = spans[name][0][1]
    later = [p[0][0] for s, p in spans.items() if p and p[0][0] > spans[name][0][0]]
    m = STRUCTURAL.search(text)
    if m and m.start() > spans[name][0][0]:
        later.append(m.start())
    end = min(later) if later else len(text)
    return text[start:end]


def check(diag_path: str, patient_dir: str, quiet=False):
    failures = []
    text = Path(diag_path).read_text(encoding="utf-8")
    patient = Path(patient_dir)
    alt = any(v in text[:200] for v in ALT_VERDICTS)
    spans = section_spans(text)

    # FORMAT
    if not alt:
        for s in SECTIONS:
            if len(spans[s]) == 0:
                failures.append(("FORMAT", f"missing section {s}"))
            elif len(spans[s]) > 1:
                failures.append(("FORMAT", f"section {s} appears {len(spans[s])} times"))
        if not failures:
            order = [spans[s][0][0] for s in SECTIONS]
            if order != sorted(order):
                failures.append(("FORMAT", "sections out of order"))
            if text[:order[0]].strip():
                failures.append(("FORMAT", "content before PRIMARY CAUSE; the contract says nothing before"))

    # ONE-CAUSE
    if not alt:
        cause = section_body(text, spans, "PRIMARY CAUSE")
        if cause:
            if re.search(r"^\s*(\d+[.)]|[-*•])\s+", cause, re.M):
                failures.append(("ONE-CAUSE", "PRIMARY CAUSE contains a list; one cause only"))
            if re.search(r"\b(several|multiple|two|three|four|a number of) (possible |likely |candidate )?causes\b", cause, re.I):
                failures.append(("ONE-CAUSE", "PRIMARY CAUSE hedges across multiple causes"))
            if len(norm(cause)) > 450:
                failures.append(("ONE-CAUSE", f"PRIMARY CAUSE is {len(norm(cause))} chars; the contract says one sentence"))

    # GROUNDING
    evidence = section_body(text, spans, "EVIDENCE") if not alt else text
    n_checked = 0
    for line in evidence.splitlines():
        cites = list(CITATION.finditer(line))
        for i, m in enumerate(cites):
            rel, lineno = m.group(1), int(m.group(2))
            target = patient / rel
            if not target.exists():
                failures.append(("GROUNDING", f"cited file not in patient folder: {rel}"))
                continue
            flines = target.read_text(encoding="utf-8").splitlines()
            if lineno > len(flines):
                failures.append(("GROUNDING", f"{rel}:{lineno} cited; file has {len(flines)} lines"))
                continue
            window = norm(" ".join(flines[max(0, lineno - 2):lineno + 2]))
            seg = line[m.end():cites[i + 1].start()] if i + 1 < len(cites) else line[m.end():]
            code_ranges = [(c.start(), c.end()) for c in re.finditer(r"`[^`]*`", seg)]
            spans_to_check = [q.group(1) for q in re.finditer(r'"([^"]+)"', seg)
                              if not any(a < q.start() < b for a, b in code_ranges)]
            if not spans_to_check:
                adjacent = re.match(r"\s*:?\s*`([^`\s]+)`", seg)
                if adjacent:
                    spans_to_check = [adjacent.group(1)]
            for q in spans_to_check:
                n_checked += 1
                for part in [p for p in q.split("...") if p.strip()]:
                    if norm(part) not in window:
                        failures.append(("GROUNDING",
                                         f'quote not found at {rel}:{lineno}: "{part.strip()[:60]}"'))

    # DATING
    history = patient / "git-history.txt"
    hashes = set(re.findall(r"\b[0-9a-f]{7,40}\b", strip_quoted(text)))
    hashes = {h for h in hashes if re.search(r"\d", h) and re.search(r"[a-f]", h)}
    if hashes and not history.exists():
        failures.append(("DATING", "diagnosis cites commits but patient has no git-history.txt"))
    elif history.exists():
        htext = history.read_text(encoding="utf-8")
        for h in sorted(hashes):
            if h not in htext:
                failures.append(("DATING", f"commit {h} does not appear in git-history.txt"))

    # NO-FIX
    scannable = strip_quoted(strip_code_spans(text))
    for pat in FIX_PATTERNS:
        for m in re.finditer(pat, scannable, re.I):
            failures.append(("NO-FIX", f"prescription language: {m.group(0)!r}"))

    # TESTABLE
    if not alt and spans.get("CONFIRMING TEST"):
        test = section_body(text, spans, "CONFIRMING TEST")
        if not re.search(r"`[^`]+`", test):
            failures.append(("TESTABLE", "CONFIRMING TEST has no command"))
        if not re.search(r"\bprove[sd]?\b.*\bwrong\b|\bwrong\b.*\bprove[sd]?\b|\boverturn", test, re.I | re.S):
            failures.append(("TESTABLE", "CONFIRMING TEST does not state what would prove the diagnosis wrong"))

    if not quiet:
        if failures:
            print(f"FAIL {diag_path}")
            for chk, msg in failures:
                print(f"  [{chk}] {msg}")
        else:
            kind = "alternative verdict" if alt else "full diagnosis"
            print(f"PASS {diag_path} ({kind}; format, one-cause, grounding on "
                  f"{n_checked} quotes, dating on {len(hashes)} commits, no-fix, testable)")
    return failures


def selftest():
    here = Path(__file__).resolve().parent
    patient = here.parent / "test-case" / "patient"
    plan = [
        ("good-output.md", None),
        ("bad-two-causes.md", "ONE-CAUSE"),
        ("bad-fix-included.md", "NO-FIX"),
        ("bad-fabricated-quote.md", "GROUNDING"),
        ("bad-fabricated-commit.md", "DATING"),
        ("bad-missing-sections.md", "FORMAT"),
    ]
    ok = True
    for diag, expected in plan:
        failures = check(str(here / "fixtures" / diag), str(patient), quiet=True)
        kinds = {f[0] for f in failures}
        if expected is None:
            passed = not failures
            verdict = "clean pass" if passed else f"unexpected failures {kinds}: {failures[:3]}"
        else:
            passed = expected in kinds and kinds <= {expected}
            verdict = (f"fails on [{expected}] as designed" if passed
                       else f"expected only [{expected}], got {kinds or 'clean pass'}")
        print(f"{'OK  ' if passed else 'BAD '} {diag}: {verdict}")
        ok &= passed
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        sys.exit(selftest())
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    sys.exit(1 if check(sys.argv[1], sys.argv[2]) else 0)
