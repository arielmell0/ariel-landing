import os
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PETS_DIR = os.path.join(os.path.dirname(BASE_DIR), "pets")

FONT_MONO = "/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Regular.ttf"
FONT_SANS = "/usr/share/fonts/noto/NotoSans-Regular.ttf"

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

font_hud = get_font(FONT_MONO, 11)
font_title = get_font(FONT_MONO, 13)

def create_blueprint_card(w=480, h=360, glow_color=(56, 189, 248), glow_radius=180, glow_intensity=0.25):
    img = Image.new("RGBA", (w, h), (12, 14, 21, 255))
    cx, cy = w / 2.0, h / 2.0
    
    # Subtle radial glow in center
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for r in range(glow_radius, 0, -4):
        alpha = int(glow_intensity * 255 * (1.0 - (r / glow_radius)) ** 2)
        glow_draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(glow_color[0], glow_color[1], glow_color[2], alpha))
    img = Image.alpha_composite(img, glow)
    
    # Blueprint grid lines
    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    grid_draw = ImageDraw.Draw(grid)
    grid_size = 30
    for x in range(0, w, grid_size):
        grid_draw.line([(x, 0), (x, h)], fill=(56, 189, 248, 12), width=1)
    for y in range(0, h, grid_size):
        grid_draw.line([(0, y), (w, y)], fill=(56, 189, 248, 12), width=1)
        
    # Subtle inner border and corner ticks
    margin = 12
    grid_draw.rectangle([margin, margin, w - margin, h - margin], outline=(31, 36, 56, 180), width=1)
    
    # Corner crosshairs (+)
    tick_len = 6
    for px, py in [(margin, margin), (w - margin, margin), (margin, h - margin), (w - margin, h - margin)]:
        grid_draw.line([(px - tick_len, py), (px + tick_len, py)], fill=(56, 189, 248, 120), width=1)
        grid_draw.line([(px, py - tick_len), (px, py + tick_len)], fill=(56, 189, 248, 120), width=1)
        
    img = Image.alpha_composite(img, grid)
    return img

def remove_white_bg(img, threshold=245, feather=3):
    img = img.convert("RGBA")
    r, g, b, a = img.split()
    
    # Compute brightness
    gray = img.convert("L")
    mask = gray.point(lambda p: 0 if p >= threshold else 255)
    
    if feather > 0:
        mask = mask.filter(ImageFilter.GaussianBlur(feather))
        
    img.putalpha(mask)
    return img

print("Setup helper ready")
