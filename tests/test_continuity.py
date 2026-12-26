"""Focused tests for continuity validation and the supplied fixture pair."""

import json
import unittest
from pathlib import Path

from validators.check_continuity import ROOT, load_bible, validate_scene


class ContinuityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.characters = load_bible()
        cls.fixtures = ROOT / "tests" / "fixtures"

    def load_fixture(self, name):
        return json.loads((self.fixtures / name).read_text(encoding="utf-8"))

    def test_valid_fixture_passes(self):
        errors = validate_scene(self.load_fixture("scene-valid.json"), self.characters)
        self.assertEqual(errors, [])

    def test_drifting_fixture_reports_unknown_id_missing_anchors_and_banned_term(self):
        errors = validate_scene(self.load_fixture("scene-drifting.json"), self.characters)
        combined = "\n".join(errors)
        self.assertIn("unknown character id", combined)
        self.assertIn("missing locked anchor", combined)
        self.assertIn("banned drift term 'blue fur'", combined)
        self.assertIn("banned drift term 'red cape'", combined)

    def test_every_sample_scene_passes(self):
        for path in sorted((ROOT / "scenes").glob("*.json")):
            with self.subTest(scene=path.name):
                scene = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(validate_scene(scene, self.characters, path.name), [])


if __name__ == "__main__":
    unittest.main()