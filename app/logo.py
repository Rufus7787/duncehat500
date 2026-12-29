"""
logo.py - the duncehat500 logo, drawn from the SVG files in assets/ (so it's sharp at every size, without a font).

    draw(painter, "logo", x, y, width)    paint it: x, y = where the letters stand (left, baseline)
    pixmap("logo_solid", height)          a picture for a QLabel
    icon()                                the window / taskbar icon, a simpler drawing for the small sizes
"""
import os
import sys

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QGuiApplication, QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
LEFT, BASELINE = 5, 180                     # where the first letter starts inside logo.svg / logo_solid.svg
_loaded = {}                                # name -> QSvgRenderer: every file is read once


def _svg(name):
    if name not in _loaded:
        _loaded[name] = QSvgRenderer(os.path.join(ASSETS, name + ".svg"))
    return _loaded[name]


def draw(p, name, x, y, width):
    r = _svg(name)
    size = r.defaultSize()
    k = width / size.width()                # one scale for both directions, or the logo gets squashed
    r.render(p, QRectF(x - LEFT * k, y - BASELINE * k, width, size.height() * k))


def pixmap(name, height):
    r = _svg(name)
    size = r.defaultSize()
    screen = QGuiApplication.primaryScreen()
    dpr = screen.devicePixelRatio() if screen else 1.0          # Windows at 125 / 150 %: more real pixels
    w = round(size.width() * height / size.height())
    pm = QPixmap(round(w * dpr), round(height * dpr))
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    r.render(p, QRectF(0, 0, pm.width(), pm.height()))
    p.end()
    pm.setDevicePixelRatio(dpr)
    return pm


def icon():
    ic = QIcon()
    for px in (16, 20, 24, 32, 40, 48, 64, 128, 256):
        pm = QPixmap(px, px)
        pm.fill(Qt.transparent)
        p = QPainter(pm)
        p.setRenderHint(QPainter.Antialiasing)
        _svg("icon" if px >= 48 else "icon_small").render(p, QRectF(0, 0, px, px))
        p.end()
        ic.addPixmap(pm)
    return ic


def own_taskbar_button():
    """Windows groups every Python program under Python's own icon, unless the program has its own id."""
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Rufus7787.duncehat500")
        except Exception:                   # only the taskbar picture: never a reason not to start
            pass
