# ============================================================
#   TEXTURE ATLAS BANANE WALA SCRIPT
#   Saari block textures ek hi PNG image mein (ek row mein).
#   Three.js usmein se UV coordinates se har texture chunta hai.
# ============================================================
from PIL import Image
import random

T = 16  # har tile 16x16 pixel (asli Minecraft jaisा)

# Tiles ka order (column index):
#  0 grass_top   1 grass_side  2 dirt   3 stone
#  4 sand        5 wood_side   6 wood_top  7 leaves   8 water
TILE_NAMES = ['grass_top','grass_side','dirt','stone','sand','wood_side','wood_top','leaves','water',
              'coal_ore','iron_ore','gold_ore','diamond_ore','snow']
N = len(TILE_NAMES)


def ore(speck, seed):
    """Stone base + colored specks (ore jaisa)."""
    img = noisy((128, 128, 128), 16, seed)
    px = img.load()
    rnd = random.Random(seed * 7 + 1)
    for _ in range(16):
        x = rnd.randint(0, T - 2); y = rnd.randint(0, T - 2)
        for dx in (0, 1):
            for dy in (0, 1):
                d = rnd.randint(-15, 15)
                px[x + dx, y + dy] = tuple(max(0, min(255, c + d)) for c in speck)
    return img


def noisy(base, var, seed):
    rnd = random.Random(seed)
    img = Image.new('RGB', (T, T))
    px = img.load()
    for x in range(T):
        for y in range(T):
            d = rnd.randint(-var, var)
            px[x, y] = tuple(max(0, min(255, c + d)) for c in base)
    return img


def make_tile(name):
    if name == 'grass_top':
        return noisy((90, 150, 58), 16, 1)
    if name == 'dirt':
        return noisy((134, 96, 67), 16, 2)
    if name == 'stone':
        return noisy((128, 128, 128), 18, 3)
    if name == 'sand':
        return noisy((222, 210, 155), 14, 4)
    if name == 'grass_side':
        # neeche dirt, upar halki si grass (overhang) - classic Minecraft side
        img = noisy((134, 96, 67), 16, 5)   # dirt base
        px = img.load()
        rnd = random.Random(55)
        for x in range(T):
            edge = 3 + rnd.randint(0, 2)     # grass ki irregular height
            for y in range(edge):
                g = (90 + rnd.randint(-14, 14), 150 + rnd.randint(-14, 14), 58 + rnd.randint(-10, 10))
                px[x, y] = tuple(max(0, min(255, c)) for c in g)
        return img
    if name == 'wood_side':
        img = noisy((104, 78, 47), 8, 6)     # lakdi - vertical grain
        px = img.load()
        rnd = random.Random(66)
        for x in range(T):
            if rnd.random() < 0.3:
                for y in range(T):
                    r, g, b = px[x, y]
                    px[x, y] = (max(0, r-28), max(0, g-22), max(0, b-14))
        return img
    if name == 'wood_top':
        img = noisy((150, 120, 78), 8, 7)    # tane ka upar wala hissa - rings
        px = img.load()
        cx = cy = T / 2
        for x in range(T):
            for y in range(T):
                d = ((x-cx)**2 + (y-cy)**2) ** 0.5
                if int(d) % 3 == 0:
                    r, g, b = px[x, y]
                    px[x, y] = (max(0, r-25), max(0, g-20), max(0, b-12))
        return img
    if name == 'leaves':
        img = noisy((54, 110, 38), 22, 8)
        px = img.load()
        rnd = random.Random(88)
        for x in range(T):
            for y in range(T):
                if rnd.random() < 0.18:
                    r, g, b = px[x, y]
                    px[x, y] = (max(0, r-22), max(0, g-22), max(0, b-14))
        return img
    if name == 'water':
        return noisy((44, 90, 190), 14, 9)
    if name == 'coal_ore':
        return ore((40, 40, 40), 10)
    if name == 'iron_ore':
        return ore((200, 150, 110), 11)
    if name == 'gold_ore':
        return ore((240, 215, 70), 12)
    if name == 'diamond_ore':
        return ore((90, 220, 225), 13)
    if name == 'snow':
        return noisy((236, 240, 246), 8, 14)
    return noisy((255, 0, 255), 0, 0)


# Saare tiles ko ek row (horizontal strip) mein jodo
atlas = Image.new('RGB', (T * N, T))
for i, name in enumerate(TILE_NAMES):
    atlas.paste(make_tile(name), (i * T, 0))

atlas.save('atlas.png')
print(f"✅ Atlas ban gaya: atlas.png  ({T*N}x{T} px, {N} tiles)")
for i, n in enumerate(TILE_NAMES):
    print(f"   column {i} = {n}")
