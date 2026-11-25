#!/usr/bin/env python3
"""
Custom Thumbnail Crafter for Ariel Mello's Portfolio
- SideUp: Trio mockup (Modern Customer Mobile App + Customer Web + Admin Web)
- Infleux: Dual mockup (Desktop Creator Dashboard + Mobile App)
- Pathfinder: Dual mockup (Desktop RAG College Portal + Mobile Guidance Dashboard)
- Australian Gov CMS: Clean Desktop Puck Visual Editor (no mobile phone)
Following kc1t.com (Kauã Miguel) design system and technical blueprint aesthetic.
"""

import os
import math
import time
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

CANVAS_W = 1200
CANVAS_H = 750

# Standard dual mockup specs (Infleux & Pathfinder)
DUAL_DESK_W = 865
DUAL_DESK_H = 530
DUAL_DESK_X = 280
DUAL_DESK_Y = (CANVAS_H - DUAL_DESK_H) // 2

DUAL_PHONE_W = 236
DUAL_PHONE_H = 500
DUAL_PHONE_X = 54
DUAL_PHONE_Y = (CANVAS_H - DUAL_PHONE_H) // 2

# Solo desktop mockup specs (Australian Gov CMS)
SOLO_DESK_W = 1020
SOLO_DESK_H = 575
SOLO_DESK_X = (CANVAS_W - SOLO_DESK_W) // 2
SOLO_DESK_Y = (CANVAS_H - SOLO_DESK_H) // 2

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

def draw_lock(draw, x, y, color):
    draw.arc([x + 1, y, x + 7, y + 6], start=180, end=0, fill=color, width=1)
    draw.line([(x + 1, y + 3), (x + 1, y + 5)], fill=color, width=1)
    draw.line([(x + 7, y + 3), (x + 7, y + 5)], fill=color, width=1)
    draw.rounded_rectangle([x, y + 5, x + 8, y + 11], radius=1, fill=color)

def create_window_mockup(content_img, url_text, win_w, win_h, radius=12, title_h=34, is_dark=False):
    window = Image.new("RGBA", (win_w, win_h), (0, 0, 0, 0))
    bar_bg = (24, 24, 27, 255) if not is_dark else (18, 18, 22, 255)
    title_bar = Image.new("RGBA", (win_w, title_h), bar_bg)
    tb_draw = ImageDraw.Draw(title_bar)
    tb_draw.line([(0, title_h - 1), (win_w, title_h - 1)], fill=(39, 39, 42, 255), width=1)
    
    # macOS dots
    dot_y = title_h // 2
    for x, col in [(22, (255, 95, 86)), (36, (255, 189, 46)), (50, (39, 201, 63))]:
        tb_draw.ellipse([x - 5, dot_y - 5, x + 5, dot_y + 5], fill=col)
        tb_draw.ellipse([x - 5, dot_y - 5, x + 5, dot_y + 5], outline=(0, 0, 0, 50), width=1)
        
    # Address pill
    pill_w = min(280, win_w - 180)
    pill_h = 22
    pill_x0 = (win_w - pill_w) // 2
    pill_y0 = (title_h - pill_h) // 2
    tb_draw.rounded_rectangle([pill_x0, pill_y0, pill_x0 + pill_w, pill_y0 + pill_h], radius=6, fill=(16, 16, 19, 240), outline=(255, 255, 255, 22), width=1)
    
    bbox = font_url.getbbox(url_text)
    tw = bbox[2] - bbox[0]
    total_w = 9 + 6 + tw
    start_x = pill_x0 + (pill_w - total_w) // 2
    draw_lock(tb_draw, start_x, pill_y0 + 5, (138, 143, 152))
    tb_draw.text((start_x + 15, pill_y0 + 3), url_text, fill=(138, 143, 152), font=font_url)
    
    window.paste(title_bar, (0, 0))
    content_resized = content_img.resize((win_w, win_h - title_h), Image.Resampling.LANCZOS)
    window.paste(content_resized, (0, title_h))
    
    mask = Image.new("L", (win_w, win_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, win_w, win_h], radius=radius, fill=255)
    rounded_window = Image.new("RGBA", (win_w, win_h), (0, 0, 0, 0))
    rounded_window.paste(window, (0, 0), mask=mask)
    ImageDraw.Draw(rounded_window).rounded_rectangle([0, 0, win_w - 1, win_h - 1], radius=radius, outline=(255, 255, 255, 34), width=1)
    return rounded_window

