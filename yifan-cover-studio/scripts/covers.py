"""Render a verified still and short, source-checked lines in three compositions."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def write_line(draw, text, x, y, width, height, color, font_path):
    size = int(height * 0.88)
    while size >= 28:
        font = ImageFont.truetype(str(font_path), size)
        left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
        if right - left <= width and bottom - top <= height:
            draw.text((x - left, y - top), text, font=font, fill=color)
            return
        size -= 2
    raise ValueError(f'文字在手机预览中过小，请按语意拆行或缩短标题：{text}')


def render(frame, plan, width, height, font):
    talk = plan['kind'] == 'talk'
    paper, ink, accent = ('#F6ECD8', '#24211D', '#9D302A') if talk else ('#1C201B', '#FFF3D7', '#EDBD72')
    image = Image.new('RGB', (width, height), paper)
    wide = width > height
    photo_size = (round(width * 0.47), height) if wide else (width, round(height * (0.47 if talk else 0.53)))
    photo_x = width - photo_size[0] if wide else 0
    focus = tuple(plan.get('focus', [0.5, 0.35]))
    photo = ImageOps.fit(frame, photo_size, Image.Resampling.LANCZOS, centering=focus)
    image.paste(photo, (photo_x, 0))
    draw = ImageDraw.Draw(image)
    if wide:
        draw.rectangle((photo_x-8, 0, photo_x, height), fill=accent)
        x, top, available, bottom = 72, 94, photo_x - 134, height - 92
    else:
        edge = photo_size[1]
        draw.rectangle((0, edge-8, width, edge), fill=accent)
        x, top, available, bottom = 66, edge + 47, width - 132, height - 52
    section = bottom - top
    write_line(draw, plan['label'], x, top, available, min(53, int(section*.09)), accent, font)
    title_rows = plan['title']
    for idx, line in enumerate(title_rows):
        step = int(section * .39 / len(title_rows))
        write_line(draw, line, x, top + int(section*.13) + idx*step, available, min(155, int(step*.89)), ink, font)
    divider = top + int(section * .55)
    draw.line((x, divider, x + available, divider), fill=accent, width=3)
    rows = plan['lines']
    step = int(section * .39 / len(rows))
    for idx, line in enumerate(rows):
        write_line(draw, line, x, divider + int(section*.047) + idx*step, available, min(73, int(step*.84)), accent if idx == len(rows)-1 else ink, font)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text())
    if plan['kind'] not in ('talk', 'song'):
        parser.error('kind 应为 talk 或 song')
    for key, maximum in [('title', 2), ('lines', 4)]:
        values = plan[key]
        if not isinstance(values, list) or not 1 <= len(values) <= maximum or not all(isinstance(v, str) and v.strip() for v in values):
            parser.error(f'{key} 应有 1 至 {maximum} 行文字')
    if not plan['label'].strip() or len(plan.get('focus', [.5,.35])) != 2 or not all(0 <= v <= 1 for v in plan.get('focus',[.5,.35])):
        parser.error('请核对署名与焦点坐标')
    font = args.plan.parent / plan['font'] if plan.get('font') else None
    if font is None:
        from cover_layout import BRUSH, available_sans, text_font
        content = ''.join([plan['label'], *plan['title'], *plan['lines']])
        font = Path(text_font(content, 32, (BRUSH, *available_sans())).path)
    with Image.open(args.plan.parent / plan['frame']) as source:
        frame = ImageOps.exif_transpose(source).convert('RGB')
        images = [render(frame, plan, w, h, font) for w, h in [(1080,1440),(1080,1920),(1920,1080)]]
    args.out.mkdir(parents=True, exist_ok=True)
    for image, name in zip(images, ['3x4','9x16','16x9']):
        image.save(args.out / f'{name}.jpg', quality=95, subsampling=0)


if __name__ == '__main__':
    main()
