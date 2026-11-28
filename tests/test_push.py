import unittest

from tests.util import fnv

import goome


class Kit(object):
    def __init__(self):
        self.g = goome.open_offscreen(300, 200, 1, "push")
        self.u = self.g.ui()
        self.u.theme.update(anim_ms=0, font=None, font_size=14)
        self.u.a11y(True)

    def close(self):
        self.u.close()
        self.g.close()

    def feed(self):
        for ev in self.g.events(0):
            self.u.feed(ev)

    def draw(self, body, frames=3):
        for _ in range(frames):
            self.feed()
            with self.u.frame(0) as c:
                if c is None:
                    continue
                with self.u.window("w", goome.Window(6, 6, 240, 0), 0) as shown:
                    if shown:
                        body(self.u)
        f = self.g.last_frame()
        return fnv(f.pixels, f.w, f.h, f.stride)

    def button(self, label):
        for n in self.u.a11y_tree():
            if n.label == label and n.role_name == "button":
                return n
        return None

    def click(self, label):
        n = self.button(label)
        self.g.push_click(n.x + n.w / 2, n.y + n.h / 2)


def widgets(u):
    u.heading("Theme")
    u.button("Go")
    u.checkbox("Sound", True)
    u.slider("Volume", 40, 0, 100, "%.0f")


class PushTheme(unittest.TestCase):
    def setUp(self):
        self.k = Kit()
        self.light = self.k.u.theme.copy().preset("light")
        self.mint = self.k.u.theme.copy().make(0xFF22AA66, dark=False, radius=4)

    def tearDown(self):
        self.k.close()

    def test_changes_the_look_and_pop_restores_it(self):
        k = self.k
        plain = k.draw(widgets)

        def pushed(u):
            u.push_theme(self.light)
            widgets(u)
            u.pop()

        self.assertNotEqual(k.draw(pushed), plain)
        self.assertEqual(k.draw(widgets), plain)

    def test_pushed_theme_stops_at_pop(self):
        k = self.k

        def body(u):
            u.push_theme(self.light)
            u.button("Light")
            u.pop()
            u.button("Dark")

        def light_only(u):
            u.push_theme(self.light)
            u.button("Light")
            u.pop()
            u.push_theme(self.light)
            u.button("Dark")
            u.pop()

        def dark_only(u):
            u.button("Light")
            u.button("Dark")

        mixed = k.draw(body)
        self.assertNotEqual(mixed, k.draw(light_only))
        self.assertNotEqual(mixed, k.draw(dark_only))

    def test_nested_pushes(self):
        k = self.k

        def nested(n):
            def body(u):
                u.push_theme(self.light)
                u.push_theme(self.mint)
                u.pop(n)
                widgets(u)
                u.pop(2 - n)
            return body

        def only(theme):
            def body(u):
                u.push_theme(theme)
                widgets(u)
                u.pop()
            return body

        plain = k.draw(widgets)
        self.assertEqual(k.draw(nested(2)), plain)
        self.assertEqual(k.draw(nested(1)), k.draw(only(self.light)))
        self.assertEqual(k.draw(nested(0)), k.draw(only(self.mint)))
        self.assertNotEqual(k.draw(only(self.light)), k.draw(only(self.mint)))

    def test_style_does_the_same(self):
        k = self.k

        def pushed(u):
            u.push_theme(self.mint)
            widgets(u)
            u.pop()

        def styled(u):
            with u.style(self.mint):
                widgets(u)

        self.assertEqual(k.draw(styled), k.draw(pushed))

    def test_copy_is_not_the_live_theme(self):
        k = self.k
        plain = k.draw(widgets)
        copy = k.u.theme.copy()
        copy.accent = 0xFFFF0000

        def pushed(u):
            with u.style(copy):
                widgets(u)

        self.assertEqual(k.u.theme.accent, k.u.theme.copy().accent)
        self.assertNotEqual(k.u.theme.accent, 0xFFFF0000)
        self.assertNotEqual(k.draw(pushed), plain)
        self.assertEqual(k.draw(widgets), plain)

    def test_edit_after_push_leaves_the_pushed_one_alone(self):
        k = self.k
        copy = k.u.theme.copy().make(0xFF3366FF)

        def body(u):
            u.push_theme(copy)
            widgets(u)
            u.pop()

        first = k.draw(body)
        self.assertEqual(k.draw(body), first)
        copy.accent = 0xFFFF3366
        self.assertNotEqual(k.draw(body), first)

    def test_needs_a_theme(self):
        u = self.k.u
        for bad in (None, {}, "light", 5, self.k.u):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    u.push_theme(bad)

    def test_pop_balances(self):
        k = self.k

        def body(u):
            for _ in range(5):
                u.push_theme(self.light)
            u.pop(5)
            u.pop(0)
            widgets(u)

        self.assertEqual(k.draw(body), k.draw(widgets))


