#!/usr/bin/env python3
"""
Project Thumbnail Crafter for Ariel Mello's Portfolio
Generates 4 patternized, high-end 16:10 (1200x750px) mockup thumbnails
following the kc1t.com (Kauã Miguel) design system.
"""

import os
import math
import time
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

CANVAS_W = 1200
CANVAS_H = 750

WIN_W = 1020
WIN_H = 575
WIN_X = (CANVAS_W - WIN_W) // 2  # 90px margin
WIN_Y = (CANVAS_H - WIN_H) // 2  # 87px top margin, 88px bottom margin
RADIUS = 14
TITLE_H = 38
CONTENT_W = WIN_W
CONTENT_H = WIN_H - TITLE_H      # 537px

FONT_PATH_MONO = "/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Regular.ttf"
FONT_PATH_SANS = "/usr/share/fonts/noto/NotoSans-Regular.ttf"

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

font_url = get_font(FONT_PATH_SANS, 11)

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip("#")
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def create_canvas(w, h, center_color, corner_color, glow_color=None, glow_intensity=0.18, glow_radius=520):
    base = Image.new("RGBA", (w, h))
    cx, cy = w / 2.0, h / 2.0
    max_dist = math.sqrt(cx**2 + cy**2)
    
    c_r, c_g, c_b = hex_to_rgb(center_color)
    k_r, k_g, k_b = hex_to_rgb(corner_color)
    
    if glow_color:
        g_r, g_g, g_b = hex_to_rgb(glow_color)
    else:
        g_r, g_g, g_b = c_r, c_g, c_b
        glow_intensity = 0.0

    pixels = []
    for y in range(h):
        for x in range(w):
            dx = x - cx
            dy = y - cy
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
        
    cx, cy = w / 2.0, h / 2.0
    r_ch, g_ch, b_ch, a_ch = overlay.split()
    orig_a = a_ch.tobytes()
    mask_pixels = bytearray(w * h)
    for idx, a in enumerate(orig_a):
        if a == 0:
            mask_pixels[idx] = 0
            continue
        x = idx % w
        y = idx // w
        d = math.sqrt((x-cx)**2 + (y-cy)**2)
        factor = max(0.0, min(1.0, 1.0 - (d / 680.0)))
        mask_pixels[idx] = int(a * factor)
        
    new_a = Image.frombytes("L", (w, h), bytes(mask_pixels))
    overlay.putalpha(new_a)
    img.alpha_composite(overlay)

def draw_corner_accents(draw, color):
    margin_x = 36
    margin_y = 36
    size = 7
    coords = [
        (margin_x, margin_y),
        (CANVAS_W - margin_x, margin_y),
        (margin_x, CANVAS_H - margin_y),
        (CANVAS_W - margin_x, CANVAS_H - margin_y)
    ]
    for x, y in coords:
        draw.line([(x - size, y), (x + size, y)], fill=color, width=1)
        draw.line([(x, y - size), (x, y + size)], fill=color, width=1)

def draw_lock(draw, x, y, color):
    # Lock shackle: 7 wide, 5 tall
    draw.arc([x + 1, y, x + 7, y + 6], start=180, end=0, fill=color, width=1)
    draw.line([(x + 1, y + 3), (x + 1, y + 5)], fill=color, width=1)
    draw.line([(x + 7, y + 3), (x + 7, y + 5)], fill=color, width=1)
    # Lock body: 9 wide, 6 tall
    draw.rounded_rectangle([x, y + 5, x + 8, y + 11], radius=1, fill=color)

