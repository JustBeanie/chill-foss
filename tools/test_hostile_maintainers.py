import unittest

from build_readme import render, validate


TAG = "hostile-maintainers"
VOTE_TALLY = "https://github.com/JustBeanie/chill-foss/issues/123#issuecomment-456"
JUDGMENT = {
    "tag": TAG,
    "source": "public-record",
    "url": "https://example.org/judgments/123",
    "archive": "https://web.archive.org/web/20261127000000/https://example.org/judgments/123",
    "checked": "2026-11-27",
    "note": "Synthetic final judgment used to test catalog validation.",
}


class HostileMaintainersTests(unittest.TestCase):
    def validate_evidence(self, *evidence):
        project = {
            "name": "Example",
            "url": "https://example.org",
            "category": "Developer tools",
            "tags": [TAG],
            "evidence": list(evidence),
        }
        return validate({"projects": [project]})

    def test_single_approved_judgment_passes_and_renders_tally(self):
        projects, errors = self.validate_evidence({**JUDGMENT, "court_judgment_vote": VOTE_TALLY})
        self.assertEqual(errors, [])
        self.assertIn(f"[Vote tally]({VOTE_TALLY})", render(projects))

    def test_public_record_without_approval_uses_ordinary_thresholds(self):
        _, errors = self.validate_evidence({**JUDGMENT, "reporter": "first-witness"})
        self.assertTrue(any("at least 2 different people" in error for error in errors))
        self.assertTrue(any("evidence weighs 1, needs 2" in error for error in errors))

        second = {
            **JUDGMENT,
            "source": "project",
            "url": "https://example.org/issues/456",
            "archive": "https://web.archive.org/web/20261127000000/https://example.org/issues/456",
            "reporter": "second-witness",
        }
        _, errors = self.validate_evidence({**JUDGMENT, "reporter": "first-witness"}, second)
        self.assertEqual(errors, [])

    def test_standalone_judgment_still_needs_archive_and_catalog_vote(self):
        _, errors = self.validate_evidence({**JUDGMENT, "archive": "", "court_judgment_vote": VOTE_TALLY})
        self.assertTrue(any("needs an `archive`" in error for error in errors))

        _, errors = self.validate_evidence({**JUDGMENT, "court_judgment_vote": "https://example.org/vote"})
        self.assertTrue(any("must link to a chill-foss GitHub issue or pull request" in error for error in errors))

    def test_vote_does_not_bypass_other_sources(self):
        _, errors = self.validate_evidence({**JUDGMENT, "source": "project", "court_judgment_vote": VOTE_TALLY})
        self.assertTrue(any("only for `hostile-maintainers` public-record evidence" in error for error in errors))
