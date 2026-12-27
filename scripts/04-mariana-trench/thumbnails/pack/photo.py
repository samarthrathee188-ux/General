"""The real photograph, cropped to 16:9. Nothing in it is changed but size, crop, contrast and the dark on the left where the words go.
python photo.py <Bathyscaphe_Trieste_Piccard-Walsh.jpg> out.png"""
import sys
import numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert('L'); assert im.size == (1110, 1801), im.size
W, H = 1920, 1080; y0, y1, x1 = 648, 1452, 1066; k = H / (y1 - y0)
c = im.crop((0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(.7)).resize((round(x1 * k), H), Image.LANCZOS)      # the blur takes the printing dots out, nothing else
a = np.asarray(c).astype(float) / 255; lo, hi = np.percentile(a, 1.5), np.percentile(a, 99); a = np.clip((a - lo) / (hi - lo), 0, 1); a = np.power(a, .80) * .96 + .02                                         # lifts the shadows, so the eyes can be seen on a phone
out = np.zeros((H, W)); x = W - c.width; out[:, x:] = a
u = np.clip((np.arange(W) - x - 10) / 330, 0, 1); out *= (u * u * (3 - 2 * u))[None]; yy, xx = np.mgrid[0:H, 0:W]; out *= 1 - .62 * np.clip(np.hypot((xx - 1130) / 1100, (yy - 470) / 760) - .55, 0, 1)
t = np.array([1.0, .985, .955]); Image.fromarray((np.clip(out[..., None] * t, 0, 1) * 255).astype('uint8')).save(sys.argv[2])
