import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest

from tests.util import ROOT

GOOD = """\
import goome

g = goome.open_offscreen(320, 200)
ui = g.ui()
win = goome.Window(10, 10, 200)
volume = 0.5
name = "sev"
with ui.frame() as c:
    if c is not None:
        c.rect(0, 0, 10, 10, 0xFF112233)
        with ui.window("hi", win) as shown:
            if shown:
                volume = ui.slider("Volume", volume, 0, 1, "%.1f")
                name = ui.input("Name", name)
                if ui.button("Go"):
                    ui.toast(name)
theme = ui.theme.copy().make(0xFF8B5CF6)
ui.push_theme(theme)
ui.pop()
f: float = volume
s: str = name
"""

BAD = """\
import goome

ui = goome.open_offscreen(10, 10).ui()
ui.button(5)
x: str = ui.slider("a", 0.5)
ui.nothing_here()
"""


def mypy(code, *extra):
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "client.py")
        with open(src, "w") as f:
            f.write(code)
        e = dict(os.environ, MYPYPATH=ROOT)
        return subprocess.run([sys.executable, "-m", "mypy", "--cache-dir", os.path.join(d, "cache"), "--strict", src] + list(extra), env=e,
                              cwd=d, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)


class Types(unittest.TestCase):
    def setUp(self):
        if importlib.util.find_spec("mypy") is None:
            if os.environ.get("GOOME_STRICT"):
                self.fail("mypy is not installed")
            self.skipTest("no mypy")

    def test_marker_ships(self):
        for n in ("py.typed", "__init__.pyi", "core.pyi", "draw.pyi", "ui.pyi", "app.pyi"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, "goome", n)), n)

    def test_client_checks(self):
        r = mypy(GOOD)
        self.assertEqual(r.returncode, 0, r.stdout.decode())

    def test_wrong_calls_are_caught(self):
        r = mypy(BAD)
        out = r.stdout.decode()
        self.assertEqual(r.returncode, 1, out)
        self.assertEqual(out.count("error:"), 3, out)

    def test_stubs_match_runtime(self):
        if sys.version_info < (3, 9):
            self.skipTest("the stubtest that runs on 3.8 flags star imports in the stubs")
        r = subprocess.run([sys.executable, "-m", "mypy.stubtest", "goome", "--ignore-missing-stub"], env=dict(os.environ, PYTHONPATH=ROOT), cwd=ROOT,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout.decode() + r.stderr.decode())


if __name__ == "__main__":
    unittest.main()
