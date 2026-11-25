import os
from PIL import Image, ImageOps, ImageFilter

base = "portfolio-assets/setup"

# Test Pichau front
pichau = Image.open(f"{base}/raw-pichau-front.jpg").convert("RGBA")
# Pichau background is clean white: isolate product using floodfill or threshold on background
# Let's inspect edges
w, h = pichau.size
# floodfill from 0,0 to create mask
mask = Image.new("L", (w, h), 255)
# Check luminance
diff = ImageOps.invert(pichau.convert("L"))
# Pichau case is dark black, background is white (255)
# So where L > 248 is pure white background!
alpha = pichau.convert("L").point(lambda p: 0 if p > 245 else 255)
alpha = alpha.filter(ImageFilter.GaussianBlur(1.5))
pichau.putalpha(alpha)
pichau.save(f"{base}/cut-pichau.png")
print("Saved cut-pichau.png")

# Test Philco
philco = Image.open(f"{base}/raw-philco.jpg").convert("RGBA")
alpha_ph = philco.convert("L").point(lambda p: 0 if p > 248 else 255)
alpha_ph = alpha_ph.filter(ImageFilter.GaussianBlur(1.2))
philco.putalpha(alpha_ph)
philco.save(f"{base}/cut-philco.png")
print("Saved cut-philco.png")

