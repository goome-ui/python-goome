from types import TracebackType
from typing import Any, Callable, Dict, FrozenSet, Iterator, List, NamedTuple, Optional, Sequence, Tuple, Type, Union
from .core import Event, Goome
from .draw import Bitmap, Canvas, Font, Radii


WIN_MOVE: int
WIN_RESIZE: int
WIN_COLLAPSE: int
WIN_NO_TITLE: int
WIN_CLOSE: int
APP_TITLEBAR: int
APP_MENUBAR: int
APP_STATUSBAR: int
APP_NO_PAD: int
EDIT_READONLY: int
EDIT_LINE_NUMBERS: int
EDIT_WRAP: int
EDIT_MONO: int
TABLE_SORTABLE: int
TABLE_RESIZABLE: int
TABLE_STRIPES: int
TABLE_BORDERS: int
INPUT_PASSWORD: int
INPUT_READONLY: int
INPUT_NUMBER: int
INPUT_NO_SELECT_ON_FOCUS: int
INPUT_ENTER_RETURNS: int
S_BG: int
S_PANEL: int
S_BORDER: int
S_TEXT: int
S_TEXT_DIM: int
S_ACCENT: int
S_ACCENT_TEXT: int
S_HOVER: int
S_ACTIVE: int
S_INPUT_BG: int
S_SHADOW: int
S_RADIUS: int
S_PAD: int
S_GAP: int
S_BORDER_WIDTH: int
S_FONT_SIZE: int
S_SHADOW_BLUR: int
S_ANIM_MS: int
S_FOCUS: int
S_SELECT: int
S_CARET: int
S_LINK: int
S_BADGE: int
S_TOAST: int
S_TOOLTIP: int
S_DANGER: int
S_KNOB: int
S_DIM: int
S_CHECK_SIZE: int
S_CHECK_RADIUS: int
S_TOGGLE_W: int
S_TOGGLE_H: int
S_SLIDER_H: int
S_SLIDER_TRACK: int
S_KNOB_SIZE: int
S_SCROLL_W: int
S_SCROLL_MIN: int
S_ITEM_H: int
S_MENU_ITEM_H: int
S_TAB_H: int
S_WIN_TITLE_H: int
S_APP_TITLE_H: int
S_MENUBAR_H: int
S_STATUSBAR_H: int
S_FOCUS_W: int
S_FOCUS_GAP: int
S_SEP_W: int
S_GRIP: int
S_INDENT: int
S_PLOT_W: int
S_SPINNER: int
S_CARET_W: int
S_WIN_MIN_W: int
S_WIN_MIN_H: int
S_POP_GAP: int
S_MENU_GAP: int
S_TIP_PAD_X: int
S_TIP_PAD_Y: int
S_TIP_X: int
S_TIP_Y: int
S_TIP_RADIUS: int
S_SHADOW_X: int
S_SHADOW_Y: int
S_ALIGN: int
S_HEADING_SIZE: int
S_SMALL_SIZE: int
S_EASE: int
S_HOVER_MS: int
S_PRESS_MS: int
S_POPUP_MS: int
S_COLLAPSE_MS: int
S_TOAST_FADE_MS: int
S_COUNT: int
STYLE_NAMES: Tuple[str, ...]
STYLE_COLORS: FrozenSet[int]
STYLE_NUMS: FrozenSet[int]
ALIGN_NAMES: Tuple[str, ...]
ALIGN_AUTO: int
ALIGN_LEFT: int
ALIGN_CENTER: int
ALIGN_RIGHT: int
EASE_NAMES: Tuple[str, ...]
EASE_SMOOTH: int
EASE_LINEAR: int
EASE_OUT: int
EASE_IN_OUT: int
EASE_BACK: int
EASE_CUSTOM: int
EASE_IN: int
EASE_SPRING: int
EASE_BOUNCE: int
PRESET_NAMES: Tuple[str, ...]
PRESET_DARK: int
PRESET_LIGHT: int
PRESET_MIDNIGHT: int
PRESET_PAPER: int
PRESET_MINT: int
PRESET_HIGH_CONTRAST: int
PRESET_ROSE: int
PRESET_SKY: int
PRESET_COUNT: int
ACT_NAMES: Tuple[str, ...]
ACT_COPY: int
ACT_CUT: int
ACT_PASTE: int
ACT_UNDO: int
ACT_REDO: int
ACT_SELECT_ALL: int
ACT_WORD_LEFT: int
ACT_WORD_RIGHT: int
ACT_DEL_WORD_LEFT: int
ACT_DEL_WORD_RIGHT: int
ACT_DOC_START: int
ACT_DOC_END: int
ACT_COUNT: int
CUR_NAMES: Tuple[str, ...]
CUR_BUTTON: int
CUR_INPUT: int
CUR_LINK: int
CUR_DRAG_VALUE: int
CUR_SPLIT_X: int
CUR_SPLIT_Y: int
CUR_GRIP: int
CUR_COLUMN: int
CUR_DRAG_DROP: int
CUR_CUSTOM_X: int
CUR_CUSTOM_Y: int
CUR_CUSTOM_XY: int
CUR_COUNT: int
SKIN_BUTTON: int
SKIN_PANEL: int
SKIN_INPUT: int
SKIN_CHECKBOX: int
SKIN_RADIO: int
SKIN_TOGGLE: int
SKIN_SLIDER_TRACK: int
SKIN_SLIDER_FILL: int
SKIN_SCROLLBAR: int
SKIN_TAB: int
SKIN_TITLEBAR: int
SKIN_TOOLTIP: int
SKIN_MENU: int
SKIN_POPUP: int
SKIN_COUNT: int
SKIN_KINDS: Dict[str, int]
ICON_NAMES: Tuple[str, ...]
ICON_ARROW_DOWN: int
ICON_ARROW_RIGHT: int
ICON_ARROW_UP: int
ICON_ARROW_LEFT: int
ICON_CHECK: int
ICON_RADIO_DOT: int
ICON_CLOSE: int
ICON_MINIMIZE: int
ICON_MAXIMIZE: int
ICON_RESTORE: int
ICON_RESIZE: int
ICON_SORT_UP: int
ICON_SORT_DOWN: int
ICON_PLUS: int
ICON_MINUS: int
ICON_SLIDER_KNOB: int
ICON_TOGGLE_KNOB: int
ICON_COLLAPSE: int
ICON_EXPAND: int
ICON_DRAG_HANDLE: int
ICON_TOAST: int
ICON_PICKER: int
ICON_COUNT: int
ROLE_NAMES: Tuple[str, ...]
ROLE_NONE: int
ROLE_WINDOW: int
ROLE_BUTTON: int
ROLE_CHECKBOX: int
ROLE_RADIO: int
ROLE_SLIDER: int
ROLE_TEXT: int
ROLE_INPUT: int
ROLE_COMBO: int
ROLE_LIST: int
ROLE_ITEM: int
ROLE_TAB: int
ROLE_MENU: int
ROLE_MENUITEM: int
ROLE_TABLE: int
ROLE_TREE: int
ROLE_PROGRESS: int
ROLE_IMAGE: int
ROLE_GROUP: int
ROLE_DIALOG: int
A11Y_FOCUSED: int
A11Y_CHECKED: int
A11Y_DISABLED: int
A11Y_EXPANDED: int
A11Y_SELECTED: int
A11Y_ACTIONS: Tuple[str, ...]
ITEM_DRAG_X: int
ITEM_DRAG_Y: int
ITEM_FOCUSABLE: int
ITEM_NO_HIT: int
ITEM_REPEAT: int

