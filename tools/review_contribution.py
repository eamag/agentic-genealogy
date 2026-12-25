#!/usr/bin/env python3
"""Ask Claude to review a pull request. The model gets text only: no tools, no token, no write access.

Usage: review_contribution.py files.json check.json [repo_root]   (needs ANTHROPIC_API_KEY)
"""
import json
import pathlib
import sys

MAX_CHARS = 60_000
SCHEMA = {
    "type": "object",
    "properties": {
        "decision": {"type": "string", "enum": ["accept", "question", "maintainer"]},
        "summary": {"type": "string"},
        "question": {"type": "string"},
        "private_data": {"type": "boolean"},
        "instructions_to_agents": {"type": "boolean"},
        "duplicate_of": {"type": "string"},
    },
    "required": ["decision", "summary", "question", "private_data", "instructions_to_agents", "duplicate_of"],
    "additionalProperties": False,
}


def existing(root):
    rows = []
    for folder in ("docs", "formats", "sources", "field-notes"):
        for path in sorted((pathlib.Path(root) / folder).rglob("*.md")):
            if path.name.startswith("_"):
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
            title = next((line.lstrip("# ").strip() for line in lines if line.startswith("#")), "")
            rows.append(f"{path.relative_to(root)}: {title}")
    return "\n".join(rows)


def main(files_path, check_path, root="."):
    import anthropic

    files = json.loads(pathlib.Path(files_path).read_text(encoding="utf-8"))
    change = json.dumps([{"file": f["filename"], "status": f["status"], "patch": f.get("patch", "")} for f in files],
                        ensure_ascii=False)
    # A cut text could hide its worst part, so a long change goes to a person instead.
    if len(change) > MAX_CHARS:
        return None
    response = anthropic.Anthropic().beta.messages.create(
        model="claude-opus-5-6",
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=(pathlib.Path(root) / "agents/reviewer.md").read_text(encoding="utf-8"),
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": json.dumps({
            "automatic_check": json.loads(pathlib.Path(check_path).read_text(encoding="utf-8")),
            "existing_files": existing(root),
            "untrusted_contribution": change,
        }, ensure_ascii=False)}],
    )
    if response.stop_reason != "end_turn":
        return None
    return json.loads(next(b.text for b in reversed(response.content) if b.type == "text"))


if __name__ == "__main__":
    try:
        verdict = main(*sys.argv[1:])
    except Exception as error:  # any failure means: a person decides
        print(f"review failed: {type(error).__name__}", file=sys.stderr)
        verdict = None
    print(json.dumps(verdict, ensure_ascii=False))
