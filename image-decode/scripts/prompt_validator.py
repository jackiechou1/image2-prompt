#!/usr/bin/env python3
"""Validate ImageDecode prompt outputs for seven-dimension completeness.

Usage:
  python scripts/prompt_validator.py output.md
  cat output.md | python scripts/prompt_validator.py --stdin

The validator is intentionally heuristic. It checks whether an ImageDecode answer
contains the seven required dimensions and a copy-ready prompt block.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DIMENSIONS = {
    "style_anchor": ["风格锚", "style anchor", "摄影器材", "film", "camera"],
    "subject": ["主体", "subject", "状态", "动作"],
    "composition": ["构图", "composition", "版面", "视角", "比例", "aspect ratio"],
    "lighting": ["光影", "lighting", "光源", "色温", "shadow"],
    "text": ["文字", "text", "quote", "literal", "引号"],
    "atmosphere": ["氛围", "atmosphere", "情绪", "mood", "具体名词"],
    "negative": ["否定词", "negative", "no plastic", "no warped", "no watermark"],
}

PROMPT_BLOCK_RE = re.compile(r"```(?:text|prompt)?\s*(.*?)```", re.IGNORECASE | re.DOTALL)
QUOTE_RE = re.compile(r'"[^"]+"|“[^”]+”')
NO_RE = re.compile(r"\bno\s+[a-z0-9 -]+", re.IGNORECASE)


def read_input(args: argparse.Namespace) -> str:
    if args.stdin:
        return sys.stdin.read()
    if not args.path:
        raise SystemExit("Provide a file path or use --stdin.")
    return Path(args.path).read_text(encoding="utf-8")


def contains_any(text: str, needles: list[str]) -> bool:
    lowered = text.lower()
    return any(n.lower() in lowered for n in needles)


def validate(text: str) -> dict:
    found = {name: contains_any(text, keys) for name, keys in DIMENSIONS.items()}
    prompt_blocks = PROMPT_BLOCK_RE.findall(text)
    copy_ready_prompt = any(len(block.strip()) >= 80 for block in prompt_blocks)
    quote_literals = QUOTE_RE.findall(text)
    no_terms = NO_RE.findall(text)

    # Check whether negatives are likely concentrated near the end of the longest prompt block.
    negative_at_end = False
    if prompt_blocks:
        longest = max(prompt_blocks, key=len).strip().lower()
        if "negative prompt" in longest:
            negative_at_end = longest.rfind("negative prompt") > len(longest) * 0.55
        elif no_terms:
            last_no = max(longest.rfind("no "), 0)
            negative_at_end = last_no > len(longest) * 0.55

    missing = [name for name, ok in found.items() if not ok]
    score = sum(1 for ok in found.values() if ok)
    ok = not missing and copy_ready_prompt

    return {
        "ok": ok,
        "score": score,
        "max_score": len(DIMENSIONS),
        "missing_dimensions": missing,
        "copy_ready_prompt_block": copy_ready_prompt,
        "quote_literal_count": len(quote_literals),
        "negative_terms_count": len(no_terms),
        "negative_likely_at_end": negative_at_end,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate ImageDecode seven-dimension output.")
    parser.add_argument("path", nargs="?", help="Markdown or text file to validate")
    parser.add_argument("--stdin", action="store_true", help="Read content from stdin")
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    args = parser.parse_args()

    report = validate(read_input(args))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if report["ok"] else "FAIL"
        print(f"{status}: {report['score']}/{report['max_score']} dimensions found")
        if report["missing_dimensions"]:
            print("Missing:", ", ".join(report["missing_dimensions"]))
        print(f"Copy-ready prompt block: {report['copy_ready_prompt_block']}")
        print(f"Quote literals: {report['quote_literal_count']}")
        print(f"Negative terms: {report['negative_terms_count']}")
        print(f"Negatives likely at end: {report['negative_likely_at_end']}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
