import math
import sys

try:
    import pyglet

    pyglet.options["shadow_window"] = False
    from pyglet import gl
    from pyglet.window import key, mouse
except ImportError:
    print("this one needs pyglet: pip install pyglet", file=sys.stderr)
    sys.exit(2)

import goome

W, H = 800, 600

KEYS = {
    key.BACKSPACE: goome.K_BACKSPACE, key.TAB: goome.K_TAB, key.RETURN: goome.K_ENTER, key.ENTER: goome.K_ENTER,
    key.ESCAPE: goome.K_ESC, key.DELETE: goome.K_DELETE, key.LEFT: goome.K_LEFT, key.RIGHT: goome.K_RIGHT,
    key.UP: goome.K_UP, key.DOWN: goome.K_DOWN, key.HOME: goome.K_HOME, key.END: goome.K_END,
}
BUTTONS = {mouse.LEFT: 1, mouse.MIDDLE: 2, mouse.RIGHT: 3}
CURSORS = {
    goome.CURSOR_IBEAM: pyglet.window.BaseWindow.CURSOR_TEXT, goome.CURSOR_HAND: pyglet.window.BaseWindow.CURSOR_HAND,
    goome.CURSOR_RESIZE_EW: pyglet.window.BaseWindow.CURSOR_SIZE_LEFT_RIGHT,
    goome.CURSOR_RESIZE_NS: pyglet.window.BaseWindow.CURSOR_SIZE_UP_DOWN,
}


def mods(m):
    return (goome.SHIFT if m & key.MOD_SHIFT else 0) | (goome.CTRL if m & key.MOD_CTRL else 0) | (goome.ALT if m & key.MOD_ALT else 0)


class Overlay(object):
    def __init__(self, width=W, height=H):
        self.w, self.h = width, height
        self.g = goome.open_offscreen(width, height)
        self.ui = self.g.ui()
        self.stride = width * 4
        self.pixels = bytearray(self.stride * height)
        self.win = goome.Window(24, 24, 260, 0)
        self.speed, self.size, self.color = 1.0, 40, 0xFF6FDC5F
        self.fps = 0.0
        self.paused = False
        self.quit = False
        self.cursor = -1
        self.changed = True

    def close(self):
        self.ui.close()
        self.g.close()

    def motion(self, x, y):
        self.g.push(goome.MOTION, x=x, y=self.h - y)

    def button(self, x, y, button, down):
        if button in BUTTONS:
            self.g.push(goome.DOWN if down else goome.UP, x=x, y=self.h - y, button=BUTTONS[button])

    def scroll(self, x, y, dy):
        if dy:
            self.g.push(goome.SCROLL, x=x, y=self.h - y, dy=int(-dy) if abs(dy) >= 1 else (-1 if dy > 0 else 1))

    def text(self, text):
        if text.isprintable():
            self.g.push_text(text)

    def key(self, symbol, modifiers):
        if symbol in KEYS:
            self.g.push(goome.KEY, key=KEYS[symbol], mods=mods(modifiers))
        elif modifiers & key.MOD_CTRL and 0 < symbol < 128:
            self.g.push(goome.KEY, key=symbol, mods=mods(modifiers))

    def wants_click(self):
        return not self.ui.wants_mouse

    def update(self, fps):
        self.fps = fps
        g, ui = self.g, self.ui
        for ev in g.events(0):
            ui.feed(ev)
        with ui.frame(0) as c:
            if c is not None:
                with ui.window("game settings", self.win, goome.WIN_MOVE | goome.WIN_COLLAPSE):
                    ui.label("fps %.0f" % self.fps)
                    self.speed = ui.slider("Speed", self.speed, 0, 4, "%.1f")
                    self.size = ui.slider_int("Size", self.size, 5, 120)
                    self.color = ui.color("Color", self.color)
                    if ui.button("Quit"):
                        self.quit = True
        r = g.frame_dirty()
        self.changed = r is not None
        if r is not None:
            g.frame_copy(memoryview(self.pixels)[r.y * self.stride + r.x * 4 :], self.stride, goome.FMT_BGRA_PREMUL, r)
        return self.changed

    def image(self):
        return pyglet.image.ImageData(self.w, self.h, "BGRA", bytes(self.pixels), pitch=-self.stride)


class Game(pyglet.window.Window):
    def __init__(self, frames=0):
        pyglet.window.Window.__init__(self, W, H, "goome inside pyglet")
        self.overlay = Overlay(W, H)
        self.batch = pyglet.graphics.Batch()
        self.ball = pyglet.shapes.Circle(400, 270, 40, color=(111, 220, 95), batch=self.batch)
        self.texture = pyglet.image.Texture.create(W, H)
        self.texture.blit_into(self.overlay.image(), 0, 0, 0)
        self.sprite = pyglet.sprite.Sprite(self.texture, blend_src=gl.GL_ONE, blend_dest=gl.GL_ONE_MINUS_SRC_ALPHA)
        self.limit = frames
        self.drawn = 0
        self.t = 0.0
        self.stale = False
        self.fps = 60.0
        pyglet.gl.glClearColor(24 / 255, 28 / 255, 36 / 255, 1)
        pyglet.clock.schedule_interval(self.tick, 1 / 60)

    def tick(self, dt):
        o = self.overlay
        if not o.paused:
            self.t += o.speed * dt
        self.ball.x = 400 + math.cos(self.t) * 220
        self.ball.y = 270 + math.sin(self.t * 2) * 120
        self.ball.radius = o.size
        c = o.color
        self.ball.color = ((c >> 16) & 255, (c >> 8) & 255, c & 255)
        self.fps = self.fps * 0.9 + 0.1 / max(dt, 1e-6)
        self.stale = o.update(self.fps) or self.stale
        if o.cursor != o.g.cursor:
            o.cursor = o.g.cursor
            name = CURSORS.get(o.cursor, self.CURSOR_DEFAULT)
            self.set_mouse_cursor(self.get_system_mouse_cursor(name))
        if o.quit:
            self.close()

    def on_draw(self):
        if self.stale:
            self.texture.blit_into(self.overlay.image(), 0, 0, 0)
            self.stale = False
        self.clear()
        self.batch.draw()
        self.sprite.draw()
        self.drawn += 1
        if self.limit and self.drawn >= self.limit:
            self.close()

    def on_mouse_motion(self, x, y, dx, dy):
        self.overlay.motion(x, y)

    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        self.overlay.motion(x, y)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == mouse.LEFT and self.overlay.wants_click():
            self.overlay.paused = not self.overlay.paused
        self.overlay.button(x, y, button, True)

    def on_mouse_release(self, x, y, button, modifiers):
        self.overlay.button(x, y, button, False)

    def on_mouse_scroll(self, x, y, scroll_x, scroll_y):
        self.overlay.scroll(x, y, scroll_y)

    def on_text(self, text):
        self.overlay.text(text)

    def on_key_press(self, symbol, modifiers):
        self.overlay.key(symbol, modifiers)
        return True

    def on_close(self):
        pyglet.clock.unschedule(self.tick)
        self.overlay.close()
        pyglet.window.Window.on_close(self)
        pyglet.app.exit()


def main():
    frames = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    try:
        game = Game(frames)
    except Exception as e:
        if type(e).__name__ not in ("NoSuchDisplayException", "NoSuchConfigException"):
            raise
        print("cant open a window here: %s" % e, file=sys.stderr)
        return 3
    pyglet.app.run()
    print("ran %d frames" % game.drawn)
    return 0


if __name__ == "__main__":
    sys.exit(main())