class PopupClose(unittest.TestCase):
    def setUp(self):
        self.k = Kit()
        self.seen = []
        self.closed = 0

    def tearDown(self):
        self.k.close()

    def run_frames(self, n, body):
        for _ in range(n):
            self.k.feed()
            with self.k.u.frame(0) as c:
                if c is not None:
                    body(self.k.u)

    def single(self, u):
        if u.button("Open"):
            u.popup_open("p")
        with u.popup("p") as shown:
            self.seen.append(bool(shown))
            if shown:
                u.label("body")
                if u.button("Close"):
                    u.popup_close()
                    self.closed += 1

    def test_button_inside_closes_it(self):
        k = self.k
        self.run_frames(3, self.single)
        self.assertEqual(self.seen, [False] * 3)
        k.click("Open")
        self.run_frames(3, self.single)
        self.assertEqual(self.seen[3:], [True] * 3)
        self.assertEqual(self.closed, 0)
        k.click("Close")
        self.run_frames(1, self.single)
        self.assertEqual(self.closed, 1)
        self.seen[:] = []
        self.run_frames(3, self.single)
        self.assertEqual(self.seen, [False] * 3)
        self.assertEqual(self.closed, 1)

    def test_can_open_again(self):
        k = self.k
        self.run_frames(2, self.single)
        for _ in range(2):
            k.click("Open")
            self.run_frames(2, self.single)
            self.assertTrue(self.seen[-1])
            k.click("Close")
            self.run_frames(2, self.single)
            self.assertFalse(self.seen[-1])
        self.assertEqual(self.closed, 2)

    def test_without_a_popup_does_nothing(self):
        def body(u):
            u.popup_close()
            u.button("Fine")

        self.run_frames(3, body)
        self.assertIsNotNone(self.k.button("Fine"))

    def test_only_the_innermost_closes(self):
        k = self.k
        state = dict(outer=[], inner=[])

        def body(u):
            if u.button("Open"):
                u.popup_open("outer")
            with u.popup("outer") as outer:
                state["outer"].append(bool(outer))
                if outer:
                    if u.button("More"):
                        u.popup_open("inner")
                    with u.popup("inner") as inner:
                        state["inner"].append(bool(inner))
                        if inner:
                            if u.button("Done"):
                                u.popup_close()

        self.run_frames(2, body)
        k.click("Open")
        self.run_frames(2, body)
        k.click("More")
        self.run_frames(2, body)
        self.assertTrue(state["inner"][-1])
        k.click("Done")
        self.run_frames(2, body)
        self.assertFalse(state["inner"][-1])
        self.assertTrue(state["outer"][-1])

    def test_escape_closes_too(self):
        k = self.k
        self.run_frames(2, self.single)
        k.click("Open")
        self.run_frames(2, self.single)
        self.assertTrue(self.seen[-1])
        k.g.push(goome.KEY, key=goome.K_ESC)
        self.run_frames(2, self.single)
        self.assertFalse(self.seen[-1])

    def test_closed_ui_raises(self):
        k = Kit()
        u = k.u
        k.close()
        with self.assertRaises(goome.GoomeError):
            u.popup_close()


if __name__ == "__main__":
    unittest.main()
