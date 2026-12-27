"""The real men inside the drawn ball. The photograph was taken through the ball's round hatch, so it belongs there.
Only crop, warmth and the dark at the rim are ours; the men are as they were.   python inball.py <photo.jpg> <ball render.png> out.png"""
import sys
import numpy as np
from PIL import Image, ImageFilter
ph = Image.open(sys.argv[1]).convert('L'); assert ph.size == (1110, 1801), ph.size
base = Image.open(sys.argv[2]).convert('RGB').resize((1920, 1080), Image.LANCZOS); B = np.asarray(base).astype(float) / 255
CX, CY, R = 577, 534, 446                                             # the opening, measured on the render at 1920 wide (real/ball.py --empty)
side = 860; x0, y0 = 22, 572                                          # both heads, whole
c = ph.crop((x0, y0, x0 + side, y0 + side)).filter(ImageFilter.GaussianBlur(.7)).resize((2 * R, 2 * R), Image.LANCZOS); a = np.asarray(c).astype(float) / 255
lo, hi = np.percentile(a, 2), np.percentile(a, 97.5); a = np.clip((a - lo) / (hi - lo), 0, 1) ** .74
yy, xx = np.mgrid[-R:R, -R:R]; q = np.hypot(xx, yy) / R
ink, mid, light = np.array([.050, .024, .012]), np.array([.78, .52, .28]), np.array([1.0, .95, .83])          # lamplight: brown in the dark, cream in the light
w = np.where(a[..., None] < .5, ink + (mid - ink) * (a[..., None] * 2), mid + (light - mid) * (a[..., None] * 2 - 1))
w *= (1 - .80 * np.clip((q - .74) / .26, 0, 1) ** 1.5)[..., None]
m = np.clip((1 - q) * R / 3, 0, 1)[..., None]; o = B.copy(); s = np.s_[CY - R:CY + R, CX - R:CX + R]; o[s] = o[s] * (1 - m) + w * m
g = np.asarray(Image.fromarray((np.clip(o, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(26))).astype(float) / 255; o = 1 - (1 - o) * (1 - .16 * g * np.array([1, .72, .42]))      # the light spills a little
Image.fromarray((np.clip(o, 0, 1) * 255).astype('uint8')).save(sys.argv[3])
