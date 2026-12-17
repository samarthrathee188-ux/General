"""pick-rect: drag a rectangle on a page image, get a ready `[gfx: doc | ...]` line.

Two halves. normalise_rect() and format_directive() are pure and unit-tested.
run_picker() is a thin tkinter shell that only captures the drag and calls them;
it has no automated test (needs a display) and was not run when it was written.
"""

from __future__ import annotations

from .graphics import MIN_RECT, GraphicError, parse_highlight


def normalise_rect(a: tuple[float, float], b: tuple[float, float],
                   img_w: int, img_h: int) -> tuple[float, float, float, float]:
    """Two drag corners in image pixels (any direction, may overshoot the image)
    -> (x, y, w, h) each 0..1, rounded to 4 places. Rounding is applied to the
    corners, not to w and h, so x+w can never round past 1."""
    x0, x1 = sorted((min(max(a[0], 0), img_w), min(max(b[0], 0), img_w)))
    y0, y1 = sorted((min(max(a[1], 0), img_h), min(max(b[1], 0), img_h)))
    nx0, nx1 = round(x0 / img_w, 4), round(x1 / img_w, 4)
    ny0, ny1 = round(y0 / img_h, 4), round(y1 / img_h, 4)
    w, h = round(nx1 - nx0, 4), round(ny1 - ny0, 4)
    if not (w > MIN_RECT and h > MIN_RECT):
        raise GraphicError(
            f"that drag is too small to highlight (must be wider and taller than "
            f"{MIN_RECT} of the page); drag a larger area")
    return nx0, ny0, w, h


def format_directive(src: str, rect: tuple[float, float, float, float],
                     label: str | None = None) -> str:
    src = src.replace("\\", "/")
    if "|" in src or "]" in src:
        raise GraphicError(f"src {src!r} contains '|' or ']', which the script cannot hold")
    if label and ("|" in label or "]" in label):
        raise GraphicError(f"label {label!r} contains '|' or ']', which the script cannot hold")
    hl = ",".join(f"{v:g}" for v in rect)
    parse_highlight(hl)   # the picker may never print what `check` would refuse
    parts = ["gfx: doc", f"src={src}", f"highlight={hl}"]
    if label:
        parts.append(f"label={label}")
    return "[" + " | ".join(parts) + "]"


def run_picker(path: str, label: str | None = None) -> int:
    """Open the image; drag to select; the directive prints and is copied to the
    clipboard. Drag again to redo. Close the window or press Esc when done."""
    import tkinter as tk
    from PIL import Image, ImageTk

    img = Image.open(path).convert("RGB")
    root = tk.Tk()
    root.title("pick-rect: drag over the line to highlight. Esc closes.")
    fit = min(root.winfo_screenwidth() * 0.9 / img.width,
              root.winfo_screenheight() * 0.85 / img.height, 1.0)
    shown = img.resize((round(img.width * fit), round(img.height * fit)))
    photo = ImageTk.PhotoImage(shown)
    cv = tk.Canvas(root, width=shown.width, height=shown.height, cursor="crosshair")
    cv.pack()
    cv.create_image(0, 0, anchor="nw", image=photo)
    st: dict = {"p0": None, "box": None}

    def down(e):
        st["p0"] = (e.x, e.y)

    def move(e):
        if st["box"]:
            cv.delete(st["box"])
        st["box"] = cv.create_rectangle(*st["p0"], e.x, e.y, outline="#D81E28", width=2)

    def up(e):
        try:
            rect = normalise_rect((st["p0"][0] / fit, st["p0"][1] / fit),
                                  (e.x / fit, e.y / fit), img.width, img.height)
            line = format_directive(path, rect, label)
        except GraphicError as err:
            print(f"  ! {err}")
            return
        print(line)
        root.clipboard_clear()
        root.clipboard_append(line)

    cv.bind("<ButtonPress-1>", down)
    cv.bind("<B1-Motion>", move)
    cv.bind("<ButtonRelease-1>", up)
    root.bind("<Escape>", lambda e: root.destroy())
    root.mainloop()
    return 0
