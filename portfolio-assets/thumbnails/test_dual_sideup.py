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
PHONE_BORDER = 10
SCREEN_W = PHONE_W - PHONE_BORDER * 2
SCREEN_H = PHONE_H - PHONE_BORDER * 2
SCREEN_RADIUS = PHONE_RADIUS - 6

FONT_SANS = "/usr/share/fonts/noto/NotoSans-Regular.ttf"
font_url = ImageFont.truetype(FONT_SANS, 11)

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip("#")
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def create_canvas(w, h, center_color, corner_color, glow_color=None, glow_intensity=0.18, glow_radius=520):
    base = Image.new("RGBA", (w, h))
    cx, cy = w / 2.0, h / 2.0
    max_dist = math.sqrt(cx**2 + cy**2)
    c_r, c_g, c_b = hex_to_rgb(center_color)
    k_r, k_g, k_b = hex_to_rgb(corner_color)
    g_r, g_g, g_b = hex_to_rgb(glow_color) if glow_color else (c_r, c_g, c_b)
    
    pixels = []
    for y in range(h):
        for x in range(w):
            dx, dy = x - cx, y - cy
            dist = math.sqrt(dx*dx + dy*dy)
            t = min(1.0, dist / max_dist)
            t_smooth = t * t * (3.0 - 2.0 * t)
            r = int(c_r + (k_r - c_r) * t_smooth)
            g = int(c_g + (k_g - c_g) * t_smooth)
            b = int(c_b + (k_b - c_b) * t_smooth)
            glow_t = max(0.0, 1.0 - (dist / glow_radius))
            glow_factor = (glow_t ** 2.0) * glow_intensity
            if glow_factor > 0:
                r = min(255, int(r + (g_r - r) * glow_factor + g_r * glow_factor * 0.45))
                g = min(255, int(g + (g_g - g) * glow_factor + g_g * glow_factor * 0.45))
                b = min(255, int(b + (g_b - b) * glow_factor + g_b * glow_factor * 0.45))
            pixels.append((r, g, b, 255))
    base.putdata(pixels)
    return base

def draw_blueprint_grid(img, grid_size=40, line_color=(56, 189, 248, 20)):
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = img.size
    for x in range(0, w, grid_size):
        draw.line([(x, 0), (x, h)], fill=line_color, width=1)
    for y in range(0, h, grid_size):
        draw.line([(0, y), (w, y)], fill=line_color, width=1)
    img.alpha_composite(overlay)

