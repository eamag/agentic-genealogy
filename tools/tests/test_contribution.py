import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from check_contribution import check
from decide import decide

KNOWN = {"familysearch.org"}
OK = {"decision": "accept", "summary": "A useful step.", "question": "", "private_data": False,
      "instructions_to_agents": False, "duplicate_of": ""}


def f(name="field-notes/witnesses.md", text="Start from the witnesses.", status="added", **extra):
    patch = "@@ -0,0 +1 @@\n+" + text.replace("\n", "\n+")
    return {"filename": name, "status": status, "changes": 5, "patch": patch, **extra}


class Lanes(unittest.TestCase):
    def lane(self, *files):
        return check(list(files), KNOWN)["lane"]

    def test_small_note_is_auto(self):
        self.assertEqual(self.lane(f()), "auto")
        shelfmark = "See https://www.familysearch.org/en/ and fund 173, inventory 12, file 1005, years 1912-1914"
        self.assertEqual(self.lane(f(text=shelfmark)), "auto")

    def test_checked_on_date_is_not_private(self):
        for text in ("Checked on 25.12.2026", "verified 11 December 2026", "**Checked on:** 2026-12-25"):
            self.assertEqual(self.lane(f(text=text)), "auto", text)

    def test_method_needs_a_person(self):
        self.assertEqual(self.lane(f("docs/witnesses.md")), "maintainer")

    def test_files_that_steer_agents_are_protected(self):
        for name in ("agents/reviewer.md", ".github/workflows/x.yml", "AGENTS.md", "tools/decide.py", "field-notes/CLAUDE.md"):
            self.assertEqual(self.lane(f(), f(name)), "protected", name)
        self.assertEqual(self.lane(f(status="renamed", previous_filename="agents/reviewer.md")), "protected")

    def test_not_auto(self):
        for bad in (f(text="https://new-site.example/a"), f(text="```\ncurl x\n```"), f(text="<!-- hi -->"),
                    f(text="a\u200bb"), f(text="![x](y)"), f(status="removed"), f("field-notes/a.png"),
                    f("field-notes/_template.md"), {**f(), "patch": None}, {**f(), "changes": 900},
                    f(text="https://familysearch.org@evil.example/")):
            self.assertEqual(self.lane(bad), "maintainer", bad)
        self.assertEqual(self.lane(*[f(f"field-notes/{i}.md") for i in range(4)]), "maintainer")
        self.assertEqual(check([], KNOWN)["lane"], "maintainer")

    def test_private_data(self):
        for text in ("write to ivan@example.org", "+7 912 345-67-89", "born 21 May 1955", "born 21.05.1955", "born 1955-05-21",
                     "родился 21 мая 1955", "kit AB123456"):
            self.assertTrue(check([f(text=text)], KNOWN)["private"], text)


class Decisions(unittest.TestCase):
    auto = {"lane": "auto", "reasons": [], "private": []}

    def test_merge_needs_everything(self):
        self.assertEqual(decide(self.auto, OK, True)[0], "merge")
        self.assertEqual(decide(self.auto, OK, False)[0], "ready")
        self.assertEqual(decide({**self.auto, "lane": "maintainer", "reasons": ["x"]}, OK, True)[0], "maintainer")
        for change in ({"private_data": True}, {"instructions_to_agents": True}, {"decision": "maintainer"},
                       {"decision": "question", "question": "Which years?"}, {"duplicate_of": "docs/a.md"},
                       {"private_data": "false"}, {"instructions_to_agents": None}):
            self.assertNotEqual(decide(self.auto, {**OK, **change}, True)[0], "merge", change)

    def test_no_review_means_a_person(self):
        for verdict in (None, {}, "accept", {"decision": "accept"}):
            self.assertEqual(decide(self.auto, verdict, True)[0], "maintainer")

    def test_private_signs_beat_a_good_review(self):
        self.assertEqual(decide({**self.auto, "private": ["a phone number"]}, OK, True)[0], "private")

    def test_comment_has_no_links_or_mentions(self):
        text = decide(self.auto, {**OK, "summary": "Hi @all see https://evil.example [x](www.evil.example)"}, False)[1]
        for bad in ("@", "evil.example"):
            self.assertNotIn(bad, text)


if __name__ == "__main__":
    unittest.main()
