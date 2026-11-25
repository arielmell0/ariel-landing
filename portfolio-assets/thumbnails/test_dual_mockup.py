import os
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

CANVAS_W = 1200
CANVAS_H = 750

# Desktop window specs
DESK_W = 860
DESK_H = 530
DESK_X = 280
DESK_Y = (CANVAS_H - DESK_H) // 2
DESK_RADIUS = 12
TITLE_H = 34

# Mobile phone specs
PHONE_W = 260
PHONE_H = 530
PHONE_X = 55
PHONE_Y = (CANVAS_H - PHONE_H) // 2
PHONE_RADIUS = 36
PHONE_BORDER = 10  # Bezel thickness
SCREEN_W = PHONE_W - PHONE_BORDER * 2
SCREEN_H = PHONE_H - PHONE_BORDER * 2
SCREEN_RADIUS = PHONE_RADIUS - 6

FONT_MONO = "/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Regular.ttf"
FONT_SANS = "/usr/share/fonts/noto/NotoSans-Regular.ttf"

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

font_url = get_font(FONT_SANS, 11)

def build_phone_mockup(screen_img):
    phone = Image.new("RGBA", (PHONE_W, PHONE_H), (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(phone)
    
    # Outer chassis body: Dark titanium sleek frame
    pdraw.rounded_rectangle([0, 0, PHONE_W - 1, PHONE_H - 1], radius=PHONE_RADIUS, fill=(24, 26, 32, 255), outline=(60, 66, 82, 255), width=2)
    
    # Inner bezel border
    pdraw.rounded_rectangle([2, 2, PHONE_W - 3, PHONE_H - 3], radius=PHONE_RADIUS - 2, outline=(15, 17, 23, 255), width= PHONE_BORDER - 2)
    
    # Resize screen_img to fit screen dimensions
    # Crop to ratio SCREEN_W / SCREEN_H
    sw, sh = screen_img.size
    target_ratio = SCREEN_W / float(SCREEN_H)
    
    # If source is taller than target_ratio, crop top portion
    cur_ratio = sw / float(sh)
    if cur_ratio < target_ratio:
        # Source is taller, take top
        crop_h = int(sw / target_ratio)
        sc = screen_img.crop((0, 0, sw, min(sh, crop_h)))
    else:
        crop_w = int(sh * target_ratio)
        sc = screen_img.crop((0, 0, min(sw, crop_w), sh))
        
    sc_resized = sc.resize((SCREEN_W, SCREEN_H), Image.Resampling.LANCZOS)
    
    # Rounded mask for screen
    smask = Image.new("L", (SCREEN_W, SCREEN_H), 0)
    smdraw = ImageDraw.Draw(smask)
    smdraw.rounded_rectangle([0, 0, SCREEN_W, SCREEN_H], radius=SCREEN_RADIUS, fill=255)
    
    screen_layer = Image.new("RGBA", (SCREEN_W, SCREEN_H), (0, 0, 0, 0))
    screen_layer.paste(sc_resized, (0, 0), mask=smask)
    
    # Paste screen onto phone
    phone.paste(screen_layer, (PHONE_BORDER, PHONE_BORDER), mask=smask)
    
    # Dynamic Island / Camera Pill atop screen
    pill_w = 68
    pill_h = 16
    pill_x = (PHONE_W - pill_w) // 2
    pill_y = PHONE_BORDER + 7
    pdraw.rounded_rectangle([pill_x, pill_y, pill_x + pill_w, pill_y + pill_h], radius=8, fill=(10, 10, 14, 255))
    # Camera lens reflection
    pdraw.ellipse([pill_x + pill_w - 14, pill_y + 3, pill_x + pill_w - 4, pill_y + 13], fill=(20, 25, 38, 255))
    pdraw.ellipse([pill_x + pill_w - 11, pill_y + 6, pill_x + pill_w - 7, pill_y + 10], fill=(45, 60, 95, 255))
    
    # Bottom home indicator bar
    bar_w = 84
    bar_h = 4
    bar_x = (PHONE_W - bar_w) // 2
    bar_y = PHONE_H - PHONE_BORDER - 8
    pdraw.rounded_rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], radius=2, fill=(255, 255, 255, 180))
    
    # Phone glass reflection highlight (subtle diagonal gleam)
    gleam = Image.new("RGBA", (PHONE_W, PHONE_H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(gleam)
    gdraw.polygon([(PHONE_BORDER + 10, PHONE_BORDER), (PHONE_BORDER + 70, PHONE_BORDER), (PHONE_BORDER, PHONE_BORDER + 140), (PHONE_BORDER, PHONE_BORDER + 80)], fill=(255, 255, 255, 14))
    phone = Image.alpha_composite(phone, gleam)
    
    return phone

print("Phone builder defined successfully")
