"""Minimal structural checks for technical learning notes. Not a proof verifier."""
import argparse
from pathlib import Path

REQUIRED = ("question", "answer")

def validate(text: str):
    """Return human-readable warnings; no claim of mathematical correctness."""
    warnings = []
    lower = text.lower()
    if not text.strip():
        warnings.append("empty note")
    for term in REQUIRED:
        if term not in lower and {"question": "问题", "answer": "回答"}[term] not in text:
            warnings.append(f"missing {term} section")
    if text.count("```") % 2:
        warnings.append("unbalanced code fence")
    if "TODO" in text or "待核验" in text:
        warnings.append("contains outstanding work or uncertainty")
    return warnings

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    files = [args.path] if args.path.is_file() else sorted(args.path.rglob("*.md"))
    issues = 0
    for p in files:
        findings = validate(p.read_text(encoding="utf-8"))
        for item in findings:
            print(f"{p}: {item}")
        issues += len(findings)
    print(f"Scanned {len(files)} Markdown files; {issues} heuristic flags.")

if __name__ == "__main__":
    main()