class Sort(NamedTuple):
    changed: bool
    col: int
    desc: bool

class Skin(NamedTuple):
    bitmap: Bitmap
    left: float
    top: float
    right: float
    bottom: float

class _Either:
    fn: Callable[..., Any]
    def __init__(self, fn: Callable[..., Any]) -> None: ...
    def __get__(self, obj: Any, cls: Any) -> Callable[..., Any]: ...

class Icons:
    def __init__(self, theme: Theme) -> None: ...
    def __len__(self) -> int: ...
    def __getitem__(self, i: Union[int, str]) -> Optional[Bitmap]: ...
    def __setitem__(self, i: Union[int, str], bmp: Optional[Bitmap]) -> None: ...
    def __delitem__(self, i: Union[int, str]) -> None: ...
    def __iter__(self) -> Iterator[Optional[Bitmap]]: ...
    def clear(self) -> None: ...

class Theme:
    bg: int
    panel: int
    border: int
    text: int
    text_dim: int
    accent: int
    accent_text: int
    hover: int
    active: int
    input_bg: int
    shadow: int
    focus: int
    select: int
    caret: int
    link: int
    badge: int
    toast: int
    tooltip: int
    danger: int
    knob: int
    dim: int
    radius: float
    pad: float
    gap: float
    border_width: float
    font_size: float
    shadow_blur: float
    anim_ms: float
    check_size: float
    check_radius: float
    toggle_w: float
    toggle_h: float
    slider_h: float
    slider_track: float
    knob_size: float
    scroll_w: float
    scroll_min: float
    item_h: float
    menu_item_h: float
    tab_h: float
    win_title_h: float
    app_title_h: float
    menubar_h: float
    statusbar_h: float
    focus_w: float
    focus_gap: float
    sep_w: float
    grip: float
    indent: float
    plot_w: float
    spinner: float
    caret_w: float
    win_min_w: float
    win_min_h: float
    pop_gap: float
    menu_gap: float
    tip_pad_x: float
    tip_pad_y: float
    tip_x: float
    tip_y: float
    tip_radius: float
    shadow_x: float
    shadow_y: float
    align: float
    heading_size: float
    small_size: float
    ease: float
    hover_ms: float
    press_ms: float
    popup_ms: float
    collapse_ms: float
    toast_fade_ms: float
    font: Optional[Font]
    font_heading: Optional[Font]
    font_mono: Optional[Font]
    font_small: Optional[Font]
    skin_button: Any
    skin_panel: Any
    skin_input: Any
    skin_checkbox: Any
    skin_radio: Any
    skin_toggle: Any
    skin_slider: Any
    skin_slider_fill: Any
    skin_scrollbar: Any
    skin_tab: Any
    skin_titlebar: Any
    skin_tooltip: Any
    skin_menu: Any
    skin_popup: Any
    def __init__(self, ui: Optional[Ui], own: Any = None) -> None: ...
    @property
    def icon(self) -> Icons: ...
    @property
    def icon_tint(self) -> int: ...
    @icon_tint.setter
    def icon_tint(self, value: int) -> None: ...
    def dark(self) -> None: ...
    def light(self) -> None: ...
    @_Either
    def make(self, accent: int, dark: bool = True, radius: float = 10) -> Theme: ...
    @_Either
    def preset(self, name: Union[int, str]) -> Theme: ...
    def copy(self) -> Theme: ...
    def as_dict(self) -> Dict[str, float]: ...
    def update(self, **kw: Any) -> None: ...
    def __setattr__(self, k: str, v: Any) -> None: ...

