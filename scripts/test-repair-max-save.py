#!/usr/bin/env python3
"""Tests for repair-max-save.py.

Run: python3 scripts/test-repair-max-save.py
"""

import importlib.util
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

_spec = importlib.util.spec_from_file_location(
    "repair_max_save", Path(__file__).with_name("repair-max-save.py")
)
repair_max_save = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(repair_max_save)

repair_bytes = repair_max_save.repair_bytes


class RepairBytes(unittest.TestCase):
    def test_bare_tag_is_rewritten(self):
        for src in (b"MAX={", b'tag="MAX"', b"owner=MAX", b"{MAX }", b"BRG MLH MAX RUP"):
            with self.subTest(src=src):
                fixed, count = repair_bytes(src)
                self.assertEqual(count, 1)
                self.assertEqual(fixed, src.replace(b"MAX", b"MXC"))

    def test_national_ideas_reference_is_rewritten(self):
        # The country's national ideas are stored by set name in the save. The
        # mod renamed the set MAX_ideas -> MXC_ideas along with the tag, so a
        # save that keeps saying MAX_ideas points at an idea set that no longer
        # exists - which crashes the game when the ideas tab is opened.
        src = b"\t\tactive_idea_groups={\n\t\t\tMAX_ideas=5\n\t\t\texploration_ideas=7\n\t\t}"
        fixed, count = repair_bytes(src)
        self.assertEqual(count, 1)
        self.assertIn(b"MXC_ideas=5", fixed)
        self.assertNotIn(b"MAX_ideas", fixed)

    def test_other_idea_sets_are_untouched(self):
        src = b"exploration_ideas=7\nexpansion_ideas=7\nnaval_ideas=2\n"
        fixed, count = repair_bytes(src)
        self.assertEqual(count, 0)
        self.assertEqual(fixed, src)

    def test_player_typed_names_are_untouched(self):
        # Lookarounds must keep human text and engine keys that merely contain
        # the letters MAX intact.
        for src in (
            b'name="MAXIMUS"',
            b'name="Maxima Caesariensis"',
            b"max_historic_army_professionalism=0.13007",
            b'monarch_name="Maximilian"',
            b"MAXIMA",
        ):
            with self.subTest(src=src):
                fixed, count = repair_bytes(src)
                self.assertEqual(count, 0)
                self.assertEqual(fixed, src)

    def test_unknown_max_compounds_are_left_alone(self):
        # Only MAX_ideas is a known mod key; anything else stays as-is rather
        # than being renamed blind.
        src = b"MAX_SOMETHING_ELSE=1"
        fixed, count = repair_bytes(src)
        self.assertEqual(count, 0)
        self.assertEqual(fixed, src)

    def test_repair_is_idempotent(self):
        src = b"MAX={\n\tactive_idea_groups={\n\t\tMAX_ideas=5\n\t}\n}"
        once, first = repair_bytes(src)
        twice, second = repair_bytes(once)
        self.assertEqual(first, 2)
        self.assertEqual(second, 0)
        self.assertEqual(once, twice)


class RepairFiles(unittest.TestCase):
    def test_compressed_save_round_trip(self):
        with TemporaryDirectory() as tmp:
            src = Path(tmp) / "Save.eu4"
            with zipfile.ZipFile(src, "w") as z:
                z.writestr("meta", b'savegame_version={\n}\nplayer="MAX"\n')
                z.writestr("gamestate", b"MAX={\n\tactive_idea_groups={\n\t\tMAX_ideas=5\n\t}\n}")
                z.writestr("ai", b"MAX={}")
            self.assertTrue(repair_max_save.repair(src))

            dst = Path(tmp) / "Save_repaired.eu4"
            self.assertTrue(dst.is_file())
            with zipfile.ZipFile(dst) as z:
                self.assertEqual(z.namelist(), ["meta", "gamestate", "ai"])
                blob = b"".join(z.read(n) for n in z.namelist())
            self.assertNotIn(b"MAX", blob)
            self.assertIn(b"MXC_ideas=5", blob)

    def test_plain_save_round_trip(self):
        with TemporaryDirectory() as tmp:
            src = Path(tmp) / "autosave.eu4"
            src.write_bytes(b"MAX={\n\tactive_idea_groups={\n\t\tMAX_ideas=3\n\t}\n}")
            self.assertTrue(repair_max_save.repair(src))

            blob = (Path(tmp) / "autosave_repaired.eu4").read_bytes()
            self.assertNotIn(b"MAX", blob)
            self.assertIn(b"MXC_ideas=3", blob)

    def test_clean_save_produces_no_output(self):
        with TemporaryDirectory() as tmp:
            src = Path(tmp) / "Clean.eu4"
            src.write_bytes(b"MXC={\n\tactive_idea_groups={\n\t\tMXC_ideas=5\n\t}\n}")
            self.assertFalse(repair_max_save.repair(src))
            self.assertFalse((Path(tmp) / "Clean_repaired.eu4").exists())

    def test_already_repaired_save_still_gets_its_ideas_fixed(self):
        # v0.1.1 shipped a script that rewrote the tag but not the idea set, so
        # saves converted with it need a second pass.
        with TemporaryDirectory() as tmp:
            src = Path(tmp) / "Half_repaired.eu4"
            src.write_bytes(b"MXC={\n\tactive_idea_groups={\n\t\tMAX_ideas=5\n\t}\n}")
            self.assertTrue(repair_max_save.repair(src))

            blob = (Path(tmp) / "Half_repaired_repaired.eu4").read_bytes()
            self.assertIn(b"MXC_ideas=5", blob)
            self.assertNotIn(b"MAX_ideas", blob)


if __name__ == "__main__":
    unittest.main(verbosity=2)
