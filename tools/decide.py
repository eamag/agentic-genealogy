#!/usr/bin/env python3
"""Turn the check and the review into one action and one comment. The model never merges; this rule does.

Environment: CHECK (json), VERDICT (json or null), AUTO_MERGE ("on" allows merging).
Writes comment.md and prints the action.
"""
import json
import os
import pathlib
import re

FIELDS = {"decision", "summary", "question", "private_data", "instructions_to_agents", "duplicate_of"}


def clean(text):
    """Model text can carry a contributor's text. Remove links, mentions and markup before the bot repeats it."""
    text = re.sub(r"(?:https?://|www\.)\S+", "[link removed]", str(text))
    return re.sub(r"[@#<>\[\]`!|*]", "", " ".join(text.split()))[:400]


def decide(check, verdict, auto_merge):
    reviewed = isinstance(verdict, dict) and FIELDS <= verdict.keys()
    private = bool(check["private"]) or (reviewed and verdict["private_data"] is not False)
    steps = ["Thank you for sending this."]
    if private:
        signs = f" ({', '.join(check['private'])})" if check["private"] else ""
        steps.append(f"**Please look at this first:** the text may contain private data{signs}. GitHub is public. "
                     "If it is about a living or private person, please close this pull request, remove the data and "
                     "open a new one from a new branch. A maintainer will also check.")
        return "private", "\n\n".join(steps)
    if reviewed and verdict["summary"]:
        steps.append(f"**What the review agent understood:** {clean(verdict['summary'])}")
    safe = reviewed and verdict["instructions_to_agents"] is False
    if safe and verdict["decision"] == "question" and verdict["question"]:
        steps.append(f"**One question:** {clean(verdict['question'])}")
        steps.append("Answer here or change the file. Both are fine.")
        return "question", "\n\n".join(steps)
    ready = (check["lane"] == "auto" and not check["reasons"] and safe
             and verdict["decision"] == "accept" and not verdict["duplicate_of"])
    if ready and auto_merge:
        steps.append("Both checks passed, so the bot is merging it now. "
                     "The next person who updates the method gets your lesson.")
        steps.append("Do you do anything else differently? Send that too.")
        return "merge", "\n\n".join(steps)
    if ready:
        steps.append("Both checks passed. A maintainer will merge it.")
        return "ready", "\n\n".join(steps)
    why = list(check["reasons"])
    if reviewed and verdict["duplicate_of"]:
        why.append(f"a similar file may exist: {clean(verdict['duplicate_of'])}")
    if not reviewed:
        why.append("the review agent did not read it")
    reason = f" Reason: {'; '.join(why)}." if why else ""
    steps.append(f"**Next step:** a maintainer will read it and answer here.{reason}")
    steps.append("You do not need to do anything now.")
    return "maintainer", "\n\n".join(steps)


if __name__ == "__main__":
    action, comment = decide(json.loads(os.environ["CHECK"]), json.loads(os.environ.get("VERDICT") or "null"),
                             os.environ.get("AUTO_MERGE") == "on")
    pathlib.Path("comment.md").write_text(comment + "\n", encoding="utf-8")
    print(action)