class Window:
    def __init__(self, x: float = 40, y: float = 40, w: float = 300, h: float = 0, open: bool = True) -> None: ...
    x: float
    y: float
    w: float
    h: float
    open: bool

class Flag:
    def __init__(self, value: bool = False) -> None: ...
    value: bool
    def __bool__(self) -> bool: ...
    def toggle(self) -> None: ...

class Split:
    vertical: bool
    def __init__(self, frac: float = 0.5, vertical: bool = False) -> None: ...
    frac: float

class Item:
    changed: bool
    x: float
    y: float
    w: float
    h: float
    mx: float
    my: float
    dx: float
    dy: float
    drag_x: float
    drag_y: float
    hovered: bool
    pressed: bool
    held: bool
    released: bool
    clicked: bool
    double_clicked: bool
    right_clicked: bool
    focused: bool
    key: int
    def __init__(self, s: Any, changed: Any) -> None: ...
    def __bool__(self) -> bool: ...

def ease(kind: Union[int, str], t: float) -> float: ...

class A11yNode:
    index: int
    role: int
    parent: int
    states: int
    label: str
    value: str
    id: int
    caret: int
    x: float
    y: float
    w: float
    h: float
    num: float
    min: float
    max: float
    def __init__(self, s: Any, index: int) -> None: ...
    @property
    def role_name(self) -> str: ...
    @property
    def rect(self) -> Tuple[float, float, float, float]: ...
    @property
    def focused(self) -> bool: ...
    @property
    def checked(self) -> bool: ...
    @property
    def disabled(self) -> bool: ...
    @property
    def expanded(self) -> bool: ...
    @property
    def selected(self) -> bool: ...

