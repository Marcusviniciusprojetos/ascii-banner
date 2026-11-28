import os
from PIL import Image

SUPPORTED_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp", ".bmp")

def image_to_ascii(image_path: str, height: int = 22) -> str:
    img = Image.open(image_path).convert("RGBA")

    # 1. Descobre a cor predominante dos 4 cantos (para saber o que é fundo)
    corners = [
        img.getpixel((0, 0)),
        img.getpixel((img.width - 1, 0)),
        img.getpixel((0, img.height - 1)),
        img.getpixel((img.width - 1, img.height - 1)),
    ]
    
    # Se os cantos forem transparentes (alpha < 128), o fundo é transparência
    transparent_bg = sum(1 for c in corners if c[3] < 128) >= 2

    if not transparent_bg:
        bg_r = sum(c[0] for c in corners) / 4
        bg_g = sum(c[1] for c in corners) / 4
        bg_b = sum(c[2] for c in corners) / 4

    # 2. Redimensiona usando o DOBRO da altura (pois cada linha desenha 2 pixels: ▀ e ▄)
    pixel_height = height * 2
    aspect_ratio = img.width / img.height
    width = max(1, int(height * aspect_ratio * 2.1))
    resized = img.resize((width, pixel_height), Image.Resampling.LANCZOS)

    def is_foreground(px: int, py: int) -> bool:
        r, g, b, a = resized.getpixel((px, py))
        if transparent_bg:
            return a > 100
        # Mede a distância entre a cor do pixel e a cor do fundo
        diff = abs(r - bg_r) + abs(g - bg_g) + abs(b - bg_b)
        return diff > 90

    # 3. Monta a arte usando sub-pixels (█, ▀, ▄)
    lines = []
    for y in range(0, pixel_height, 2):
        line = ""
        for x in range(width):
            top = is_foreground(x, y)
            bottom = is_foreground(x, y + 1) if (y + 1) < pixel_height else False

            if top and bottom:
                line += "█"
            elif top:
                line += "▀"
            elif bottom:
                line += "▄"
            else:
                line += " "
        lines.append(line.rstrip())

    # Remove linhas vazias em cima e embaixo
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()

    return "\n".join(lines)

def process_folder() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    images_dir = os.path.join(base_dir, "imagens")
    output_dir = os.path.join(base_dir, "ascii_logos")

    if not os.path.exists(images_dir):
        os.makedirs(images_dir)
        print("📁 Pasta 'imagens/' criada! Coloque suas imagens lá dentro e rode novamente.")
        return

    files = sorted([
        f for f in os.listdir(images_dir)
        if f.lower().endswith(SUPPORTED_EXTENSIONS)
    ])

    if not files:
        print("⚠️ Nenhuma imagem encontrada dentro da pasta 'imagens/'.")
        return

    os.makedirs(output_dir, exist_ok=True)

    for filename in files:
        input_path = os.path.join(images_dir, filename)
        name_without_ext = os.path.splitext(filename)[0]
        output_path = os.path.join(output_dir, f"{name_without_ext}.txt")

        art = image_to_ascii(input_path, height=22)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(art + "\n")

        print(f"✅ Salvo na biblioteca: ascii_logos/{name_without_ext}.txt")

    print(f"\n🎉 Pronto! {len(files)} arte(s) gerada(s) em 'ascii_logos/'.")

if __name__ == "__main__":
    process_folder()