def build_phone_mockup(screen_img, phone_w=236, phone_h=500, radius=34, border=9):
    phone = Image.new("RGBA", (phone_w, phone_h), (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(phone)
    pdraw.rounded_rectangle([0, 0, phone_w - 1, phone_h - 1], radius=radius, fill=(24, 26, 32, 255), outline=(70, 76, 92, 255), width=2)
    pdraw.rounded_rectangle([2, 2, phone_w - 3, phone_h - 3], radius=radius - 2, outline=(15, 17, 23, 255), width=border - 2)
    
    sw_area = phone_w - border * 2
    sh_area = phone_h - border * 2
    s_radius = radius - 6
    
    sw, sh = screen_img.size
    target_ratio = sw_area / float(sh_area)
    cur_ratio = sw / float(sh)
    if cur_ratio < target_ratio:
        crop_h = int(sw / target_ratio)
        sc = screen_img.crop((0, 0, sw, min(sh, crop_h)))
    else:
        crop_w = int(sh * target_ratio)
        sc = screen_img.crop((0, 0, min(sw, crop_w), sh))
    sc_resized = sc.resize((sw_area, sh_area), Image.Resampling.LANCZOS)
    
    smask = Image.new("L", (sw_area, sh_area), 0)
    ImageDraw.Draw(smask).rounded_rectangle([0, 0, sw_area, sh_area], radius=s_radius, fill=255)
    screen_layer = Image.new("RGBA", (sw_area, sh_area), (0, 0, 0, 0))
    screen_layer.paste(sc_resized, (0, 0), mask=smask)
    phone.paste(screen_layer, (border, border), mask=smask)
    
    # Dynamic Island
    pill_w, pill_h = 62, 15
    pill_x = (phone_w - pill_w) // 2
    pill_y = border + 6
    pdraw.rounded_rectangle([pill_x, pill_y, pill_x + pill_w, pill_y + pill_h], radius=7, fill=(10, 10, 14, 255))
    pdraw.ellipse([pill_x + pill_w - 12, pill_y + 3, pill_x + pill_w - 5, pill_y + 11], fill=(20, 25, 38, 255))
    
    # Home bar
    bar_w, bar_h = 76, 4
    bar_x = (phone_w - bar_w) // 2
    bar_y = phone_h - border - 7
    pdraw.rounded_rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], radius=2, fill=(255, 255, 255, 180))
    return phone

def build_shadow(w, h, radius, pad=60, alpha=160, blur=24, y_offset=14):
    sw, sh = w + pad * 2, h + pad * 2
    ambient = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    ImageDraw.Draw(ambient).rounded_rectangle([pad, pad + y_offset, pad + w, pad + h + y_offset], radius=radius, fill=(0, 0, 0, alpha))
    ambient = ambient.filter(ImageFilter.GaussianBlur(blur))
    return ambient, pad

def draw_corner_ticks(canvas, color=(56, 189, 248, 80)):
    cdraw = ImageDraw.Draw(canvas)
    size = 7
    for x, y in [(36, 36), (CANVAS_W - 36, 36), (36, CANVAS_H - 36), (CANVAS_W - 36, CANVAS_H - 36)]:
        cdraw.line([(x - size, y), (x + size, y)], fill=color, width=1)
        cdraw.line([(x, y - size), (x, y + size)], fill=color, width=1)