class _Style:
    def __init__(self, ui: Ui, n: int) -> None: ...
    def __enter__(self) -> _Style: ...
    def __exit__(self, *a: Any) -> bool: ...

class Shown:
    shown: bool
    def __init__(self, shown: Any, end: Callable[[], None], always: bool = True) -> None: ...
    def __bool__(self) -> bool: ...
    def __enter__(self) -> bool: ...
    def __exit__(self, *a: Any) -> bool: ...

class Table:
    shown: bool
    def __bool__(self) -> bool: ...
    def __exit__(self, *a: Any) -> bool: ...
    def __init__(self, ui: Ui, shown: Any) -> None: ...
    def __enter__(self) -> Table: ...
    def column(self, name: str, width: float = 0) -> None: ...
    def sort(self, col: int = 0, desc: bool = False) -> Sort: ...
    def row(self) -> None: ...
    def next(self) -> None: ...

class Panes:
    shown: bool
    def __bool__(self) -> bool: ...
    def __exit__(self, *a: Any) -> bool: ...
    def __init__(self, ui: Ui, shown: Any) -> None: ...
    def __enter__(self) -> Panes: ...
    def next(self) -> None: ...

class Ui:
    changed: bool
    theme: Theme
    config: Config
    entered: bool
    def __init__(self, g: Goome) -> None: ...
    @property
    def closed(self) -> bool: ...
    def close(self) -> None: ...
    def __enter__(self) -> Ui: ...
    def __exit__(self, *a: Any) -> None: ...
    def __del__(self) -> None: ...
    def feed(self, ev: Event) -> bool: ...
    def begin(self, mon: int = 0) -> Optional[Canvas]: ...
    def end(self) -> None: ...
    def frame(self, mon: int = 0) -> _UiFrame: ...
    def hit(self, x: float, y: float, w: float, h: float) -> None: ...
    @property
    def animating(self) -> bool: ...
    def window(self, title: str, win: Window, flags: int = ...) -> Shown: ...
    def window_end(self) -> None: ...
    def row(self, cols: int) -> None: ...
    def same_line(self) -> None: ...
    def space(self, px: float) -> None: ...
    def separator(self) -> None: ...
    def width(self, w: float) -> None: ...
    def label(self, text: str) -> None: ...
    def heading(self, text: str) -> None: ...
    def wrapped(self, text: str) -> None: ...
    def button(self, label: str) -> bool: ...
    def image_button(self, id: str, bmp: Bitmap, w: float, h: float) -> bool: ...
    def image(self, bmp: Bitmap, w: float, h: float, radius: float = 0) -> None: ...
    def checkbox(self, label: str, value: bool) -> bool: ...
    def toggle(self, label: str, value: bool) -> bool: ...
    def radio(self, label: str, value: int, option: int) -> int: ...
    def slider(self, label: str, value: float, lo: float = 0.0, hi: float = 1.0, fmt: Optional[str] = None) -> float: ...
    def slider_int(self, label: str, value: int, lo: int = 0, hi: int = 100) -> int: ...
    def input(self, label: str, text: str, cap: int = 256) -> str: ...
    def input_ex(self, label: str, text: str, flags: int = 0, hint: Optional[str] = None, cap: int = 256) -> str: ...
    def password(self, label: str, text: str, hint: Optional[str] = None, flags: int = 0, cap: int = 256) -> str: ...
    def combo(self, label: str, sel: int, items: Sequence[str]) -> int: ...
    def selectable(self, label: str, selected: bool = False) -> bool: ...
    def tabs(self, id: str, names: Sequence[str], sel: int) -> int: ...
    def collapsing(self, label: str, open: Optional[Flag] = None) -> bool: ...
    def progress(self, frac: float, text: Optional[str] = None) -> None: ...
    def color(self, label: str, argb: int) -> int: ...
    def tooltip(self, text: str) -> None: ...
    @property
    def hovered(self) -> bool: ...
    def scroll_begin(self, id: str, h: float = 0) -> Shown: ...
    def scroll_end(self) -> None: ...
    def push_id(self, id: Union[str, bytes, int]) -> None: ...
    def pop_id(self) -> None: ...
    def id(self, id: Union[str, bytes, int]) -> Shown: ...
    def app(self, title: Optional[str] = None, flags: int = 0) -> Shown: ...
    def app_end(self) -> None: ...
    def menubar(self) -> Shown: ...
    def menubar_end(self) -> None: ...
    def menu(self, label: str) -> Shown: ...
    def menu_end(self) -> None: ...
    def menu_item(self, label: str, shortcut: Optional[str] = None, checked: Optional[Flag] = None) -> bool: ...
    def menu_separator(self) -> None: ...
    def context(self, id: str) -> Shown: ...
    def context_end(self) -> None: ...
    def popup_open(self, id: str) -> None: ...
    def popup(self, id: str) -> Shown: ...
    def popup_end(self) -> None: ...
    def popup_close(self) -> None: ...
    def modal(self, title: str, open: Optional[Flag] = None) -> Shown: ...
    def modal_end(self) -> None: ...
    def toast(self, text: str, ms: int = 2500) -> None: ...
    def statusbar(self, text: str) -> None: ...
    @property
    def focused(self) -> bool: ...
    def set_focus(self) -> None: ...
    @property
    def wants(self) -> int: ...
    @property
    def wants_mouse(self) -> bool: ...
    @property
    def wants_keyboard(self) -> bool: ...
    @property
    def auto_grab(self) -> int: ...
    @auto_grab.setter
    def auto_grab(self, value: int) -> None: ...
    def text_edit(self, id: str, text: Optional[str], h: float = 0, flags: int = 0, cap: Optional[int] = None) -> str: ...
    def table(self, id: str, cols: int, h: float = 0, flags: int = 0) -> Table: ...
    def table_column(self, name: str, width: float = 0) -> None: ...
    def table_sort(self, col: int = 0, desc: bool = False) -> Sort: ...
    def table_row(self) -> None: ...
    def table_next(self) -> None: ...
    def table_end(self) -> None: ...
    def tree(self, label: str, open: Optional[Flag] = None) -> Shown: ...
    def tree_end(self) -> None: ...
    def list_clip(self, count: int, row_h: float = 0) -> range: ...
    def drag_float(self, label: str, value: float, speed: float = 1.0, lo: float = 0.0, hi: float = 0.0, fmt: Optional[str] = None) -> float: ...
    def drag_int(self, label: str, value: int, speed: float = 1.0, lo: int = 0, hi: int = 0) -> int: ...
    def number(self, label: str, value: float, step: float = 1.0, fmt: Optional[str] = None) -> float: ...
    def plot_lines(self, label: str, values: Sequence[float], lo: Optional[float] = None, hi: Optional[float] = None, h: float = 60) -> None: ...
    def plot_bars(self, label: str, values: Sequence[float], lo: Optional[float] = None, hi: Optional[float] = None, h: float = 60) -> None: ...
    def split(self, id: str, pane: Optional[Split] = None, vertical: Optional[bool] = None) -> Panes: ...
    def split_next(self) -> None: ...
    def split_end(self) -> None: ...
    def drag_source(self, type: str, data: Union[str, bytes]) -> bool: ...
    def drop_target(self, type: str, cap: int = 4096) -> Optional[bytes]: ...
    def spinner(self, size: float = 16) -> None: ...
    def link(self, text: str) -> bool: ...
    def badge(self, text: str, argb: Optional[int] = None) -> None: ...
    def pos(self, x: float, y: float) -> None: ...
    def size(self, w: float = 0, h: float = 0) -> None: ...
    def push_color(self, what: Union[int, str], argb: int) -> None: ...
    def push_num(self, what: Union[int, str], v: Union[float, str]) -> None: ...
    def push_radii(self, r: Union[float, Sequence[float], Radii]) -> None: ...
    def push_font(self, font: Optional[Font]) -> None: ...
    def push_skin(self, kind: Union[int, str], skin: Optional[Union[Skin, Sequence[Any]]]) -> None: ...
    def push_icon(self, icon: Union[int, str], bmp: Optional[Bitmap]) -> None: ...
    def push_theme(self, theme: Theme) -> None: ...
    def pop(self, n: int = 1) -> None: ...
    def style(self, theme: Optional[Theme] = None, **kw: Any) -> _Style: ...
    def scale(self, s: float) -> None: ...
    def anim(self, id: str, target: float, ms: float = 200, ease: Union[int, str] = ...) -> float: ...
    def anim_color(self, id: str, target: int, ms: float = 200, ease: Union[int, str] = ...) -> int: ...
    def a11y(self, on: bool = True) -> None: ...
    def a11y_role(self, role: Union[int, str], label: Optional[str] = None) -> None: ...
    def a11y_value(self, value: str) -> None: ...
    def a11y_tree(self) -> List[A11yNode]: ...
    def a11y_action(self, action: str, node: Union[A11yNode, int], text: Optional[str] = None) -> None: ...
    def custom(self, id: str, w: float = 0, h: float = 0, flags: int = 0) -> Item: ...
    @property
    def canvas(self) -> Optional[Canvas]: ...
    def store(self, id: str, n: int) -> memoryview: ...

