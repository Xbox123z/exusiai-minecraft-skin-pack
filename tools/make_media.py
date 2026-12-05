#!/usr/bin/env python3
"""Build privacy-safe promo poster and vertical video slides.

Only the character render, generated skin artwork, and project text are used.
No names, account handles, locations, contact details, or source photos appear.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT.parent / 'exusiai-minecraft'
MEDIA = ROOT / 'media'
FONT_REG = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
FONT_BOLD = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
BG = (24, 26, 34)
PANEL = (36, 39, 49)
RED = (216, 24, 38)
WHITE = (248, 248, 246)
MUTED = (196, 201, 209)


def font(size, bold=False):
    # TTC index 3 is the Simplified Chinese face in this Noto collection.
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size, index=3)


def cover(img, size):
    img = img.convert('RGB')
    scale = max(size[0] / img.width, size[1] / img.height)
    resized = img.resize((round(img.width * scale), round(img.height * scale)), Image.Resampling.LANCZOS)
    x = (resized.width - size[0]) // 2
    y = (resized.height - size[1]) // 2
    return resized.crop((x, y, x + size[0], y + size[1]))


def center_text(draw, y, text, fnt, fill=WHITE, width=1080):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text(((width - (box[2] - box[0])) / 2, y), text, font=fnt, fill=fill)


def base_slide(title, subtitle):
    img = Image.new('RGB', (1080, 1920), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 1080, 18), fill=RED)
    center_text(d, 86, title, font(76, True))
    center_text(d, 190, subtitle, font(38), MUTED)
    center_text(d, 1810, '非官方粉丝制作 · Unofficial fan-made project', font(30), MUTED)
    return img, d


def make_poster():
    hero = Image.open(MODEL / 'renders' / 'exusiai-hero.png')
    poster = Image.new('RGB', (1080, 1350), BG)
    poster.paste(cover(hero, (1080, 980)), (0, 0))
    d = ImageDraw.Draw(poster)
    d.rectangle((0, 980, 1080, 1350), fill=BG)
    d.rectangle((0, 980, 1080, 992), fill=RED)
    center_text(d, 1022, '新约能天使 Minecraft 皮肤包', font(58, True))
    center_text(d, 1112, 'Java · Bedrock C++ · Rust', font(44, True), (255, 92, 104))
    center_text(d, 1184, 'Classic + Slim · 64×64', font(38), MUTED)
    center_text(d, 1260, '非官方粉丝制作', font(30), MUTED)
    poster.save(MEDIA / 'promo-poster.jpg', quality=92)
    poster.save(MEDIA / 'promo-poster.png')


def make_slides():
    hero = Image.open(MODEL / 'renders' / 'exusiai-hero.png')
    front = Image.open(MODEL / 'renders' / 'exusiai-front.png')
    back = Image.open(MODEL / 'renders' / 'exusiai-back.png')
    pixels = Image.open(MEDIA / 'skin-preview-pixels.png').convert('RGBA')
    texture = Image.open(ROOT / 'java' / 'exusiai-classic.png').convert('RGBA')

    slides = []

    img, d = base_slide('新约能天使', 'Minecraft 皮肤包')
    img.paste(cover(hero, (920, 1280)), (80, 300))
    center_text(d, 1635, 'Java · Bedrock C++ · Rust', font(48, True), (255, 92, 104))
    slides.append(img)

    img, d = base_slide('正反面预览', 'Classic + Slim 两种模型')
    preview = pixels.resize((720, 640), Image.Resampling.NEAREST)
    panel = Image.new('RGB', (820, 760), PANEL)
    panel.paste(preview, (50, 60), preview)
    img.paste(panel, (130, 430))
    center_text(d, 1300, '64×64 现代皮肤布局', font(52, True))
    center_text(d, 1390, 'Java PNG + Bedrock .mcpack', font(40), MUTED)
    slides.append(img)

    img, d = base_slide('三语言版本', '同一套原创像素皮肤')
    img.paste(cover(front, (430, 760)), (70, 360))
    img.paste(cover(back, (430, 760)), (580, 360))
    rows = [('Java', 'Classic / Slim PNG'), ('Bedrock C++', '.mcpack 皮肤包'), ('Rust', '嵌入资源 + 校验/导出工具')]
    y = 1210
    for name, desc in rows:
        d.rounded_rectangle((110, y, 970, y + 118), radius=24, fill=PANEL)
        d.rectangle((110, y, 128, y + 118), fill=RED)
        d.text((165, y + 24), name, font=font(42, True), fill=WHITE)
        d.text((520, y + 32), desc, font=font(34), fill=MUTED)
        y += 145
    slides.append(img)

    img, d = base_slide('皮肤纹理', '可直接导入 / 打包 / 嵌入')
    tex = texture.resize((704, 704), Image.Resampling.NEAREST)
    panel = Image.new('RGB', (800, 800), PANEL)
    panel.paste(tex, (48, 48), tex)
    img.paste(panel, (140, 390))
    center_text(d, 1300, '开源仓库同步发布', font(56, True))
    center_text(d, 1400, '下载链接见帖子文案', font(40), MUTED)
    slides.append(img)

    for i, slide in enumerate(slides, 1):
        slide.save(MEDIA / f'video-slide-{i}.png')


if __name__ == '__main__':
    make_poster()
    make_slides()
    print('generated promo poster and 4 video slides')
