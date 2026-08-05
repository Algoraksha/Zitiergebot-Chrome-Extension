from PIL import Image, ImageDraw

def make_tile(filename, w, h, title, sub):
    # RGB 24-bit (no alpha)
    img = Image.new('RGB', (w, h), color=(17, 17, 17))
    draw = ImageDraw.Draw(img)
    
    # Gold border
    draw.rectangle([10, 10, w-10, h-10], outline=(212, 175, 55), width=max(2, int(w*0.005)))
    
    # Inner box
    draw.rectangle([20, 20, w-20, h-20], fill=(26, 26, 26), outline=(51, 51, 51))
    
    # Simple crisp scale / shield design
    cx, cy = w // 2, h // 2 - 20
    draw.text((cx - 150, cy - 30), title, fill=(212, 175, 55))
    draw.text((cx - 160, cy + 20), sub, fill=(0, 229, 255))
    
    img.save(f'd:/TITAN_AI/zitiergebot-chrome-extension/{filename}', format='PNG')
    print(f"Saved {filename} ({w}x{h})")

make_tile('promo_small.png', 440, 280, "ZITIERGEBOT PRÜFER", "Art. 19 GG Normenkontrolle")
make_tile('promo_large.png', 1400, 560, "ZITIERGEBOT & SCHRIFTSATZ-PRÜFER (ART. 19 GG)", "Automatische Verfassungsprüfung & ERV-Mängel-Check")
