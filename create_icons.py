from PIL import Image, ImageDraw

def create_icon(size):
    img = Image.new('RGBA', (size, size), color=(17, 17, 17, 255))
    draw = ImageDraw.Draw(img)
    
    # Gold border shield
    margin = int(size * 0.1)
    gold = (212, 175, 55, 255)
    cyan = (0, 229, 255, 255)
    
    # Draw outer shield rectangle with rounded corners or circle
    draw.rounded_rectangle([margin, margin, size - margin, size - margin], radius=int(size * 0.2), outline=gold, width=max(2, int(size * 0.08)), fill=(26, 26, 26, 255))
    
    # Draw inner scale / balance beam
    center_x = size // 2
    center_y = size // 2
    arm = int(size * 0.25)
    draw.line([center_x - arm, center_y, center_x + arm, center_y], fill=gold, width=max(2, int(size * 0.08)))
    draw.line([center_x, center_y - arm, center_x, center_y + arm], fill=cyan, width=max(2, int(size * 0.08)))
    
    img.save(f'd:/TITAN_AI/zitiergebot-chrome-extension/icon{size}.png')
    print(f"Saved icon{size}.png")

for s in [16, 48, 128]:
    create_icon(s)