def create_window_mockup(content_img, url_text):
    window = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
    
    # 1. Title bar
    title_bar = Image.new("RGBA", (WIN_W, TITLE_H), (24, 24, 27, 255))
    tb_draw = ImageDraw.Draw(title_bar)
    
    # Bottom border line of title bar
    tb_draw.line([(0, TITLE_H - 1), (WIN_W, TITLE_H - 1)], fill=(39, 39, 42, 255), width=1)
    
    # 3 macOS window dots (red, yellow, green)
    dot_y = TITLE_H // 2
    dots = [
        (24, (255, 95, 86)),   # red
        (40, (255, 189, 46)),  # yellow
        (56, (39, 201, 63)),   # green
    ]
    r = 5
    for x, col in dots:
        tb_draw.ellipse([x - r, dot_y - r, x + r, dot_y + r], fill=col)
        tb_draw.ellipse([x - r, dot_y - r, x + r, dot_y + r], outline=(0, 0, 0, 50), width=1)
        
    # Address bar pill
    pill_w = 300
    pill_h = 24
    pill_x0 = (WIN_W - pill_w) // 2
    pill_y0 = (TITLE_H - pill_h) // 2
    tb_draw.rounded_rectangle(
        [pill_x0, pill_y0, pill_x0 + pill_w, pill_y0 + pill_h],
        radius=6,
        fill=(16, 16, 19, 240),
        outline=(255, 255, 255, 22),
        width=1
    )
    
    # Lock icon and URL text centered in pill
    bbox = font_url.getbbox(url_text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    lock_w = 9
    spacing = 6
    total_content_w = lock_w + spacing + tw
    start_x = pill_x0 + (pill_w - total_content_w) // 2
    
    lock_y = pill_y0 + (pill_h - 11) // 2
    draw_lock(tb_draw, start_x, lock_y, (138, 143, 152))
    
    text_x = start_x + lock_w + spacing
    text_y = pill_y0 + (pill_h - th) // 2 - 1
    tb_draw.text((text_x, text_y), url_text, fill=(138, 143, 152), font=font_url)
    
    # Paste title bar and content into window
    window.paste(title_bar, (0, 0))
    window.paste(content_img, (0, TITLE_H))
    
    # Mask window with rounded rectangle (RADIUS)
    mask = Image.new("L", (WIN_W, WIN_H), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([0, 0, WIN_W, WIN_H], radius=RADIUS, fill=255)
    
    rounded_window = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
    rounded_window.paste(window, (0, 0), mask=mask)
    
    # 1px crisp outline around window
    outline_layer = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
    ol_draw = ImageDraw.Draw(outline_layer)
    ol_draw.rounded_rectangle([0, 0, WIN_W - 1, WIN_H - 1], radius=RADIUS, outline=(255, 255, 255, 34), width=1)
    
    final_win = Image.alpha_composite(rounded_window, outline_layer)
    return final_win

def build_drop_shadow(w, h, radius, pad=90):
    sw = w + pad * 2
    sh = h + pad * 2
    
    # Layer 1: Wide ambient shadow
    ambient = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    adraw = ImageDraw.Draw(ambient)
    adraw.rounded_rectangle([pad, pad + 24, pad + w, pad + h + 24], radius=radius, fill=(0, 0, 0, 145))
    ambient = ambient.filter(ImageFilter.GaussianBlur(36))
    
    # Layer 2: Sharp contact shadow
    contact = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    cdraw = ImageDraw.Draw(contact)
    cdraw.rounded_rectangle([pad, pad + 10, pad + w, pad + h + 10], radius=radius, fill=(0, 0, 0, 165))
    contact = contact.filter(ImageFilter.GaussianBlur(15))
    
    shadow = Image.alpha_composite(ambient, contact)
    return shadow, pad

SHADOW_IMG, SHADOW_PAD = build_drop_shadow(WIN_W, WIN_H, RADIUS)

def compose_thumbnail(canvas, content_img, url_text, corner_accent_color):
    sx = WIN_X - SHADOW_PAD
    sy = WIN_Y - SHADOW_PAD
    canvas.alpha_composite(SHADOW_IMG, (sx, sy))
    
    win = create_window_mockup(content_img, url_text)
    canvas.alpha_composite(win, (WIN_X, WIN_Y))
    
    draw = ImageDraw.Draw(canvas)
    draw_corner_accents(draw, corner_accent_color)
    
    return canvas.convert("RGB")

def main():
    print("==================================================")
    print("Project Thumbnail Crafter — Ariel Mello Portfolio")
    print("==================================================")
    start_total = time.time()
    
    # -----------------------------------------------------------------
    # 1. SideUp: Deep navy / cyan accent background (#0b1329 to #1e293b)
    # -----------------------------------------------------------------
    t0 = time.time()
    sideup_src = Image.open("/tmp/ultra-framer-clone/public/project-prints/sideup-v2/admin-web/01-home.png")
    sideup_crop = sideup_src.crop((0, 0, 1630, 858)).resize((CONTENT_W, CONTENT_H), Image.Resampling.LANCZOS)

    sideup_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#14213d", corner_color="#0b1329", glow_color="#0ea5e9", glow_intensity=0.18, glow_radius=520)
    draw_blueprint_grid(sideup_canvas, grid_size=40, line_color=(56, 189, 248, 20))
    thumb_sideup = compose_thumbnail(
        sideup_canvas,
        sideup_crop,
        url_text="app.sideup.com/dashboard",
        corner_accent_color=(56, 189, 248, 70)
    )
    out_sideup = os.path.join(OUTPUT_DIR, "thumb-sideup.png")
    thumb_sideup.save(out_sideup, "PNG", quality=95)
    print(f"✔ SideUp created: {out_sideup} ({time.time()-t0:.2f}s)")

    # -----------------------------------------------------------------
    # 2. Infleux: Vibrant purple / magenta canvas (#1e1035 to #3b0764)
    # -----------------------------------------------------------------
    t0 = time.time()
    infleux_src = Image.open("/tmp/ultra-framer-clone/public/project-prints/infleux/influencer-web/4. web desktop - influencer dashboard.png")
    infleux_crop = infleux_src.crop((0, 0, 1360, 716)).resize((CONTENT_W, CONTENT_H), Image.Resampling.LANCZOS)

    infleux_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#36085a", corner_color="#170929", glow_color="#c026d3", glow_intensity=0.22, glow_radius=540)
    thumb_infleux = compose_thumbnail(
        infleux_canvas,
        infleux_crop,
        url_text="app.infleux.com/dashboard",
        corner_accent_color=(192, 132, 252, 70)
    )
    out_infleux = os.path.join(OUTPUT_DIR, "thumb-infleux.png")
    thumb_infleux.save(out_infleux, "PNG", quality=95)
    print(f"✔ Infleux created: {out_infleux} ({time.time()-t0:.2f}s)")

    # -----------------------------------------------------------------
    # 3. Pathfinder: Modern emerald / forest canvas (#062c22 to #064e3b)
    # -----------------------------------------------------------------
    t0 = time.time()
    pathfinder_src = Image.open("/tmp/ultra-framer-clone/public/project-prints/pathfinder/01-college-recommendations-desktop.png")
    pathfinder_crop = pathfinder_src.crop((0, 0, 2880, 1516)).resize((CONTENT_W, CONTENT_H), Image.Resampling.LANCZOS)

    pathfinder_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#064e3b", corner_color="#041a14", glow_color="#10b981", glow_intensity=0.18, glow_radius=520)
    thumb_pathfinder = compose_thumbnail(
        pathfinder_canvas,
        pathfinder_crop,
        url_text="pathfinder.ai/colleges",
        corner_accent_color=(52, 211, 153, 70)
    )
    out_pathfinder = os.path.join(OUTPUT_DIR, "thumb-pathfinder.png")
    thumb_pathfinder.save(out_pathfinder, "PNG", quality=95)
    print(f"✔ Pathfinder created: {out_pathfinder} ({time.time()-t0:.2f}s)")

    # -----------------------------------------------------------------
    # 4. Upwork CMS / Gov: Warm amber / slate dark canvas (#1c1917 to #292524)
    # -----------------------------------------------------------------
    t0 = time.time()
    upwork_src = Image.open("/tmp/ultra-framer-clone/public/project-prints/upwork-cms/01-puck-cms-editor-desktop.png")
    upwork_crop = upwork_src.crop((0, 0, 2880, 1516)).resize((CONTENT_W, CONTENT_H), Image.Resampling.LANCZOS)

    upwork_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#292524", corner_color="#151312", glow_color="#f59e0b", glow_intensity=0.14, glow_radius=520)
    thumb_upwork = compose_thumbnail(
        upwork_canvas,
        upwork_crop,
        url_text="puck-editor.gov.au/dialogue",
        corner_accent_color=(251, 191, 36, 60)
    )
    out_upwork = os.path.join(OUTPUT_DIR, "thumb-upwork-cms.png")
    thumb_upwork.save(out_upwork, "PNG", quality=95)
    print(f"✔ Upwork CMS created: {out_upwork} ({time.time()-t0:.2f}s)")

    print(f"\nAll 4 thumbnails completed in {time.time()-start_total:.2f}s.")

if __name__ == "__main__":
    main()
