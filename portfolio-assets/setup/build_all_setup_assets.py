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
font_label = get_font(FONT_MONO, 10)
font_title = get_font(FONT_MONO, 13)

def create_blueprint_card(w=480, h=360, glow_color=(56, 189, 248), glow_radius=190, glow_intensity=0.22):
    img = Image.new("RGBA", (w, h), (12, 14, 21, 255))
    cx, cy = w / 2.0, h / 2.0
    
    # Glow
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for r in range(glow_radius, 0, -4):
        alpha = int(glow_intensity * 255 * (1.0 - (r / glow_radius)) ** 1.8)
        glow_draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(glow_color[0], glow_color[1], glow_color[2], alpha))
    img = Image.alpha_composite(img, glow)
    
    # Blueprint grid
    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    grid_draw = ImageDraw.Draw(grid)
    grid_size = 24
    for x in range(0, w, grid_size):
        grid_draw.line([(x, 0), (x, h)], fill=(56, 189, 248, 12), width=1)
    for y in range(0, h, grid_size):
        grid_draw.line([(0, y), (w, y)], fill=(56, 189, 248, 12), width=1)
        
    # Inner border
    margin = 14
    grid_draw.rectangle([margin, margin, w - margin, h - margin], outline=(31, 36, 56, 180), width=1)
    
    # Crosshairs
    tl = 6
    for px, py in [(margin, margin), (w - margin, margin), (margin, h - margin), (w - margin, h - margin)]:
        grid_draw.line([(px - tl, py), (px + tl, py)], fill=(56, 189, 248, 140), width=1)
        grid_draw.line([(px, py - tl), (px, py + tl)], fill=(56, 189, 248, 140), width=1)
        
    img = Image.alpha_composite(img, grid)
    return img