class Cursors:
    def __init__(self, cfg: Config) -> None: ...
    def __len__(self) -> int: ...
    def __getitem__(self, what: Union[int, str]) -> int: ...
    def __setitem__(self, what: Union[int, str], shape: Union[int, str]) -> None: ...
    def __iter__(self) -> Iterator[int]: ...

class Config:
    tip_delay_ms: int
    dbl_click_ms: int
    dbl_click_px: int
    drag_px: int
    repeat_delay_ms: int
    repeat_ms: int
    blink_ms: int
    menu_delay_ms: int
    toast_ms: int
    raise_on_click: bool
    esc_closes: bool
    tab_nav: bool
    focus_on_mouse: bool
    scroll_lines: float
    def __init__(self, ui: Ui) -> None: ...
    @property
    def cursor(self) -> Cursors: ...
    def keys(self, action: Union[int, str]) -> List[Tuple[int, int]]: ...
    def bind(self, action: Union[int, str], combos: Union[str, bytes, Sequence[str]]) -> None: ...
    def reset(self) -> None: ...
    @property
    def ease(self) -> Optional[Callable[[float], float]]: ...
    @ease.setter
    def ease(self, value: Optional[Callable[[float], float]]) -> None: ...
    @property
    def mask(self) -> str: ...
    @mask.setter
    def mask(self, value: str) -> None: ...
    def __setattr__(self, k: str, v: Any) -> None: ...

class _UiFrame:
    def __init__(self, ui: Ui, mon: int) -> None: ...
    c: Optional[Canvas]
    def __enter__(self) -> Optional[Canvas]: ...
    def __exit__(self, et: Optional[Type[BaseException]], ev: Optional[BaseException], tb: Optional[TracebackType]) -> bool: ...
