"""카카오톡·SNS 미리보기 이미지 1200x630 (og-image.jpg)"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
B = 'C:/Windows/Fonts/malgunbd.ttf'; N = 'C:/Windows/Fonts/malgun.ttf'
W, H = 1200, 630
im = Image.new('RGB', (W, H))
px = im.load()
for y in range(H):
    for x in range(W):
        t = x / W; s = y / H
        r = int(239 + (255 - 239) * t); g = int(234 + (241 - 234) * t - 8 * s); b = int(255 + (230 - 255) * t)
        px[x, y] = (r, g, b)
d = ImageDraw.Draw(im)
f = lambda p, s: ImageFont.truetype(p, s)
# 배지
d.rounded_rectangle((60, 60, 470, 104), 22, fill='white')
d.text((82, 69), 'AISH 실습 교안 · 설치 없이 3시간 30분', font=f(B, 21), fill='#5a4bd6')
# 제목
d.text((60, 140), '말로 만들고', font=f(B, 78), fill='#1d1f33')
d.text((60, 235), '말로 고치는', font=f(B, 78), fill='#7c5cff')
d.text((520, 235), '영상', font=f(B, 78), fill='#1d1f33')
d.text((62, 350), 'Claude Code × Remotion 바이브코딩', font=f(B, 32), fill='#3b3e5c')
d.text((62, 398), '영상을 뽑지 말고, 코드로 만들고 그 부분만 고친다', font=f(N, 26), fill='#4a4f66')
x = 62
for tag in ['5초 로고 인트로', '말로 고치기', '20초 홍보영상']:
    w = d.textlength(tag, font=f(B, 22)) + 36
    d.rounded_rectangle((x, 470, x + w, 516), 23, fill='white', outline='#e2dcff')
    d.text((x + 18, 479), tag, font=f(B, 22), fill='#3b3e5c'); x += w + 12
d.text((62, 560), '「달빛 베이커리」 가상 브랜드로 실습', font=f(N, 20), fill='#7a7f96')
# 오른쪽: 세로 영상 프레임
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
sd.rounded_rectangle((842, 58, 1142, 588), 36, fill=(60, 40, 120, 90))
sh = sh.filter(ImageFilter.GaussianBlur(18)); im.paste(sh, (0, 0), sh)
d = ImageDraw.Draw(im)
d.rounded_rectangle((830, 40, 1130, 572), 34, fill='#1a120c')
ph = Image.open(os.path.join(R, 'practice', '달빛베이커리_식빵.jpg')).convert('RGB')
ph = ph.crop((200, 0, 1200, 1000)).resize((256, 256))
m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 255, 255), 22, fill=255)
im.paste(ph, (852, 150), m)
d.text((980, 88), '달빛 베이커리', font=f(B, 26), fill='#f4e3c3', anchor='mm')
d.rounded_rectangle((862, 438, 1098, 484), 10, fill='#000000')
d.text((980, 461), '결 따라 찢어지는 우유식빵', font=f(B, 19), fill='white', anchor='mm')
d.rounded_rectangle((876, 520, 1084, 526), 3, fill='#4a3a2a'); d.rounded_rectangle((876, 520, 960, 526), 3, fill='#ff6fa5')
# 재생 아이콘 원
d.ellipse((1080, 20, 1160, 100), fill='#7c66ff'); d.polygon([(1110, 42), (1110, 78), (1140, 60)], fill='white')
im.save(os.path.join(R, 'og-image.jpg'), quality=86, optimize=True)
print(os.path.getsize(os.path.join(R, 'og-image.jpg')) // 1024, 'KB')
