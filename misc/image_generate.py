from PIL import Image, ImageDraw, ImageFont

TEXT_TO_RENDER = """<!DOCTYPE html>
<html>
<head>
    <title>How to create a basic web page using html</title>
    <style>
        body {
            margin: 30px;
            color: #1f2937;
        }
        table {
            border-collapse: collapse;
            background-color: #ffffff;
        }
        th, td {
            border: 1px solid #cbd5e1;
            padding: 10px 14px;
            text-align: center;
        }
        th {
            background-color: #2563eb;
            color: #ffffff;
        }
    </style>
</head>
<body>
    <h1 style="background-color: #047857; color: #ffffff;">How to create a basic web page using html</h1>
    <h2 style="padding: 12px; color: #4b5563; font-style: italic">This is a basic web page that has tables, links, and embedded maps.</h2>

    <table>
        <tr>
            <th>Name</th>
            <th>Roll</th>
            <th colspan="2" style="text-align: center;">CGPA & %</th>
        </tr>
        <tr>
            <td>Afrid</td>
            <td>211725</td>
            <td style="text-align: center; font-weight: bold;">4.00</td>
            <td style="background-color: #fef3c7; color: #92400e; text-align: center;">Required</td>
        </tr>
    </table>
    <p>Personal Facebook ID: <a href="https://www.facebook.com/1afrid">https://www.facebook.com/1afrid</a></p>
    <iframe src="https://www.google.com/maps/embed?pb=!1m17!1m12!1m3!1d3620.722178704505!2d89.36973507592167!3d24.839172846108042!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m2!1m1!2zMjTCsDUwJzIxLjAiTiA4OcKwMjInMjAuMyJF!5e0!3m2!1sen!2sbd!4v1795879762426!5m2!1sen!2sbd" width="400" height="300" style="border:0;" allowfullscreen="" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
</body>
</html>"""

OUTPUT_FILE = "output_hd.png"
WIDTH = 1920
PADDING_X = 80
PADDING_Y = 80
LINE_SPACING = 12
FONT_SIZE = 32
BG_COLOR = "#ffffff"
TEXT_COLOR = "#000000"


def load_font(size: int):
    font_candidates = [
        "C:\\Windows\\Fonts\\consola.ttf",
        "C:\\Windows\\Fonts\\lucon.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/System/Library/Fonts/Menlo.ttc",
    ]
    for path in font_candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> list[str]:
    wrapped_lines = []
    for raw_line in text.splitlines() or [""]:
        expanded = raw_line.expandtabs(4)
        if not expanded:
            wrapped_lines.append("")
            continue
        current = ""
        for ch in expanded:
            test = current + ch
            bbox = draw.textbbox((0, 0), test, font=font)
            if (bbox[2] - bbox[0]) <= max_width or not current:
                current = test
            else:
                wrapped_lines.append(current)
                current = ch
        if current:
            wrapped_lines.append(current)
    return wrapped_lines


def generate_hd_image(text: str, output_path: str):
    temp_img = Image.new("RGB", (WIDTH, 100), BG_COLOR)
    temp_draw = ImageDraw.Draw(temp_img)
    font = load_font(FONT_SIZE)

    max_text_width = WIDTH - (2 * PADDING_X)
    lines = wrap_text(temp_draw, text, font, max_text_width)

    sample_bbox = temp_draw.textbbox((0, 0), "Hg", font=font)
    line_height = int(max(sample_bbox[3] - sample_bbox[1], FONT_SIZE) + LINE_SPACING)

    total_height = int(max(1080, (2 * PADDING_Y) + (len(lines) * line_height)))

    img = Image.new("RGB", (WIDTH, total_height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    y = PADDING_Y
    for line in lines:
        draw.text((PADDING_X, y), line, font=font, fill=TEXT_COLOR)
        y += line_height

    img.save(output_path, format="PNG", dpi=(300, 300))


if __name__ == "__main__":
    generate_hd_image(TEXT_TO_RENDER, OUTPUT_FILE)