import importlib.util
import os
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

from tests.util import HERE, ROOT, compiler

import goome


def run(name, script, *args, **env):
    e = dict(os.environ, GOOME_BACKEND="test", GOOME_TEST_SCRIPT=script, PYTHONPATH=ROOT)
    e.update(env)
    return subprocess.run([sys.executable, os.path.join(ROOT, "examples", name)] + list(args), env=e, cwd=ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)


class Examples(unittest.TestCase):
    def test_hello(self):
        r = run("hello.py", "screen 800x600 1; 2 click 100,100; 3 click 100,180; 4 key hi; 5 hotkey alt+h; 6 hotkey alt+h; 7 key \\e; end 20")
        out = r.stdout.decode()
        self.assertEqual(r.returncode, 0, r.stderr.decode())
        self.assertIn("backend: test", out)
        self.assertIn("click 100,100", out)
        self.assertIn("text 'h'", out)

    def test_grab(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "out.ppm")
            r = run("grab.py", "screen 320x200 1; end 5", "0", "10", "10", "40", "30", p)
            self.assertEqual(r.returncode, 0, r.stderr.decode())
            self.assertIn("40x30 px", r.stdout.decode())
            with open(p, "rb") as f:
                self.assertEqual(f.read(2), b"P6")
            r = run("grab.py", "end 1")
            self.assertEqual(r.returncode, 2)

    def test_ui_demo(self):
        r = run("ui_demo.py", "screen 1280x720 1; 3 click 60,62; 6 click 130,62; 9 click 200,62; 12 click 270,62; 15 click 600,52; end 30")
        self.assertEqual(r.returncode, 0, r.stderr.decode())
        self.assertIn("frames", r.stdout.decode())

    def test_custom(self):
        r = run("custom.py", "screen 1120x800 1; 3 click 606,292; end 8")
        self.assertEqual(r.returncode, 0, r.stderr.decode())
        self.assertIn("8 frames, gain 7.4 dB, playhead 2.4s, swatch 3, seg 1", r.stdout.decode())

    def test_anim(self):
        r = run("anim.py", "screen 880x760 1; end 120")
        self.assertEqual(r.returncode, 0, r.stderr.decode())
        self.assertRegex(r.stdout.decode(), r"120 frames, \d+ moving, side 1, mood red, bell 1")

    def test_text(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "text.ppm")
            e = dict(os.environ, PYTHONPATH=ROOT)
            e.pop("GOOME_BACKEND", None)
            r = subprocess.run([sys.executable, os.path.join(ROOT, "examples", "text.py"), p, os.path.join(HERE, "data", "dejavu-sub.ttf")], env=e,
                               cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
            self.assertEqual(r.returncode, 0, r.stderr.decode())
            self.assertIn("saved", r.stdout.decode())
            with open(p, "rb") as f:
                self.assertEqual(f.read(15), b"P6\n1120 1200\n25")

    def test_app(self):
        code = ("import runpy, sys; m = runpy.run_path(%r); app = m['app']; "
                "app.on_start(lambda: app.ui.theme.update(font=None)); sys.exit(m['main']())" % os.path.join(ROOT, "examples", "app.py"))
        e = dict(os.environ, GOOME_BACKEND="test", PYTHONPATH=ROOT)
        outs = []
        for script in ("screen 1x1 1; 3 click 67,160; 5 click 900,560; 6 key hi; 10 close; end 20",
                       "screen 1x1 1; 3 click 60,268; 6 key hi; 10 close; end 20"):
            e["GOOME_TEST_SCRIPT"] = script
            r = subprocess.run([sys.executable, "-c", code], env=e, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
            self.assertEqual(r.returncode, 0, r.stderr.decode())
            outs.append(r.stdout.decode())
        self.assertIn("5 notes, on 'Workout'", outs[0])
        self.assertIn("fri pullhi'", outs[0])
        self.assertIn("6 notes, on 'Untitled'", outs[1])

    def test_offscreen(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "off.png")
            e = dict(os.environ, PYTHONPATH=ROOT)
            e.pop("GOOME_BACKEND", None)
            r = subprocess.run([sys.executable, os.path.join(ROOT, "examples", "offscreen.py"), p], env=e, cwd=ROOT,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
            self.assertEqual(r.returncode, 0, r.stderr.decode())
            self.assertIn("check 1 volume", r.stdout.decode())
            with open(p, "rb") as f:
                png = f.read()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        w, h = struct.unpack(">II", png[16:24])
        self.assertEqual((w, h), (720, 660))
        n = struct.unpack(">I", png[33:37])[0]
        self.assertEqual(png[37:41], b"IDAT")
        self.assertEqual(len(zlib.decompress(png[41 : 41 + n])), h * (w * 3 + 1))

    def test_anything(self):
        cc = compiler()
        if not cc:
            if os.environ.get("GOOME_STRICT"):
                self.fail("no C compiler to build tests/anything.c")
            self.skipTest("no C compiler")
        script = "screen 1320x940 1; 2 click 200,120; 3 key x; 4 hover 600,300; 5 click 1000,480; 6 key 12; end 8"
        with tempfile.TemporaryDirectory() as d:
            exe = os.path.join(d, "anything.exe" if sys.platform == "win32" else "anything")
            inc = "-I" + os.path.join(ROOT, "native")
            objs = [os.path.join(d, "a.o"), os.path.join(d, "l.o")]
            subprocess.check_call([cc, "-O2", "-std=c99", "-ffp-contract=off", inc, "-c", "-o", objs[0], os.path.join(HERE, "anything.c")])
            subprocess.check_call([cc, "-O2", "-std=c99", inc, "-c", "-o", objs[1], os.path.join(ROOT, "native", "goome_lib.c")])
            subprocess.check_call([cc, "-o", exe] + objs + ([] if sys.platform == "win32" else ["-lm"]))
            hashes = []
            for cmd in ([exe], [sys.executable, os.path.join(ROOT, "examples", "anything.py")]):
                out = os.path.join(d, str(len(hashes)))
                os.makedirs(out)
                e = dict(os.environ, GOOME_BACKEND="test", GOOME_TEST_SCRIPT=script, GOOME_TEST_SHOTS=out, PYTHONPATH=ROOT)
                r = subprocess.run(cmd, env=e, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
                self.assertEqual(r.returncode, 0, r.stderr.decode())
                got = {}
                for n in sorted(os.listdir(out)):
                    with open(os.path.join(out, n), "rb") as f:
                        got[n] = "%08x" % zlib.crc32(f.read())
                    os.remove(os.path.join(out, n))
                hashes.append(got)
        self.assertGreater(len(hashes[0]), 5)
        self.assertEqual(hashes[1], hashes[0])

    def test_pygame(self):
        if importlib.util.find_spec("pygame") is None:
            self.skipTest("no pygame, its optional")
        e = dict(os.environ, PYTHONPATH=ROOT, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
        e.pop("GOOME_BACKEND", None)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "examples", "pygame_embed.py"), "10"], env=e, cwd=ROOT,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr.decode())
        self.assertIn("ran 10 frames", r.stdout.decode())

    def load_pyglet_example(self):
        if importlib.util.find_spec("pyglet") is None:
            self.skipTest("no pyglet, its optional")
        spec = importlib.util.spec_from_file_location("pyglet_embed", os.path.join(ROOT, "examples", "pyglet_embed.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def test_pyglet_overlay(self):
        mod = self.load_pyglet_example()
        o = mod.Overlay(800, 600)
        o.ui.theme.update(font=None, anim_ms=0)
        try:
            for _ in range(3):
                o.update(60.0)
            self.assertTrue(o.changed or o.g.frame_dirty() is None)
            self.assertEqual((o.speed, o.size, o.quit), (1.0, 40, False))
            o.motion(200, 600 - 133)
            o.button(200, 600 - 133, mod.mouse.LEFT, True)
            o.update(60.0)
            o.button(200, 600 - 133, mod.mouse.LEFT, False)
            o.update(60.0)
            self.assertGreater(o.speed, 2.0)
            self.assertFalse(o.wants_click())
            o.motion(500, 100)
            o.update(60.0)
            self.assertTrue(o.wants_click())
            o.motion(62, 600 - 257)
            o.update(60.0)
            o.button(62, 600 - 257, mod.mouse.LEFT, True)
            o.update(60.0)
            o.button(62, 600 - 257, mod.mouse.LEFT, False)
            o.update(60.0)
            self.assertTrue(o.quit)
            self.assertTrue(any(o.pixels))
        finally:
            o.close()

    def test_pyglet_input_mapping(self):
        mod = self.load_pyglet_example()
        o = mod.Overlay(100, 80)
        try:
            o.motion(10, 70)
            o.button(10, 70, mod.mouse.RIGHT, True)
            o.scroll(10, 70, 2.0)
            o.scroll(10, 70, -0.3)
            o.text("a")
            o.text("\x03")
            o.key(mod.key.BACKSPACE, 0)
            o.key(ord("c"), mod.key.MOD_CTRL)
            o.key(ord("c"), 0)
            got = [(e.type, e.x, e.y, e.button, e.dy, e.key, e.mods, e.text) for e in o.g.events(0)]
        finally:
            o.close()
        self.assertEqual(got, [
            (goome.MOTION, 10, 10, 0, 0, 0, 0, ""),
            (goome.DOWN, 10, 10, 3, 0, 0, 0, ""),
            (goome.SCROLL, 10, 10, 0, -2, 0, 0, ""),
            (goome.SCROLL, 10, 10, 0, 1, 0, 0, ""),
            (goome.KEY, 0, 0, 0, 0, ord("a"), 0, "a"),
            (goome.KEY, 0, 0, 0, 0, goome.K_BACKSPACE, 0, ""),
            (goome.KEY, 0, 0, 0, 0, ord("c"), goome.CTRL, ""),
        ])

    def test_pyglet(self):
        self.load_pyglet_example()
        e = dict(os.environ, PYTHONPATH=ROOT)
        e.pop("GOOME_BACKEND", None)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "examples", "pyglet_embed.py"), "10"], env=e, cwd=ROOT,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
        if r.returncode == 3:
            self.skipTest("no display for pyglet")
        self.assertEqual(r.returncode, 0, r.stderr.decode())
        self.assertIn("ran 10 frames", r.stdout.decode())


if __name__ == "__main__":
    unittest.main()
