# 正本化: 選ばれた候補 out/N-*.png そのものから外側の白地だけを抜いて透過にする（形は触らない）
# 縁から繋がった白(>=TH)だけが背景。顔やカードの内側の白は輪郭で閉じているので残る。
# 背景に接する1〜2pxの縁は「白からの色抜き」で半透明にしてギザを出さない。
import sys, shutil, hashlib
from collections import deque
from PIL import Image
TH = 235
def clear(src, dst):
    im = Image.open(src).convert('RGB'); W, H = im.size; px = im.load()
    bg = bytearray(W * H); q = deque()
    for x in range(W):
        for y in (0, H - 1): q.append((x, y))
    for y in range(H):
        for x in (0, W - 1): q.append((x, y))
    while q:
        x, y = q.popleft(); i = y * W + x
        if bg[i] or min(px[x, y]) < TH: continue
        bg[i] = 1
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if 0 <= nx < W and 0 <= ny < H and not bg[ny * W + nx]: q.append((nx, ny))
    out = Image.new('RGBA', (W, H)); o = out.load()
    def near_bg(x, y, r=2):
        return any(bg[yy * W + xx] for yy in range(max(0, y-r), min(H, y+r+1)) for xx in range(max(0, x-r), min(W, x+r+1)))
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            if bg[y * W + x]: o[x, y] = (255, 255, 255, 0); continue
            if near_bg(x, y):
                a = max(255 - r, 255 - g, 255 - b) / 255
                if a <= 0: o[x, y] = (255, 255, 255, 0); continue
                un = lambda c: max(0, min(255, round((c - 255 * (1 - a)) / a)))
                o[x, y] = (un(r), un(g), un(b), round(a * 255)); continue
            o[x, y] = (r, g, b, 255)
    out.save(dst); print(dst, out.size)
if __name__ == '__main__':
    n, name = sys.argv[1], sys.argv[2]
    for k in ('lockup', 'icon', '16', '32', '180'): clear(f'out/{n}-{k}.png', f'seihon/{name}-{k}.png')
    shutil.copyfile(f'out/{n}-og.jpg', f'seihon/{name}-og.jpg')     # OGPは不透明が正（SNSが黒地にする）
    shutil.copyfile(f'gen/{n}.png', f'seihon/{name}-original.png')  # ChatGPT原画（全体）
