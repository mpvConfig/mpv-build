import struct
from PIL import Image

SIZES = [256, 128, 64, 48, 32, 24, 16]

# 加载并预处理
src = Image.open('icon.png').convert('RGBA')
w, h = src.size
side = min(w, h)
src = src.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))

# 去白底
px = src.load()
for y in range(src.height):
    for x in range(src.width):
        r, g, b, a = px[x, y]
        if r > 245 and g > 245 and b > 245:
            px[x, y] = (r, g, b, 0)

def to_dib(im):
    """RGBA 图像 -> ICO 用的 32bpp BMP（BITMAPINFOHEADER + BGRA + AND mask）"""
    im = im.convert("RGBA")
    w, h = im.size
    pixels = im.load()

    # 像素数据自底向上，BGRA
    raw = bytearray()
    for y in range(h - 1, -1, -1):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            raw += bytes((b, g, r, a))

    # AND 掩码：每行按 4 字节对齐，1 表示透明
    row_bytes = ((w + 31) // 32) * 4
    and_mask = bytearray(row_bytes * h)
    for y in range(h):
        for x in range(w):
            _, _, _, a = pixels[x, y]
            if a == 0:
                idx = (h - 1 - y) * row_bytes + x // 8
                and_mask[idx] |= 0x80 >> (x % 8)

    bih = struct.pack(
        "<IIIHHIIIIII",
        40,            # biSize
        w,             # biWidth
        h * 2,         # biHeight（图标为 XOR+AND，高度乘 2）
        1,             # biPlanes
        32,            # biBitCount
        0,             # biCompression = BI_RGB
        len(raw) + len(and_mask),
        0, 0, 0, 0
    )
    return bih + bytes(raw) + bytes(and_mask)

# 生成每一层（256 保留 PNG 也可以，这里统一用 32bpp BMP 最兼容）
images = []
for s in SIZES:
    resized = src.resize((s, s), Image.Resampling.LANCZOS)
    if s == 256:
        # 256 用 PNG 压缩避免文件过大，但某些 Explorer 版本兼容 BMP 更好；这里用 BMP 保守
        data = to_dib(resized)
    else:
        data = to_dib(resized)
    images.append((s, s, data))

# 写 ICO
with open('mpv-icon.ico', 'wb') as f:
    f.write(struct.pack("<HHH", 0, 1, len(images)))
    offset = 6 + 16 * len(images)
    for w, h, data in images:
        f.write(struct.pack(
            "<BBBBHHII",
            w if w < 256 else 0,
            h if h < 256 else 0,
            0, 0, 1, 32,
            len(data), offset
        ))
        offset += len(data)
    for _, _, data in images:
        f.write(data)

print("OK: mpv-icon.ico generated with sizes", SIZES)