import unittest

from build_readme import flag_badges, is_chill, render, validate, validate_changes


PROJECT = {
    "name": "Example",
    "url": "https://example.com",
    "repo": "https://github.com/example/example",
    "category": "Developer tools",
    "tags": [],
    "evidence": [],
}
REQUEST = "https://github.com/JustBeanie/chill-foss/issues/123"
REMOVAL = {key: PROJECT[key] for key in ("name", "url", "repo")} | {"request": REQUEST}
LISTED = {"projects": [PROJECT], "removals": []}
REMOVED = {"projects": [], "removals": [REMOVAL]}
FLAGGED_PROJECT = {
    **PROJECT,
    "tags": ["bans-ai"],
    "evidence": [{
        "tag": "bans-ai",
        "url": "https://example.com/contributing",
        "note": "The project bans AI-assisted contributions.",
        "checked": "2026-11-27",
    }],
}
RELISTED = {"projects": [FLAGGED_PROJECT], "removals": [REMOVAL]}
RELISTED_WITH_CLEARED_FLAG = {"projects": [PROJECT], "removals": [REMOVAL]}


class ListingHistoryTests(unittest.TestCase):
    def check_change(self, previous, current):
        projects, errors = validate(current)
        self.assertEqual(errors, [])
        return validate_changes(previous, current, projects)

    def test_first_removal_requires_a_matching_record(self):
        self.assertEqual(self.check_change(LISTED, REMOVED), [])
        self.assertIn("needs a record", self.check_change(LISTED, {"projects": []})[0])

        fabricated = {"projects": [PROJECT], "removals": [REMOVAL]}
        self.assertIn("removed in this change", self.check_change(LISTED, fabricated)[0])

    def test_relisting_requires_a_documented_flag(self):
        errors = self.check_change(REMOVED, RELISTED_WITH_CLEARED_FLAG)
        self.assertIn("relisting after removal requires a documented flag", errors[0])

    def test_readded_flag_counts_toward_high_cortisol_and_is_rendered(self):
        self.assertEqual(self.check_change(REMOVED, RELISTED), [])
        projects, _ = validate(RELISTED)
        project = projects[0]
        self.assertEqual(project["tags"], ["bans-ai", "readded"])
        self.assertFalse(is_chill(project))
        self.assertIn("badges/high-cortisol.svg", flag_badges(project))
        self.assertIn(f"[Removal request]({REQUEST})", render(projects))

    def test_later_correction_can_clear_original_flag(self):
        self.assertEqual(self.check_change(RELISTED, RELISTED_WITH_CLEARED_FLAG), [])
        projects, _ = validate(RELISTED_WITH_CLEARED_FLAG)
        self.assertEqual(projects[0]["tags"], ["readded"])
        self.assertNotIn("badges/high-cortisol.svg", flag_badges(projects[0]))

    def test_second_removal_and_erasing_the_record_fail(self):
        self.assertIn("cannot be removed again", self.check_change(RELISTED, REMOVED)[0])
        self.assertIn("Existing removal records", self.check_change(RELISTED, LISTED)[0])

    def test_readded_flag_survives_changes_to_name_and_source(self):
        moved = {
            **PROJECT,
            "name": "Renamed Example",
            "url": "https://example.org",
            "repo": "https://github.com/example/renamed",
        }
        lost_record = {**RELISTED, "projects": [moved]}
        self.assertIn("lose their removal record", self.check_change(RELISTED, lost_record)[0])

        with_record = {**RELISTED, "projects": [{**moved, "removal_request": REQUEST}]}
        self.assertEqual(self.check_change(RELISTED, with_record), [])
        projects, _ = validate(with_record)
        self.assertEqual(projects[0]["tags"], ["readded"])
        self.assertIn("cannot be removed again", self.check_change(with_record, REMOVED)[0])

    def test_readded_project_is_a_flagged_alternative(self):
        dependent = {
            **PROJECT,
            "name": "Another project",
            "url": "https://example.org",
            "repo": "https://github.com/example/another",
            "tags": ["bans-ai"],
            "evidence": [{
                "tag": "bans-ai",
                "url": "https://example.org/contributing",
                "note": "The project bans AI-assisted contributions.",
                "checked": "2026-11-27",
            }],
            "alternatives": [PROJECT["name"]],
        }
        _, errors = validate({**RELISTED_WITH_CLEARED_FLAG, "projects": [PROJECT, dependent]})
        self.assertTrue(any("alternative `Example` is itself flagged" in error for error in errors))
