import json
import os
import py_compile
import re
import subprocess
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ALLOWED_PLUGIN_KEYS = {
    "name",
    "displayName",
    "description",
    "version",
    "author",
    "homepage",
    "repository",
    "suggestedPrompts",
}


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def run_cli(rel_path, args=None, stdin_text=None):
    script = os.path.join(REPO_ROOT, rel_path)
    return subprocess.run(
        [sys.executable, script] + (args or []),
        input=stdin_text,
        text=True,
        encoding="utf-8",
        capture_output=True,
    )


class RepoIntegrityTests(unittest.TestCase):
    def test_json_files_and_plugin_manifest(self):
        manifest = read_json(os.path.join(REPO_ROOT, "plugin.json"))
        self.assertEqual(set(manifest.keys()) - ALLOWED_PLUGIN_KEYS, set())
        self.assertEqual(len(manifest.get("suggestedPrompts", [])), 3)

        for dirpath, _, files in os.walk(REPO_ROOT):
            if ".git" in dirpath or "__pycache__" in dirpath:
                continue
            for fn in files:
                p = os.path.join(dirpath, fn)
                if fn.endswith(".json"):
                    with self.subTest(json_file=os.path.relpath(p, REPO_ROOT)):
                        read_json(p)
                elif fn.endswith(".py"):
                    with self.subTest(py_file=os.path.relpath(p, REPO_ROOT)):
                        py_compile.compile(p, doraise=True)

    def test_skills_frontmatter(self):
        skills_dir = os.path.join(REPO_ROOT, "skills")
        dirs = sorted(d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d)))
        self.assertEqual(len(dirs), 13)
        for d in dirs:
            md_path = os.path.join(skills_dir, d, "SKILL.md")
            self.assertTrue(os.path.isfile(md_path), f"Missing SKILL.md in {d}")
            txt = read_text(md_path)
            m = re.match(r"^---\r?\n(.*?)\r?\n---", txt, re.DOTALL)
            self.assertIsNotNone(m, f"Missing YAML frontmatter in {d}")
            fm = m.group(1)
            nm = re.search(r"^name:\s*(\S+)", fm, re.M)
            self.assertIsNotNone(nm, f"Missing name in {d}")
            self.assertEqual(nm.group(1).strip("'" + '"'), d)
            self.assertRegex(fm, r"(?m)^description:\s*\S+")

    def test_rubric_and_slop_lexicon(self):
        rubric_path = None
        for dirpath, _, files in os.walk(os.path.join(REPO_ROOT, "skills")):
            if "rubric.json" in files:
                rubric_path = os.path.join(dirpath, "rubric.json")
                break
        self.assertIsNotNone(rubric_path)
        rubric = read_json(rubric_path)
        self.assertEqual(sum(item["points"] for item in rubric["items"]), 100)

        slop = read_json(os.path.join(REPO_ROOT, "skills", f"tt-human", "slop.json"))
        phrase_keys = {p["find"].lower() for p in slop["phrases"]}
        self.assertIn("di era digital saat ini", phrase_keys)
        self.assertIn("tanpa basa-basi lagi", phrase_keys)
        for s in slop["structures"]:
            re.compile(s["regex"], re.MULTILINE)

class TikTokCliTests(unittest.TestCase):
    def test_hooks_json_regexes(self):
        data = read_json(os.path.join(REPO_ROOT, "skills/tt-video/hooks.json"))
        self.assertEqual(len(data["hooks"]), 26)
        for h in data["hooks"]:
            re.compile(h["match"], re.IGNORECASE)

    def test_hookscore_en_and_id(self):
        r_en = run_cli("skills/tt-video/hookscore.py", ["--hook", "I lost $18,000 in 3 days because of one bad contract.", "--json"])
        self.assertIn(r_en.returncode, (0, 1))
        self.assertGreaterEqual(json.loads(r_en.stdout)["score"], 65)

        r_id = run_cli("skills/tt-video/hookscore.py", ["--hook", "Jangan buang Rp 500rb cuma buat beli tools AI yang salah.", "--json"])
        self.assertEqual(r_id.returncode, 0)
        self.assertEqual(json.loads(r_id.stdout)["verdict"], "STRONG")

    def test_beats_caption_swipe_and_humanizer(self):
        script = "Jangan buang Rp 500rb buat tools AI salah.\nCek 3 angka ini dulu.\nHemat Rp 500rb tiap bulan."
        rb = run_cli("skills/tt-video/beats.py", ["--target", "12", "--json"], stdin_text=script)
        self.assertEqual(rb.returncode, 0)
        self.assertGreater(json.loads(rb.stdout)["total_words"], 0)

        cap = "Jangan buang Rp 500rb buat beli tools AI yang salah.\n\nSimpan ceklis 3 tools ini.\n\n#belajarai #toolsai #tipsproduktif"
        rc = run_cli("skills/tt-caption/caption.py", ["--keywords", "tools AI", "--json"], stdin_text=cap)
        self.assertIn(rc.returncode, (0, 1))
        self.assertGreater(json.loads(rc.stdout)["characters"], 0)

        tsv = "account\tfollowers\tmedian\tviews\thook\n@a\t10000\t2000\t180000\tJangan buang Rp 500rb cuma buat beli tools AI yang salah.\n@b\t50000\t40000\t45000\tHalo guys aku mau cerita."
        rs = run_cli("skills/tt-viral/swipe.py", ["--json"], stdin_text=tsv)
        self.assertEqual(rs.returncode, 0)
        self.assertEqual(json.loads(rs.stdout)["n"], 2)

        rh = run_cli("skills/tt-human/humanize.py", ["--json"], stdin_text="Di era digital saat ini — wait till the end! Jangan lupa like komen dan share.")
        self.assertEqual(rh.returncode, 0)
        cleaned = json.loads(rh.stdout)["text"]
        self.assertNotIn("\u2014", cleaned)
        self.assertNotIn("di era digital saat ini", cleaned.lower())

        rd = run_cli("skills/tt-human/detect.py", ["--json"], stdin_text="Aku rugi Rp 500rb gara-gara salah pilih paket. Kamu pernah kena juga? Cek 2 angka ini sebelum bayar.")
        self.assertIn(rd.returncode, (0, 1))
        self.assertGreaterEqual(json.loads(rd.stdout)["human_score"], 60)


if __name__ == "__main__":
    unittest.main()
