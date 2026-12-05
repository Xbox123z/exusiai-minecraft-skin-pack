#!/usr/bin/env python3
"""Generate Exusiai-inspired Minecraft skins (classic + slim) and previews.

The artwork is original pixel art drawn for this fan-made pack.  The layout is
the modern 64x64 Minecraft skin layout used by Java Edition and Bedrock.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

C = {
    '.': (0, 0, 0, 0),
    'R': (216, 24, 38, 255),      # hair red
    'r': (244, 67, 64, 255),      # hair highlight
    'D': (139, 10, 24, 255),      # hair shadow / dark red
    'S': (255, 224, 196, 255),    # skin
    's': (242, 194, 158, 255),    # skin shadow
    'A': (255, 176, 32, 255),     # amber eye
    'E': (35, 24, 28, 255),       # eye dark
    'P': (248, 168, 176, 255),    # blush
    'M': (176, 32, 48, 255),      # mouth
    'K': (24, 26, 32, 255),       # black cloth
    'k': (48, 52, 62, 255),       # black highlight
    'W': (248, 248, 246, 255),    # white dress / stockings
    'w': (216, 220, 224, 255),    # white shadow
    'G': (176, 184, 192, 255),    # silver
    'g': (112, 120, 130, 255),    # silver shadow
    'X': (220, 32, 48, 255),      # covenant red trim
}


def paint(img, x0, y0, rows):
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.':
                img.putpixel((x0 + x, y0 + y), C[ch])


def solid(w, h, ch):
    return [ch * w for _ in range(h)]


def checker(w, h, a, b):
    return [''.join(a if (x + y) % 2 == 0 else b for x in range(w)) for y in range(h)]


def paint_box(img, front, w, d, h, faces):
    """Paint one Minecraft box given its front-face origin and dimensions."""
    fx, fy = front
    paint(img, fx, fy - d, faces['top'])
    paint(img, fx + w, fy - d, faces['bottom'])
    paint(img, fx - d, fy, faces['right'])
    paint(img, fx, fy, faces['front'])
    paint(img, fx + w, fy, faces['left'])
    paint(img, fx + w + d, fy, faces['back'])


def head_faces(overlay=False):
    if not overlay:
        return {
            'top': checker(8, 8, 'R', 'r'),
            'bottom': solid(8, 8, 'S'),
            'right': [
                'RRRRRRRr', 'RDRRRRRS', 'RRRRRRSS', 'RRRRRSSS',
                'RRRRRSSS', 'RRRRRPSS', 'RRRRRSSS', 'RRRRRRSS',
            ],
            'front': [
                'DRRRRRRD',
                'RrRrRrRr',
                'RRSSSSRR',
                'RSESS ESR'.replace(' ', ''),
                'RSAASSAR',
                'RSDSSD SR'.replace(' ', ''),
                'RSSMMSSR',
                'RSSSSSSR',
            ],
            'left': [
                'rRRRRRRR', 'SRRRRRDR', 'SSRRRRRR', 'SSSRRRRR',
                'SSSRRRRR', 'SSP RRRR'.replace(' ', ''), 'SSSRRRRR', 'SSRRRRRR',
            ],
            'back': [
                'RRRrRRRR', 'RDRRRRrR', 'RRRRDRRR', 'RrRRRRDR',
                'RRDRrRRR', 'RRRRRDRr', 'DRRRRRRR', 'RRRDRRRR',
            ],
        }
    return {
        'top': checker(8, 8, 'r', 'R'),
        'bottom': solid(8, 8, '.'),
        'right': [
            'RRRRRRRR', 'RrRRRRR.', 'RRRRRR..', 'RRRRR...',
            'RRRR....', 'RRR.....', 'RR......', 'R.......',
        ],
        'front': [
            'RRRRRRRR',
            'RrRrrRrR',
            'RR....RR',
            'R......R',
            'R......R',
            '........',
            '........',
            '........',
        ],
        'left': [
            'RRRRRRRR', '.RRRRRrR', '..RRRRRR', '...RRRRR',
            '....RRRR', '.....RRR', '......RR', '.......R',
        ],
        'back': [
            'RRRRRRRR', 'RrRRRRRR', 'RRRRRrRR', 'RRRRRRRR',
            'RrRRRRrR', 'RRRRRRRR', 'RRrRRRRR', 'RRRRRRR.',
        ],
    }


def torso_faces(overlay=False):
    if not overlay:
        return {
            'top': ['KKWWWWKK'] * 4,
            'bottom': ['WWWWWWWW'] * 4,
            'right': ['KKKK', 'KkKK', 'KXKK', 'KKKK', 'KKKK', 'KkKK',
                      'KKKK', 'KKKK', 'KkKK', 'WWWW', 'WwWW', 'WWWW'],
            'front': [
                'KKWWWWKK', 'KWWKKWWK', 'KRWWKWRK',
                'KRWWKWRK', 'KRWWKWRK', 'KRWWKWRK', 'KRWWKWRK',
                'KRWSGWRK', 'KRWGGWRK', 'WWWSWWWW', 'WWWGWWWW', 'WWWWWWWW',
            ],
            'left': ['KKKK', 'KKkK', 'KKXK', 'KKKK', 'KKKK', 'KKkK',
                     'KKKK', 'KKKK', 'KKkK', 'WWWW', 'WWwW', 'WWWW'],
            'back': [
                'KKKKKKKK', 'KkKKKKkK', 'KKXXXXKK', 'KKKKKKKK',
                'KkKKKKkK', 'KKKKKKKK', 'KKXXXXKK', 'KKKKKKKK',
                'KKKKKKKK', 'WWWWWWWW', 'WwWWWWwW', 'WWWWWWWW',
            ],
        }
    return {
        'top': ['KK....KK'] * 4,
        'bottom': solid(8, 4, '.'),
        'right': ['KKKK', 'KkKK', 'KXKK', 'KKKK', 'KKKK', 'KkKK',
                  'KKKK', 'KKKK', 'KKKK', '....', '....', '....'],
        'front': [
            'KK....KK', 'KR....RK', 'KR....RK', 'KR....RK',
            'KR....RK', 'KR....RK', 'KR....RK', 'KR....RK',
            'KK....KK', '........', '........', '........',
        ],
        'left': ['KKKK', 'KKkK', 'KKXK', 'KKKK', 'KKKK', 'KKkK',
                 'KKKK', 'KKKK', 'KKKK', '....', '....', '....'],
        'back': [
            'KKKKKKKK', 'KkKKKKkK', 'KKXXXXKK', 'KKKKKKKK',
            'KkKKKKkK', 'KKKKKKKK', 'KKXXXXKK', 'KKKKKKKK',
            'KKKKKKKK', '........', '........', '........',
        ],
    }


def arm_faces(width, overlay=False, left=False):
    w = width
    if not overlay:
        front = []
        for i in range(12):
            if i < 2:
                front.append('K' * w)
            elif i < 7:
                front.append(('KX' + 'K' * (w - 2)) if not left else ('K' * (w - 2) + 'XK'))
            elif i == 7:
                front.append('X' * w)
            elif i < 10:
                front.append('K' * w)
            else:
                front.append('S' * w)
        side = ['KKKK'] * 7 + ['XXXX', 'KKKK', 'KKKK', 'SSSS', 'SSSS']
        return {
            'top': solid(w, 4, 'K'), 'bottom': solid(w, 4, 'S'),
            'right': side, 'front': front, 'left': side,
            'back': ['K' * w] * 7 + ['X' * w, 'K' * w, 'K' * w, 'S' * w, 'S' * w],
        }
    front = ['K' * w] * 6 + ['X' * w] + ['.'] * 5
    side = ['KKKK'] * 6 + ['XXXX'] + ['....'] * 5
    return {
        'top': solid(w, 4, 'K'), 'bottom': solid(w, 4, '.'),
        'right': side, 'front': front, 'left': side, 'back': front,
    }


def leg_faces(overlay=False, left=False):
    if not overlay:
        front = [
            'SSSS', 'SSSS', 'KKKK', 'KXXK', 'WWWW', 'WWKW',
            'WKKW', 'WWWW', 'WWWW', 'KKKK', 'KkkK', 'XXXX',
        ]
        side = [
            'SSSS', 'SSSS', 'KKKK', 'KKKK', 'WWWW', 'WWWW',
            'WWWW', 'WWWW', 'WWWW', 'KKKK', 'KKKK', 'XXXX',
        ]
        return {
            'top': solid(4, 4, 'S'), 'bottom': solid(4, 4, 'X'),
            'right': side, 'front': front, 'left': side,
            'back': [
                'SSSS', 'SSSS', 'KKKK', 'KXXK', 'WWWW', 'WWWW',
                'WWWW', 'WWWW', 'WWWW', 'KKKK', 'KkkK', 'XXXX',
            ],
        }
    front = ['....', '....', 'KKKK', '....', '....', '....',
             '....', '....', '....', 'KKKK', '....', '....']
    side = front
    return {
        'top': solid(4, 4, '.'), 'bottom': solid(4, 4, '.'),
        'right': side, 'front': front, 'left': side, 'back': front,
    }


def make_skin(slim=False):
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    arm_w = 3 if slim else 4

    # Base layer
    paint_box(img, (8, 8), 8, 8, 8, head_faces(False))
    paint_box(img, (20, 20), 8, 4, 12, torso_faces(False))
    paint_box(img, (44, 20), arm_w, 4, 12, arm_faces(arm_w, False, False))
    paint_box(img, (36, 52), arm_w, 4, 12, arm_faces(arm_w, False, True))
    paint_box(img, (4, 20), 4, 4, 12, leg_faces(False, False))
    paint_box(img, (20, 52), 4, 4, 12, leg_faces(False, True))

    # Overlay layer
    paint_box(img, (40, 8), 8, 8, 8, head_faces(True))
    paint_box(img, (20, 36), 8, 4, 12, torso_faces(True))
    paint_box(img, (44, 36), arm_w, 4, 12, arm_faces(arm_w, True, False))
    paint_box(img, (52, 52), arm_w, 4, 12, arm_faces(arm_w, True, True))
    paint_box(img, (4, 36), 4, 4, 12, leg_faces(True, False))
    paint_box(img, (4, 52), 4, 4, 12, leg_faces(True, True))
    return img


def face(img, x, y, w, h):
    return img.crop((x, y, x + w, y + h))


def preview(skin, slim=False):
    """Assemble a 16x32 front/back pixel preview from the skin faces."""
    arm_w = 3 if slim else 4
    out = Image.new('RGBA', (36, 32), (0, 0, 0, 0))

    def paste(base_xy, overlay_xy, w, h, dx, dy):
        out.alpha_composite(face(skin, base_xy[0], base_xy[1], w, h), (dx, dy))
        out.alpha_composite(face(skin, overlay_xy[0], overlay_xy[1], w, h), (dx, dy))

    # Front view, x=0..15. Character right arm/leg appear on viewer's left.
    paste((8, 8), (40, 8), 8, 8, 4, 0)
    paste((20, 20), (20, 36), 8, 12, 4, 8)
    paste((44, 20), (44, 36), arm_w, 12, 4 - arm_w, 8)
    paste((36, 52), (52, 52), arm_w, 12, 12, 8)
    paste((4, 20), (4, 36), 4, 12, 4, 20)
    paste((20, 52), (4, 52), 4, 12, 8, 20)

    # Back view, x=20..35. Back faces are one box-width to the right.
    def back_xy(front_xy, w, d):
        return (front_xy[0] + w + d, front_xy[1])

    paste(back_xy((8, 8), 8, 8), back_xy((40, 8), 8, 8), 8, 8, 24, 0)
    paste(back_xy((20, 20), 8, 4), back_xy((20, 36), 8, 4), 8, 12, 24, 8)
    paste(back_xy((36, 52), arm_w, 4), back_xy((52, 52), arm_w, 4), arm_w, 12, 24 - arm_w, 8)
    paste(back_xy((44, 20), arm_w, 4), back_xy((44, 36), arm_w, 4), arm_w, 12, 32, 8)
    paste(back_xy((20, 52), 4, 4), back_xy((4, 52), 4, 4), 4, 12, 24, 20)
    paste(back_xy((4, 20), 4, 4), back_xy((4, 36), 4, 4), 4, 12, 28, 20)
    return out


def main():
    classic = make_skin(False)
    slim = make_skin(True)
    classic.save(ROOT / 'java' / 'exusiai-classic.png')
    slim.save(ROOT / 'java' / 'exusiai-slim.png')
    classic.save(ROOT / 'bedrock-src' / 'exusiai_classic.png')
    slim.save(ROOT / 'bedrock-src' / 'exusiai_slim.png')
    classic.save(ROOT / 'rust' / 'assets' / 'exusiai-classic.png')
    slim.save(ROOT / 'rust' / 'assets' / 'exusiai-slim.png')

    prev = preview(classic, False)
    prev.save(ROOT / 'media' / 'skin-preview-pixels.png')
    scale = 28
    big = Image.new('RGBA', (prev.width * scale, prev.height * scale), (24, 26, 34, 255))
    big.alpha_composite(prev.resize((prev.width * scale, prev.height * scale), Image.Resampling.NEAREST))
    big.save(ROOT / 'media' / 'skin-preview.png')
    print('generated classic/slim skins and preview')


if __name__ == '__main__':
    main()
