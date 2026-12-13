import sys, io, cairosvg
from PIL import Image
from illustrations import ALL
names = sys.argv[1:] or list(ALL)
ims = []
for n in names:
    s, alt = ALL[n]()
    png = cairosvg.svg2png(bytestring=s.encode(), scale=1)
    ims.append(Image.open(io.BytesIO(png)).convert("RGB"))
cols = 2; W = 800
rows = [ims[i:i+cols] for i in range(0, len(ims), cols)]
H = sum(max(im.height for im in r) + 10 for r in rows)
sheet = Image.new("RGB", (W * cols + 10, H), "white"); y = 0
for r in rows:
    for j, im in enumerate(r): sheet.paste(im, (j * (W + 10), y))
    y += max(im.height for im in r) + 10
sheet.save("/tmp/diag.png")
print(len(ims))