def place_image_centered(card, subject, target_w, target_h, y_offset=0):
    bbox = subject.getbbox()
    if bbox:
        subject = subject.crop(bbox)
        
    sw, sh = subject.size
    scale = min(target_w / sw, target_h / sh)
    nw, nh = int(sw * scale), int(sh * scale)
    resized = subject.resize((nw, nh), Image.Resampling.LANCZOS)
    
    cw, ch = card.size
    px = (cw - nw) // 2
    py = (ch - nh) // 2 + y_offset
    
    # Soft drop shadow under subject
    shadow = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    sh_draw = ImageDraw.Draw(shadow)
    sh_w = int(nw * 0.85)
    sh_h = int(nh * 0.18)
    sh_x = (cw - sh_w) // 2
    sh_y = py + nh - (sh_h // 2)
    sh_draw.ellipse([sh_x, sh_y, sh_x + sh_w, sh_y + sh_h], fill=(0, 0, 0, 160))
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    card = Image.alpha_composite(card, shadow)
    
    card.alpha_composite(resized, (px, py))
    return card

def add_hud_badge(card, tag_text, spec_text, badge_color=(56, 189, 248)):
    draw = ImageDraw.Draw(card)
    w, h = card.size
    
    # Top left tag
    draw.text((22, 20), tag_text, fill=( badge_color[0], badge_color[1], badge_color[2], 220 ), font=font_label)
    
    # Bottom right spec
    spec_bbox = font_hud.getbbox(spec_text)
    sw = spec_bbox[2] - spec_bbox[0]
    draw.text((w - 22 - sw, h - 30), spec_text, fill=(148, 163, 184, 200), font=font_hud)

print("Building 4 Real Gear Cards...")

# 1. Pichau HX310 Desktop PC
card_desktop = create_blueprint_card(480, 360, glow_color=(56, 189, 248), glow_intensity=0.25)
pichau_img = Image.open(os.path.join(BASE_DIR, "cut-pichau.png"))
card_desktop = place_image_centered(card_desktop, pichau_img, target_w=240, target_h=270, y_offset=-4)
add_hud_badge(card_desktop, "[CHASSIS: PG-HX310-BK]", "PICHAU HX310 // MID TOWER")
card_desktop.save(os.path.join(BASE_DIR, "gear-desktop.png"))
print("Saved gear-desktop.png")

# 2. Philco 30" Curvo Screen
card_screen = create_blueprint_card(480, 360, glow_color=(56, 189, 248), glow_intensity=0.25)
philco_img = Image.open(os.path.join(BASE_DIR, "cut-philco.png"))
card_screen = place_image_centered(card_screen, philco_img, target_w=360, target_h=240, y_offset=-4)
add_hud_badge(card_screen, "[PANEL: PMG30C900WFG]", "PHILCO 30\" // 200Hz 21:9")
card_screen.save(os.path.join(BASE_DIR, "gear-screen.png"))
print("Saved gear-screen.png")

# 3. Akko TAC75 HE Keyboard
card_keyboard = create_blueprint_card(480, 360, glow_color=(192, 132, 252), glow_intensity=0.22)
akko_img = Image.open(os.path.join(BASE_DIR, "raw-akko-1.webp"))
card_keyboard = place_image_centered(card_keyboard, akko_img, target_w=380, target_h=200, y_offset=-4)
add_hud_badge(card_keyboard, "[SWITCH: HALL EFFECT]", "AKKO TAC75 HE // 8KHz RT", badge_color=(192, 132, 252))
card_keyboard.save(os.path.join(BASE_DIR, "gear-keyboard.png"))
print("Saved gear-keyboard.png")

# 4. EMEET C960 2K Webcam
card_webcam = create_blueprint_card(480, 360, glow_color=(52, 211, 153), glow_intensity=0.22)
emeet_img = Image.open(os.path.join(BASE_DIR, "raw-emeet.png"))
card_webcam = place_image_centered(card_webcam, emeet_img, target_w=320, target_h=220, y_offset=-4)
add_hud_badge(card_webcam, "[OPTICS: 2K QHD]", "EMEET C960 // WIDE LENS", badge_color=(52, 211, 153))
card_webcam.save(os.path.join(BASE_DIR, "gear-webcam.png"))
print("Saved gear-webcam.png")

print("\nBuilding 3 Patternized Mascot Cards (Full Uncropped Sprites)...")

# Pet 1: Elder Wire
elder_raw = Image.open(os.path.join(PETS_DIR, "pet-elder.png"))
card_elder = create_blueprint_card(480, 360, glow_color=(56, 189, 248), glow_intensity=0.20)
card_elder = place_image_centered(card_elder, elder_raw, target_w=200, target_h=250, y_offset=-6)
add_hud_badge(card_elder, "[COMPANION: PROTOCOL GUARD]", "ELDER WIRE // PS/2 CANE", badge_color=(56, 189, 248))
card_elder.save(os.path.join(BASE_DIR, "pet-card-elder.png"))
print("Saved pet-card-elder.png")

# Pet 2: Chip Muncher
cheese_raw = Image.open(os.path.join(PETS_DIR, "pet-cheese.png"))
card_cheese = create_blueprint_card(480, 360, glow_color=(251, 191, 36), glow_intensity=0.22)
card_cheese = place_image_centered(card_cheese, cheese_raw, target_w=200, target_h=250, y_offset=-6)
add_hud_badge(card_cheese, "[COMPANION: QUEUE HARVESTER]", "CHIP MUNCHER // OPTICAL CHEESE", badge_color=(251, 191, 36))
card_cheese.save(os.path.join(BASE_DIR, "pet-card-cheese.png"))
print("Saved pet-card-cheese.png")

# Pet 3: Beacon
wifi_raw = Image.open(os.path.join(PETS_DIR, "pet-wifi.png"))
card_wifi = create_blueprint_card(480, 360, glow_color=(56, 189, 248), glow_intensity=0.20)
card_wifi = place_image_centered(card_wifi, wifi_raw, target_w=200, target_h=250, y_offset=-6)
add_hud_badge(card_wifi, "[COMPANION: WIRELESS DISPATCH]", "BEACON // 2.4/5GHz LINK", badge_color=(56, 189, 248))
card_wifi.save(os.path.join(BASE_DIR, "pet-card-wifi.png"))
print("Saved pet-card-wifi.png")

print("\nBuilding Studio Panoramic Workspace Hero (1200x520)...")
# High-end technical studio blueprint composite showcasing Ariel's workstation:
# Philco 30" Curved Ultrawide monitor in center, EMEET 2K Webcam mounted on top,
# Akko TAC75 keyboard in front, Pichau HX310 tower to the right,
# and Elder Wire, Chip Muncher, Beacon on the desk!
hero_w, hero_h = 1200, 520
hero = Image.new("RGBA", (hero_w, hero_h), (8, 10, 16, 255))

# Deep subtle gradients & radial glow behind monitor & tower
glow_h = Image.new("RGBA", (hero_w, hero_h), (0, 0, 0, 0))
gh_draw = ImageDraw.Draw(glow_h)
for r in range(350, 0, -8):
    alpha = int(0.24 * 255 * (1.0 - (r / 350)) ** 2)
    # Center glow for ultrawide screen
    gh_draw.ellipse([540 - r, 230 - r, 540 + r, 230 + r], fill=(56, 189, 248, alpha))
    # Accent glow for PC tower
    gh_draw.ellipse([980 - r*0.7, 260 - r*0.7, 980 + r*0.7, 260 + r*0.7], fill=(192, 132, 252, int(alpha * 0.7)))
hero = Image.alpha_composite(hero, glow_h)

# Technical blueprint grid & coordinate rulers
hero_grid = Image.new("RGBA", (hero_w, hero_h), (0, 0, 0, 0))
hg_draw = ImageDraw.Draw(hero_grid)
for x in range(0, hero_w, 40):
    hg_draw.line([(x, 0), (x, hero_h)], fill=(56, 189, 248, 10), width=1)
for y in range(0, hero_h, 40):
    hg_draw.line([(0, y), (hero_w, y)], fill=(56, 189, 248, 10), width=1)
    
# Desk surface perspective line
hg_draw.line([(0, 390), (hero_w, 390)], fill=(31, 36, 56, 220), width=2)
hg_draw.rectangle([0, 392, hero_w, hero_h], fill=(12, 14, 22, 230))

# Margin & HUD corners
margin = 16
hg_draw.rectangle([margin, margin, hero_w - margin, hero_h - margin], outline=(31, 36, 56, 180), width=1)
for px, py in [(margin, margin), (hero_w - margin, margin), (margin, hero_h - margin), (hero_w - margin, hero_h - margin)]:
    hg_draw.line([(px - 8, py), (px + 8, py)], fill=(56, 189, 248, 150), width=1)
    hg_draw.line([(px, py - 8), (px, py + 8)], fill=(56, 189, 248, 150), width=1)

hero = Image.alpha_composite(hero, hero_grid)

# Layer 1: Pichau HX310 Tower (Right Side)
pichau_crop = pichau_img.crop(pichau_img.getbbox())
pichau_scaled = pichau_crop.resize((int(pichau_crop.width * (330 / pichau_crop.height)), 330), Image.Resampling.LANCZOS)
p_x, p_y = 880, 390 - 320
hero.alpha_composite(pichau_scaled, (p_x, p_y))

# Layer 2: Philco 30" Ultrawide Curvo (Center)
philco_crop = philco_img.crop(philco_img.getbbox())
philco_scaled = philco_crop.resize((int(philco_crop.width * (280 / philco_crop.height)), 280), Image.Resampling.LANCZOS)
s_x, s_y = 310, 390 - 275
hero.alpha_composite(philco_scaled, (s_x, s_y))

# Layer 3: EMEET Webcam (Mounted atop monitor)
emeet_crop = emeet_img.crop(emeet_img.getbbox())
emeet_scaled = emeet_crop.resize((100, int(emeet_crop.height * (100 / emeet_crop.width))), Image.Resampling.LANCZOS)
w_x = s_x + (philco_scaled.width - emeet_scaled.width) // 2
w_y = s_y - 28
hero.alpha_composite(emeet_scaled, (w_x, w_y))

# Layer 4: Akko TAC75 HE Keyboard (Front desk center)
akko_crop = akko_img.crop(akko_img.getbbox())
akko_scaled = akko_crop.resize((360, int(akko_crop.height * (360 / akko_crop.width))), Image.Resampling.LANCZOS)
k_x = s_x + (philco_scaled.width - akko_scaled.width) // 2
k_y = 365
hero.alpha_composite(akko_scaled, (k_x, k_y))

# Layer 5: Mascot Pets standing on desk as minor companion tools (proportion reference: desk tools)
# Elder Wire on the desk (minor figurine scale ~68px)
elder_crop = elder_raw.crop(elder_raw.getbbox())
elder_scaled = elder_crop.resize((int(elder_crop.width * (68 / elder_crop.height)), 68), Image.Resampling.LANCZOS)
hero.alpha_composite(elder_scaled, (220, 390 - 66))

# Chip Muncher next to keyboard (minor figurine scale ~60px)
cheese_crop = cheese_raw.crop(cheese_raw.getbbox())
cheese_scaled = cheese_crop.resize((int(cheese_crop.width * (60 / cheese_crop.height)), 60), Image.Resampling.LANCZOS)
hero.alpha_composite(cheese_scaled, (320, 390 - 58))

# Beacon next to the PC tower (minor figurine scale ~60px)
wifi_crop = wifi_raw.crop(wifi_raw.getbbox())
wifi_scaled = wifi_crop.resize((int(wifi_crop.width * (60 / wifi_crop.height)), 60), Image.Resampling.LANCZOS)
hero.alpha_composite(wifi_scaled, (810, 390 - 58))

# Technical annotations & HUD callouts
h_draw = ImageDraw.Draw(hero)
h_draw.text((28, 28), "TECHNICAL WORKSPACE MATRIX // PHYSICAL ARCHITECTURE", fill=(56, 189, 248, 220), font=font_title)
h_draw.text((28, 50), "PHILCO 30\" CURVED · PICHAU HX310 · AKKO TAC75 HE · EMEET 2K · DESK PETS", fill=(148, 163, 184, 180), font=font_hud)

# Hardware labels with leader lines
# Screen label
h_draw.line([(535, 115), (580, 75), (660, 75)], fill=(56, 189, 248, 180), width=1)
h_draw.text((665, 68), "Philco 30\" 21:9 Curved 200Hz", fill=(248, 250, 252, 220), font=font_hud)

# Tower label
h_draw.line([(960, 140), (1010, 100), (1070, 100)], fill=(192, 132, 252, 180), width=1)
h_draw.text((1075, 93), "Pichau HX310 Rig", fill=(248, 250, 252, 220), font=font_hud)

# Keyboard label
h_draw.line([(580, 440), (630, 475), (710, 475)], fill=(52, 211, 153, 180), width=1)
h_draw.text((715, 468), "Akko TAC75 HE (8KHz Rapid Trigger)", fill=(248, 250, 252, 220), font=font_hud)

# Coordinates HUD bottom left
h_draw.text((28, hero_h - 34), "LOC: SÃO PAULO, BR [BRT UTC-3] // REMOTE WORKSTATION", fill=(100, 116, 139, 200), font=font_hud)

hero.save(os.path.join(BASE_DIR, "workspace-main.png"))
print("Saved workspace-main.png!")