def create_window_mockup(content_img, url_text):
    window = Image.new("RGBA", (DESK_W, DESK_H), (0, 0, 0, 0))
    title_bar = Image.new("RGBA", (DESK_W, TITLE_H), (24, 24, 27, 255))
    tb_draw = ImageDraw.Draw(title_bar)
    tb_draw.line([(0, TITLE_H - 1), (DESK_W, TITLE_H - 1)], fill=(39, 39, 42, 255), width=1)
    
    # macOS dots
    dot_y = TITLE_H // 2
    for x, col in [(20, (255, 95, 86)), (36, (255, 189, 46)), (52, (39, 201, 63))]:
        tb_draw.ellipse([x - 5, dot_y - 5, x + 5, dot_y + 5], fill=col)
        tb_draw.ellipse([x - 5, dot_y - 5, x + 5, dot_y + 5], outline=(0, 0, 0, 50), width=1)
        
    # Pill
    pill_w = 260
    pill_h = 22
    pill_x0 = (DESK_W - pill_w) // 2
    pill_y0 = (TITLE_H - pill_h) // 2
    tb_draw.rounded_rectangle([pill_x0, pill_y0, pill_x0 + pill_w, pill_y0 + pill_h], radius=6, fill=(16, 16, 19, 240), outline=(255, 255, 255, 22), width=1)
    
    # URL text
    bbox = font_url.getbbox(url_text)
    tw = bbox[2] - bbox[0]
    tb_draw.text((pill_x0 + (pill_w - tw) // 2, pill_y0 + 3), url_text, fill=(138, 143, 152), font=font_url)
    
    window.paste(title_bar, (0, 0))
    content_resized = content_img.resize((DESK_W, DESK_H - TITLE_H), Image.Resampling.LANCZOS)
    window.paste(content_resized, (0, TITLE_H))
    
    mask = Image.new("L", (DESK_W, DESK_H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, DESK_W, DESK_H], radius=DESK_RADIUS, fill=255)
    rounded_window = Image.new("RGBA", (DESK_W, DESK_H), (0, 0, 0, 0))
    rounded_window.paste(window, (0, 0), mask=mask)
    
    # 1px border
    ImageDraw.Draw(rounded_window).rounded_rectangle([0, 0, DESK_W - 1, DESK_H - 1], radius=DESK_RADIUS, outline=(255, 255, 255, 30), width=1)
    return rounded_window

def build_phone_mockup(screen_img):
    phone = Image.new("RGBA", (PHONE_W, PHONE_H), (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(phone)
    pdraw.rounded_rectangle([0, 0, PHONE_W - 1, PHONE_H - 1], radius=PHONE_RADIUS, fill=(24, 26, 32, 255), outline=(70, 76, 92, 255), width=2)
    pdraw.rounded_rectangle([2, 2, PHONE_W - 3, PHONE_H - 3], radius=PHONE_RADIUS - 2, outline=(15, 17, 23, 255), width=PHONE_BORDER - 2)
    
    sw, sh = screen_img.size
    target_ratio = SCREEN_W / float(SCREEN_H)
    cur_ratio = sw / float(sh)
    if cur_ratio < target_ratio:
        crop_h = int(sw / target_ratio)
        sc = screen_img.crop((0, 0, sw, min(sh, crop_h)))
    else:
        crop_w = int(sh * target_ratio)
        sc = screen_img.crop((0, 0, min(sw, crop_w), sh))
    sc_resized = sc.resize((SCREEN_W, SCREEN_H), Image.Resampling.LANCZOS)
    
    smask = Image.new("L", (SCREEN_W, SCREEN_H), 0)
    ImageDraw.Draw(smask).rounded_rectangle([0, 0, SCREEN_W, SCREEN_H], radius=SCREEN_RADIUS, fill=255)
    screen_layer = Image.new("RGBA", (SCREEN_W, SCREEN_H), (0, 0, 0, 0))
    screen_layer.paste(sc_resized, (0, 0), mask=smask)
    phone.paste(screen_layer, (PHONE_BORDER, PHONE_BORDER), mask=smask)
    
    # Dynamic Island
    pill_w, pill_h = 66, 16
    pill_x = (PHONE_W - pill_w) // 2
    pill_y = PHONE_BORDER + 7
    pdraw.rounded_rectangle([pill_x, pill_y, pill_x + pill_w, pill_y + pill_h], radius=8, fill=(10, 10, 14, 255))
    pdraw.ellipse([pill_x + pill_w - 14, pill_y + 3, pill_x + pill_w - 4, pill_y + 13], fill=(20, 25, 38, 255))
    
    # Home bar
    bar_w, bar_h = 80, 4
    bar_x = (PHONE_W - bar_w) // 2
    bar_y = PHONE_H - PHONE_BORDER - 7
    pdraw.rounded_rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], radius=2, fill=(255, 255, 255, 180))
    return phone

def build_shadow(w, h, radius, pad=60):
    sw, sh = w + pad * 2, h + pad * 2
    ambient = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    ImageDraw.Draw(ambient).rounded_rectangle([pad, pad + 18, pad + w, pad + h + 18], radius=radius, fill=(0, 0, 0, 170))
    ambient = ambient.filter(ImageFilter.GaussianBlur(28))
    return ambient, pad

print("Testing SideUp dual mockup...")
canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#14213d", corner_color="#0b1329", glow_color="#0ea5e9", glow_intensity=0.18, glow_radius=520)
draw_blueprint_grid(canvas, grid_size=40, line_color=(56, 189, 248, 20))

# 1. Desktop Window
desk_src = Image.open("/tmp/ultra-framer/public/project-prints/sideup-v2/admin-web/01-home.png")
desk_crop = desk_src.crop((0, 0, 1630, 858))
desk_win = create_window_mockup(desk_crop, "app.sideup.com/dashboard")
desk_shadow, d_pad = build_shadow(DESK_W, DESK_H, DESK_RADIUS, pad=60)
canvas.alpha_composite(desk_shadow, (DESK_X - d_pad, DESK_Y - d_pad))
canvas.alpha_composite(desk_win, (DESK_X, DESK_Y))

# 2. Phone Mockup
phone_src = Image.open("portfolio-assets/project-prints/sideup/customer-front/01-home.png").convert("RGBA")
# Crop white card in center
phone_crop = phone_src.crop((472, 0, 1412, 1362))
phone_mockup = build_phone_mockup(phone_crop)
phone_shadow, p_pad = build_shadow(PHONE_W, PHONE_H, PHONE_RADIUS, pad=50)
canvas.alpha_composite(phone_shadow, (PHONE_X - p_pad, PHONE_Y - p_pad))
canvas.alpha_composite(phone_mockup, (PHONE_X, PHONE_Y))

# Corner accents
cdraw = ImageDraw.Draw(canvas)
size = 7
for x, y in [(36, 36), (CANVAS_W - 36, 36), (36, CANVAS_H - 36), (CANVAS_W - 36, CANVAS_H - 36)]:
    cdraw.line([(x - size, y), (x + size, y)], fill=(56, 189, 248, 80), width=1)
    cdraw.line([(x, y - size), (x, y + size)], fill=(56, 189, 248, 80), width=1)

canvas.convert("RGB").save("portfolio-assets/test-dual-sideup.png", "PNG", quality=95)
print("Saved portfolio-assets/test-dual-sideup.png!")
