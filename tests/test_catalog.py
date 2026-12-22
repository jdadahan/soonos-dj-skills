"""Offline checks of the catalog and example data, not AI/MCP behavior tests."""
import csv
import hashlib
import json
import re
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DJ = {"dj-crate-cleanup", "dj-digging", "dj-mix-review", "dj-set-planner", "dj-transition-coach"}
RB = {"rekordbox-build-set", "rekordbox-clean", "rekordbox-dig", "rekordbox-discovery",
      "rekordbox-export", "rekordbox-harmonic", "rekordbox-sync"}
CONNECTED = {
    "soonos-musical-brain": {"get_dj_profile", "get_dj_signature", "list_mixes", "get_mix_analysis"},
    "soonos-artist-identity": {"get_dj_signature", "get_dj_profile", "get_progression", "get_coaching_context"},
}
EXPECTED = DJ | RB | set(CONNECTED)
README = (ROOT / "README.md").read_text(encoding="utf-8")


def skills(root=ROOT):
    return {p.parent.name: p for p in (root / "skills").glob("*/SKILL.md")}


def rows(name):
    with (ROOT / "examples" / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def slug(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


class CatalogTests(unittest.TestCase):
    def test_exact_catalog(self):
        self.assertEqual(set(skills()), EXPECTED)
        self.assertEqual({p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}, EXPECTED)

    def test_metadata_and_content(self):
        for name, path in skills().items():
            with self.subTest(skill=name):
                data = path.read_text(encoding="utf-8")
                header = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", data)
                self.assertIsNotNone(header)
                self.assertEqual(header.group(1), name)
                self.assertLessEqual(len(name), 64)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                description = json.loads(header.group(2))
                self.assertIsInstance(description, str)
                self.assertTrue(0 < len(description) <= 1024)
                self.assertTrue(data[header.end():].strip())
                self.assertFalse(path.is_symlink())
                self.assertEqual(list(path.parent.iterdir()), [path])

    def test_readme_skill_links_and_anchors(self):
        self.assertEqual(set(re.findall(r"\(skills/([^/]+)/SKILL\.md\)", README)), EXPECTED)
        anchors = {slug(h) for h in re.findall(r"^#+ (.+)$", README, flags=re.M)}
        for link in re.findall(r"\]\(([^)]+)\)", README):
            with self.subTest(link=link):
                if link.startswith("#"):
                    self.assertIn(link[1:], anchors)
                elif not link.startswith(("https://", "http://")):
                    self.assertTrue((ROOT / link).is_file())

    def test_manual_install_both_clients(self):
        # Isolated fake home; do not touch a real user's installed skills.
        with tempfile.TemporaryDirectory() as td:
            for target in (".agents/skills", ".claude/skills"):
                dest = Path(td) / target
                shutil.copytree(ROOT / "skills", dest)
                self.assertEqual({p.parent.name for p in dest.glob("*/SKILL.md")}, EXPECTED)
                for name, source in skills().items():
                    with self.subTest(client=target, skill=name):
                        self.assertEqual(digest(source), digest(dest / name / "SKILL.md"))

    def test_local_zip_roundtrip(self):
        # Locally constructed ZIP, not a test of GitHub's hosted download.
        with tempfile.TemporaryDirectory() as td:
            dest = Path(td)
            with zipfile.ZipFile(dest / "catalog.zip", "w") as z:
                for p in [ROOT / "README.md", ROOT / "LICENSE.md",
                          *skills().values(), *(ROOT / "examples").glob("*.csv")]:
                    z.write(p, p.relative_to(ROOT))
            with zipfile.ZipFile(dest / "catalog.zip") as z:
                self.assertIsNone(z.testzip())
                z.extractall(dest / "extracted")
            extracted = skills(dest / "extracted")
            self.assertEqual(set(extracted), EXPECTED)
            for name, source in skills().items():
                self.assertEqual(digest(source), digest(extracted[name]))

    def test_connected_read_only_names(self):
        for name, allowed in CONNECTED.items():
            with self.subTest(skill=name):
                data = skills()[name].read_text(encoding="utf-8")
                self.assertEqual(set(re.findall(r"`((?:get|list|admin|create|update|delete|upload|sync)_\w+)`", data)), allowed)

    def test_connected_guard_text(self):
        # Regression checks on explicit rules; these do not execute an assistant.
        for name in CONNECTED:
            with self.subTest(skill=name):
                data = skills()[name].read_text(encoding="utf-8").lower()
                for phrase in (
                    "authenticated", "ask once before accessing", "never request passwords",
                    "stop the personalized workflow", "not personalized by soonos",
                    "do not invent account data", "never use admin tools",
                    "401", "403", "429", "do not retry", "use only what i pasted",
                    "never proceed to a later personalized tool call",
                    "successful authenticated response", "without calling any soonos tool",
                ):
                    self.assertIn(phrase, data, phrase)
                self.assertIn("https://soonos.life/connect-ai?", data)

    def test_standalone_optional_reads_are_opt_in(self):
        for name in DJ:
            with self.subTest(skill=name):
                data = skills()[name].read_text(encoding="utf-8")
                self.assertIn("Local by default", data)
                self.assertIn("When authorized", data)
                self.assertIn("Never call admin", data)
        for name in RB:
            with self.subTest(skill=name):
                data = skills()[name].read_text(encoding="utf-8")
                self.assertIn("Never modify the source", data)
                self.assertIn("claim live access", data)

    def test_dj_fixture_math_and_versions(self):
        crate = rows("crate.csv")
        self.assertEqual(len(crate), 7)
        eligible = [r for r in crate if int(r["energy_out_of_5"]) < 4]
        chosen = [next(r for r in eligible if r["title"] == t)
                  for t in ("Tide", "Glass", "Shade", "Air")]
        duration = [sum(int(v) * factor for v, factor in zip(r["duration"].split(":"), (60, 1))) for r in chosen]
        starts = [0]
        for seconds in duration[:-1]:
            starts.append(starts[-1] + seconds - 40)
        self.assertEqual(starts, [0, 290, 580, 870])
        self.assertEqual(starts[-1] + duration[-1], 1200)
        self.assertEqual(sum(r["title"] == "Tide" and r["version"] == "Extended" for r in crate), 2)
        self.assertEqual(sum(r["title"] == "Tide" and r["version"] == "Radio" for r in crate), 1)

    def test_rekordbox_fixture_math_tempo_and_keys(self):
        crate = rows("rekordbox.csv")
        self.assertEqual(len(crate), 4)
        chosen = [r for r in crate if 120 <= float(r["AverageBpm"]) <= 122]
        self.assertEqual([r["TrackID"] for r in chosen], ["11", "12", "13"])
        self.assertTrue(all(int(r["TotalTime"]) >= 300 for r in chosen))
        self.assertEqual([i * (300 - 30) for i in range(3)], [0, 270, 540])
        self.assertEqual(3 * 300 - 2 * 30, 840)
        for a, b in zip(chosen, chosen[1:]):
            ka, kb = a["Tonality"], b["Tonality"]
            self.assertEqual(ka[-1], kb[-1])
            self.assertEqual(int(ka[:-1]) % 12 + 1, int(kb[:-1]))
        self.assertEqual(chosen[-1]["PlayCount"], "")
        self.assertAlmostEqual(100 * (120 / 125 - 1), -4)
        self.assertEqual(16 * 240 / 120, 32)


if __name__ == "__main__":
    unittest.main(verbosity=2)
