# Draws the app icon at 1024x1024 (no transparency, as Apple requires) and the splash logos.
from PIL import Image, ImageDraw
S = 4  # draw big, then shrink for smooth edges
BG, WHITE, SOFT = (31, 92, 122), (255, 255, 255), (150, 196, 216)

def draw_mark(d, k, ox=0, oy=0):
    # k = pixels per unit on the 512-unit design grid
    def r(x0, y0, x1, y1): return [ox + x0 * k, oy + y0 * k, ox + x1 * k, oy + y1 * k]
    for i, y in enumerate((133, 224, 315)):
        d.rounded_rectangle(r(135, y, 197, y + 62), radius=12 * k, outline=WHITE, width=round(10 * k))
        d.rounded_rectangle(r(229, y + 21, 380, y + 41), radius=10 * k, fill=SOFT if i == 0 else WHITE)
    d.line([ox + 147 * k, oy + 164 * k, ox + 160 * k, oy + 180 * k, ox + 186 * k, oy + 145 * k],
           fill=WHITE, width=round(10 * k), joint="curve")

icon = Image.new("RGB", (1024 * S, 1024 * S), BG)
draw_mark(ImageDraw.Draw(icon), 2 * S)
icon.resize((1024, 1024), Image.LANCZOS).save("assets/icon.png")

for name, bg in (("splash.png", (243, 245, 247)), ("splash-dark.png", (20, 24, 28))):
    sp = Image.new("RGB", (2732 * 2, 2732 * 2), bg)
    d = ImageDraw.Draw(sp)
    side = 600 * 2
    o = (2732 * 2 - side) // 2
    d.rounded_rectangle([o, o, o + side, o + side], radius=side * 0.22, fill=BG)
    draw_mark(d, side / 512, o, o)
    sp.resize((2732, 2732), Image.LANCZOS).save("assets/" + name)
print("assets/icon.png, splash.png, splash-dark.png")