def main():
    print("==================================================")
    print("Generating Updated Portfolio Thumbnails")
    print("==================================================")
    start_total = time.time()
    
    # -----------------------------------------------------------------
    # 1. SideUp: Trio Mockup (Admin Web + Customer Web + Modern Mobile App)
    # -----------------------------------------------------------------
    t0 = time.time()
    sideup_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#14213d", corner_color="#0b1329", glow_color="#0ea5e9", glow_intensity=0.20, glow_radius=520)
    draw_blueprint_grid(sideup_canvas, grid_size=40, line_color=(56, 189, 248, 20))
    
    # 1.1 Back Layer: Admin Web Portal
    admin_w, admin_h = 760, 440
    admin_x, admin_y = 405, 52
    admin_src = Image.open("portfolio-assets/project-prints/sideup-v2/admin-web/01-home.png").crop((0, 0, 1630, 858))
    admin_win = create_window_mockup(admin_src, "admin.sideup.com", admin_w, admin_h, radius=12, is_dark=False)
    admin_shadow, a_pad = build_shadow(admin_w, admin_h, 12, pad=60, alpha=140, blur=28)
    sideup_canvas.alpha_composite(admin_shadow, (admin_x - a_pad, admin_y - a_pad))
    sideup_canvas.alpha_composite(admin_win, (admin_x, admin_y))
    
    # 1.2 Mid Layer: Customer Web Portal
    cust_w, cust_h = 740, 420
    cust_x, cust_y = 265, 265
    cust_crop = Image.open("portfolio-assets/project-prints/sideup-v2/customer-web/01-home.png").crop((0, 0, 1885, 858))
    cust_win = create_window_mockup(cust_crop, "my.sideup.com/home", cust_w, cust_h, radius=12, is_dark=True)
    cust_shadow, c_pad = build_shadow(cust_w, cust_h, 12, pad=60, alpha=170, blur=26)
    sideup_canvas.alpha_composite(cust_shadow, (cust_x - c_pad, cust_y - c_pad))
    sideup_canvas.alpha_composite(cust_win, (cust_x, cust_y))
    
    # 1.3 Front Layer: Modern Customer Mobile App
    phone_w, phone_h = 236, 505
    phone_x, phone_y = 46, 120
    mobile_src = Image.open("/home/arieldelmar/Projects/sideup/sideup-monorepo/admin/docs/lifestyle-flex-pool-ui-2026-10-23/05-mobile-home-lifestyle-card.png")
    phone_mockup = build_phone_mockup(mobile_src, phone_w=phone_w, phone_h=phone_h, radius=34, border=9)
    phone_shadow, p_pad = build_shadow(phone_w, phone_h, 34, pad=60, alpha=195, blur=26)
    sideup_canvas.alpha_composite(phone_shadow, (phone_x - p_pad, phone_y - p_pad))
    sideup_canvas.alpha_composite(phone_mockup, (phone_x, phone_y))
    
    draw_corner_ticks(sideup_canvas, (56, 189, 248, 80))
    out_sideup = os.path.join(OUTPUT_DIR, "thumb-sideup.png")
    sideup_canvas.convert("RGB").save(out_sideup, "PNG", quality=95)
    print(f"✔ SideUp Trio created: {out_sideup} ({time.time()-t0:.2f}s)")

    # -----------------------------------------------------------------
    # 2. Infleux: Dual Mockup (Creator Desktop + Mobile App)
    # -----------------------------------------------------------------
    t0 = time.time()
    infleux_desk = Image.open("/tmp/ultra-framer/public/project-prints/infleux/influencer-web/4. web desktop - influencer dashboard.png").crop((0, 0, 1360, 716))
    infleux_phone = Image.open("/tmp/ultra-framer/public/images/projects/infleux-clean/mobile.png")
    
    infleux_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#36085a", corner_color="#170929", glow_color="#c026d3", glow_intensity=0.22, glow_radius=540)
    draw_blueprint_grid(infleux_canvas, grid_size=40, line_color=(192, 132, 252, 20))
    
    desk_shadow, d_pad = build_shadow(DUAL_DESK_W, DUAL_DESK_H, 12, pad=60, alpha=150)
    infleux_canvas.alpha_composite(desk_shadow, (DUAL_DESK_X - d_pad, DUAL_DESK_Y - d_pad))
    desk_win = create_window_mockup(infleux_desk, "app.infleux.com/dashboard", DUAL_DESK_W, DUAL_DESK_H, radius=12)
    infleux_canvas.alpha_composite(desk_win, (DUAL_DESK_X, DUAL_DESK_Y))
    
    phone_shadow, p_pad = build_shadow(DUAL_PHONE_W, DUAL_PHONE_H, 34, pad=60, alpha=190)
    infleux_canvas.alpha_composite(phone_shadow, (DUAL_PHONE_X - p_pad, DUAL_PHONE_Y - p_pad))
    phone_mockup = build_phone_mockup(infleux_phone, phone_w=DUAL_PHONE_W, phone_h=DUAL_PHONE_H, radius=34, border=9)
    infleux_canvas.alpha_composite(phone_mockup, (DUAL_PHONE_X, DUAL_PHONE_Y))
    
    draw_corner_ticks(infleux_canvas, (192, 132, 252, 70))
    out_infleux = os.path.join(OUTPUT_DIR, "thumb-infleux.png")
    infleux_canvas.convert("RGB").save(out_infleux, "PNG", quality=95)
    print(f"✔ Infleux Dual created: {out_infleux} ({time.time()-t0:.2f}s)")

    # -----------------------------------------------------------------
    # 3. Pathfinder: Dual Mockup (College Portal Desktop + Mobile Dashboard)
    # -----------------------------------------------------------------
    t0 = time.time()
    pathfinder_desk = Image.open("/tmp/ultra-framer/public/project-prints/pathfinder/01-college-recommendations-desktop.png").crop((0, 0, 2880, 1516))
    pathfinder_phone = Image.open("portfolio-assets/project-prints/pathfinder/10-student-dashboard-mobile.png")
    
    pathfinder_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#064e3b", corner_color="#041a14", glow_color="#10b981", glow_intensity=0.18, glow_radius=520)
    draw_blueprint_grid(pathfinder_canvas, grid_size=40, line_color=(52, 211, 153, 20))
    
    desk_shadow, d_pad = build_shadow(DUAL_DESK_W, DUAL_DESK_H, 12, pad=60, alpha=150)
    pathfinder_canvas.alpha_composite(desk_shadow, (DUAL_DESK_X - d_pad, DUAL_DESK_Y - d_pad))
    desk_win = create_window_mockup(pathfinder_desk, "pathfinder.ai/colleges", DUAL_DESK_W, DUAL_DESK_H, radius=12)
    pathfinder_canvas.alpha_composite(desk_win, (DUAL_DESK_X, DUAL_DESK_Y))
    
    phone_shadow, p_pad = build_shadow(DUAL_PHONE_W, DUAL_PHONE_H, 34, pad=60, alpha=190)
    pathfinder_canvas.alpha_composite(phone_shadow, (DUAL_PHONE_X - p_pad, DUAL_PHONE_Y - p_pad))
    phone_mockup = build_phone_mockup(pathfinder_phone, phone_w=DUAL_PHONE_W, phone_h=DUAL_PHONE_H, radius=34, border=9)
    pathfinder_canvas.alpha_composite(phone_mockup, (DUAL_PHONE_X, DUAL_PHONE_Y))
    
    draw_corner_ticks(pathfinder_canvas, (52, 211, 153, 70))
    out_pathfinder = os.path.join(OUTPUT_DIR, "thumb-pathfinder.png")
    pathfinder_canvas.convert("RGB").save(out_pathfinder, "PNG", quality=95)
    print(f"✔ Pathfinder Dual created: {out_pathfinder} ({time.time()-t0:.2f}s)")

    # -----------------------------------------------------------------
    # 4. Australian Gov CMS: Solo Desktop Visual Builder (No mobile phone needed)
    # -----------------------------------------------------------------
    t0 = time.time()
    upwork_desk = Image.open("/tmp/ultra-framer/public/project-prints/upwork-cms/01-puck-cms-editor-desktop.png").crop((0, 0, 2880, 1516))
    
    upwork_canvas = create_canvas(CANVAS_W, CANVAS_H, center_color="#292524", corner_color="#151312", glow_color="#f59e0b", glow_intensity=0.14, glow_radius=520)
    draw_blueprint_grid(upwork_canvas, grid_size=40, line_color=(251, 191, 36, 18))
    
    solo_shadow, s_pad = build_shadow(SOLO_DESK_W, SOLO_DESK_H, 14, pad=70, alpha=160, blur=32)
    upwork_canvas.alpha_composite(solo_shadow, (SOLO_DESK_X - s_pad, SOLO_DESK_Y - s_pad))
    solo_win = create_window_mockup(upwork_desk, "puck-editor.gov.au/dialogue", SOLO_DESK_W, SOLO_DESK_H, radius=14, title_h=36)
    upwork_canvas.alpha_composite(solo_win, (SOLO_DESK_X, SOLO_DESK_Y))
    
    draw_corner_ticks(upwork_canvas, (251, 191, 36, 60))
    out_upwork = os.path.join(OUTPUT_DIR, "thumb-upwork-cms.png")
    upwork_canvas.convert("RGB").save(out_upwork, "PNG", quality=95)
    print(f"✔ Upwork CMS Solo Desktop created: {out_upwork} ({time.time()-t0:.2f}s)")

    print(f"\nAll 4 thumbnails completed in {time.time()-start_total:.2f}s.")

if __name__ == "__main__":
    main()
