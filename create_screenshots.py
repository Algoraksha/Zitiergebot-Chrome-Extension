from PIL import Image, ImageDraw, ImageFont

def make_screenshot(filename, title_text, sub_text):
    w, h = 1280, 800
    img = Image.new('RGB', (w, h), color=(17, 17, 17))
    draw = ImageDraw.Draw(img)
    
    # Outer border gold
    draw.rectangle([20, 20, w-20, h-20], outline=(212, 175, 55), width=4)
    
    # Header box
    draw.rectangle([40, 40, w-40, 140], fill=(26, 26, 26), outline=(51, 51, 51), width=2)
    draw.text((70, 65), title_text, fill=(212, 175, 55))
    draw.text((70, 100), sub_text, fill=(160, 174, 192))
    
    # Simulated extension card
    card_x, card_y = 240, 180
    card_w, card_h = 800, 560
    draw.rectangle([card_x, card_y, card_x+card_w, card_y+card_h], fill=(26, 26, 26), outline=(212, 175, 55), width=3)
    
    # Simulated UI lines
    draw.rectangle([card_x+30, card_y+30, card_x+card_w-30, card_y+200], fill=(17, 17, 17), outline=(51, 51, 51))
    draw.text((card_x+50, card_y+50), "BEHÖRDENSCHREIBEN / BESCHLUSS PRÜFEN", fill=(212, 175, 55))
    draw.text((card_x+50, card_y+80), "Inobhutnahme-Anordnung ohne Nennung von Art. 19 GG Zitiergebot...", fill=(200, 200, 200))
    
    # Status badges
    draw.rectangle([card_x+30, card_y+230, card_x+250, card_y+270], fill=(127, 29, 29), outline=(239, 68, 68))
    draw.text((card_x+45, card_y+242), "ERHEBLICHE FORMMÄNGEL", fill=(252, 165, 165))
    
    # Findings box
    draw.rectangle([card_x+30, card_y+290, card_x+card_w-30, card_y+450], fill=(17, 17, 17), outline=(239, 68, 68), width=2)
    draw.text((card_x+50, card_y+310), "1. ZITIERGEBOT INFRAGEGESTELLT (Art. 19 Abs. 1 S. 2 GG)", fill=(239, 68, 68))
    draw.text((card_x+50, card_y+340), "Verstoß gegen Zitiergebot. Nichtigkeit nach BVerfG 1 BvR 668/04.", fill=(226, 232, 240))
    draw.text((card_x+50, card_y+380), "2. ERV ELEKTRONISCHER RECHTSVERKEHR VERSTOß", fill=(239, 68, 68))
    draw.text((card_x+50, card_y+410), "Zustellung in Papierform verletzt E-Justice Nutzungspflicht seit 2022.", fill=(226, 232, 240))
    
    # Action button
    draw.rectangle([card_x+30, card_y+475, card_x+card_w-30, card_y+530], fill=(49, 130, 206))
    draw.text((card_x+200, card_y+495), "📝 FORMELLE RÜGE IN ZWISCHENABLAGE KOPIEREN", fill=(255, 255, 255))
    
    img.save(f'd:/TITAN_AI/zitiergebot-chrome-extension/{filename}')
    print(f"Saved {filename}")

make_screenshot("screenshot1.png", "ZITIERGEBOT & SCHRIFTSATZ-PRÜFER (ART. 19 GG)", "Automatische Normenkontrolle von Gerichtsbeschlüssen & Behördenschreiben")
make_screenshot("screenshot2.png", "FORMELLE RÜGE GENERATOR & ERV-CHECKER", "Vollständige Prüfung auf E-Justice Pflicht & Zitiergebot nach BVerfG")
