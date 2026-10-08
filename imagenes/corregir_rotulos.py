"""Genera versiones en español de las figuras de microdosimetría.

Las figuras originales proceden de salidas rasterizadas de PHITS/ANGEL y de
gráficos generados por software.  Este script conserva los datos gráficos y
reemplaza únicamente títulos, ejes y leyendas incrustados en las imágenes.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader


BASE = Path(__file__).resolve().parent
PDF = BASE / "Imagenes.pdf"

FONT_SANS = "/usr/local/texlive/2025/texmf-dist/fonts/truetype/public/dejavu/DejaVuSans.ttf"
FONT_SANS_BOLD = "/usr/local/texlive/2025/texmf-dist/fonts/truetype/public/dejavu/DejaVuSans-Bold.ttf"
FONT_SERIF = "/usr/local/texlive/2025/texmf-dist/fonts/truetype/public/dejavu/DejaVuSerif.ttf"
FONT_ARIAL = "/usr/share/fonts/truetype/msttcorefonts/Arial.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def centered_text(draw: ImageDraw.ImageDraw, box, text: str, text_font, fill="black"):
    left, top, right, bottom = box
    bbox = draw.textbbox((0, 0), text, font=text_font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]
    draw.text(
        ((left + right - width) / 2, (top + bottom - height) / 2 - bbox[1]),
        text,
        font=text_font,
        fill=fill,
    )


def vertical_text(image: Image.Image, box, text: str, text_font, fill="black"):
    left, top, right, bottom = box
    bbox = text_font.getbbox(text)
    layer = Image.new("RGBA", (bbox[2] - bbox[0] + 12, bbox[3] - bbox[1] + 12), (255, 255, 255, 0))
    layer_draw = ImageDraw.Draw(layer)
    layer_draw.text((6 - bbox[0], 6 - bbox[1]), text, font=text_font, fill=fill)
    rotated = layer.rotate(90, expand=True, resample=Image.Resampling.BICUBIC)
    x = int((left + right - rotated.width) / 2)
    y = int((top + bottom - rotated.height) / 2)
    image.alpha_composite(rotated, (x, y))


def extracted_page(reader: PdfReader, number: int) -> Image.Image:
    return reader.pages[number - 1].images[0].image.convert("RGBA")


def save(image: Image.Image, name: str):
    image.convert("RGB").save(BASE / name, optimize=True)


def corregir_espectro_90y():
    image = Image.open(BASE / "espectro_90y.png").convert("RGBA")
    draw = ImageDraw.Draw(image)

    draw.rectangle((650, 0, 1350, 55), fill="white")
    centered_text(draw, (650, 0, 1350, 55), "Espectro beta de ⁹⁰Y", font(FONT_SANS_BOLD, 34))

    draw.rectangle((190, 80, 870, 137), fill="white", outline="black", width=2)
    draw.line((210, 108, 270, 108), fill="red", width=4)
    draw.text(
        (285, 91),
        "E máx. = 2.28010 MeV; E media = 0.9329 MeV",
        font=font(FONT_SANS, 23),
        fill="black",
    )

    draw.rectangle((650, 797, 1250, 847), fill="white")
    centered_text(draw, (650, 797, 1250, 847), "Energía del electrón (MeV)", font(FONT_SANS, 30))
    save(image, "espectro_90y_es.png")


def corregir_regiones_medicion():
    image = Image.open(BASE / "esferas_de_medicion.png").convert("RGBA")
    draw = ImageDraw.Draw(image)

    # El encabezado "no., ie, iy" es metadato interno del visualizador PHITS.
    draw.rectangle((0, 0, image.width, 160), fill="white")

    draw.rectangle((1270, 180, 1692, 700), fill="white")
    labels = [
        ((180, 205, 245), "Parénquima hepático"),
        ((115, 0, 220), "Conducto biliar"),
        ((0, 220, 0), "Vena porta"),
        ((225, 0, 180), "Vena central"),
        ((0, 0, 235), "Arteria hepática"),
        ((245, 15, 10), "Microesfera"),
    ]
    ys = [225, 291, 357, 423, 489, 555]
    label_font = font(FONT_ARIAL, 29)
    for (color, label), y in zip(labels, ys):
        draw.rectangle((1305, y, 1380, y + 34), fill=color)
        draw.text((1415, y - 1), label, font=label_font, fill="black")

    draw.ellipse((1318, 615, 1366, 663), fill="white", outline="black", width=3)
    draw.text((1415, 617), "Regiones de medición", font=font(FONT_ARIAL, 27), fill="black")
    save(image, "esferas_de_medicion_es.png")


def corregir_tasa_regiones():
    image = Image.open(BASE / "dosis_esferas.png").convert("RGBA")
    draw = ImageDraw.Draw(image)

    draw.rectangle((0, 330, 92, 710), fill="white")
    vertical_text(image, (0, 330, 92, 710), "Tasa de dosis [Gy/s]", font(FONT_SERIF, 33))

    legend_box = (255, 58, 1135, 286)
    draw.rectangle(legend_box, fill="white", outline="black", width=2)
    entries = [
        ((0, 0, 235), "Escenario b: 1 fuente, con superficie reflectante"),
        ((245, 15, 10), "Escenario a: 6 fuentes, con superficie reflectante"),
        ((225, 0, 225), "Escenario d: 1 fuente, sin superficie reflectante"),
        ((10, 10, 10), "Escenario c: 6 fuentes, sin superficie reflectante"),
    ]
    entry_font = font(FONT_SANS, 22)
    for index, (color, label) in enumerate(entries):
        y = 82 + 49 * index
        draw.ellipse((285, y, 310, y + 25), fill=color)
        draw.text((340, y - 2), label, font=entry_font, fill="black")
    save(image, "dosis_esferas_es.png")


def corregir_leyenda_anatomica(image: Image.Image, page: int) -> Image.Image:
    draw = ImageDraw.Draw(image)
    if page == 23:
        draw.rectangle((382, 0, image.width, 270), fill="white")
        draw.text((397, 25), "part. = electrón", font=font(FONT_ARIAL, 11), fill="black")
        entries = [
            ((145, 180, 235), "Parénquima hepático"),
            ((0, 0, 235), "Arteria hepática"),
            ((0, 220, 0), "Vena porta"),
            ((115, 0, 220), "Conducto biliar"),
        ]
        start_y, step, text_x = 117, 25, 419
    else:
        draw.rectangle((407, 0, image.width, 340), fill="white")
        draw.text((421, 28), "part. = electrón", font=font(FONT_ARIAL, 10), fill="black")
        entries = [
            ((145, 180, 235), "Parénquima hepático"),
            ((225, 0, 180), "Vena central"),
            ((0, 0, 235), "Arteria hepática"),
            ((245, 15, 10), "Microesfera"),
            ((0, 220, 0), "Vena porta"),
            ((115, 0, 220), "Conducto biliar"),
        ]
        start_y, step, text_x = 154, 24, 438

    label_font = font(FONT_ARIAL, 10 if page == 34 else 11)
    for index, (color, label) in enumerate(entries):
        y = start_y + index * step
        draw.rectangle((414 if page == 34 else 394, y, 430 if page == 34 else 411, y + 9), fill=color)
        draw.text((text_x, y - 3), label, font=label_font, fill="black")
    return image


def corregir_mapas_tasa(reader: PdfReader):
    for page, scenario in zip((24, 25, 26, 27), "abcd"):
        image = extracted_page(reader, page)
        draw = ImageDraw.Draw(image)
        draw.rectangle((image.width - 25, 112, image.width, 326), fill="white")
        vertical_text(
            image,
            (image.width - 25, 112, image.width, 326),
            "Tasa de dosis [Gy/s]",
            font(FONT_ARIAL, 11),
        )
        save(image, f"tasa_dosis_escenario_{scenario}_es.png")


def corregir_espectros(reader: PdfReader):
    titles = {
        61: "1 fuente",
        62: "6 fuentes",
        63: "1 fuente, superficie reflectante",
        64: "6 fuentes, superficie reflectante",
    }
    scenarios = {61: "d", 62: "c", 63: "b", 64: "a"}
    for page, title in titles.items():
        image = extracted_page(reader, page)
        draw = ImageDraw.Draw(image)

        draw.rectangle((155, 0, 420, 29), fill="white")
        centered_text(draw, (150, 0, 425, 29), title, font(FONT_SERIF, 14))

        draw.rectangle((449, 42, 494, 208), fill="white")
        for index in range(10):
            draw.text((451, 47 + 15.4 * index), f"Región {index + 1}", font=font(FONT_ARIAL, 9), fill="black")
        save(image, f"espectro_micro_escenario_{scenarios[page]}_es.png")


def corregir_validacion(reader: PdfReader):
    geometry = extracted_page(reader, 44)
    draw = ImageDraw.Draw(geometry)
    draw.rectangle((360, 12, 965, 55), fill="white")
    centered_text(
        draw,
        (360, 12, 965, 55),
        "Detección de trazas mediante el tally [T-track]",
        font(FONT_SANS, 24),
    )
    draw.rectangle((910, 423, 1010, 457), fill="white")
    draw.text((920, 426), "Vacío", font=font(FONT_ARIAL, 20), fill="black")
    save(geometry, "geometria_validacion_es.png")

    comparison = extracted_page(reader, 48)
    draw = ImageDraw.Draw(comparison)
    draw.rectangle((242, 168, 326, 203), fill="white")
    draw.text((244, 170), "Estructura de trazas", font=font(FONT_ARIAL, 10), fill="black")
    draw.text((244, 188), "T-SED", font=font(FONT_ARIAL, 10), fill="black")
    save(comparison, "comparacion_tsed_es.png")


def corregir_salidas_3dosim(reader: PdfReader):
    titles = {
        11: ("Fusión TC–dosis. Corte n.º 71", "fusion_dosis_es.png"),
        16: ("Fusión PET/TC. Corte n.º 46", "fusion_petct_es.png"),
        17: ("Corte n.º 87", "segmentacion_higado_tumor_es.png"),
        41: ("Corte n.º 1", "segmentacion_general_es.png"),
        59: ("Fusión TC–isodosis. Corte n.º 64", "isodosis_es.png"),
    }
    for page, (title, output) in titles.items():
        image = extracted_page(reader, page)
        draw = ImageDraw.Draw(image)
        title_right = 420 if page == 16 else image.width - 50
        draw.rectangle((70, 0, title_right, 31), fill=(245, 245, 245))
        centered_text(draw, (60, 0, title_right + 10, 31), title, font(FONT_SANS_BOLD, 14))
        if page == 11:
            draw.rectangle((516, 80, image.width, 330), fill=(245, 245, 245))
            vertical_text(image, (516, 80, image.width, 330), "Dosis [Gy]", font(FONT_ARIAL, 12))
        save(image, output)

    for page, output in ((18, "dvh_log_es.png"), (67, "dvh_lineal_es.png")):
        image = extracted_page(reader, page)
        draw = ImageDraw.Draw(image)
        draw.rectangle((110, 0, 470, 31), fill="white")
        centered_text(
            draw,
            (100, 0, 480, 31),
            "Histograma dosis–volumen acumulado",
            font(FONT_SANS_BOLD, 14),
        )
        draw.rectangle((8, 145, 43, 275), fill="white")
        vertical_text(image, (8, 145, 43, 275), "Volumen (%)", font(FONT_SANS_BOLD, 12))
        draw.rectangle((365, 39, 550, 97), fill="white", outline="black", width=1)
        legend = [
            ((0, 0, 235), "Hígado no tumoral"),
            ((245, 15, 10), "Tumor"),
            ((0, 220, 0), "Región peritumoral"),
        ]
        for index, (color, label) in enumerate(legend):
            y = 49 + index * 17
            draw.line((372, y + 2, 405, y + 2), fill=color, width=3)
            draw.text((409, y - 5), label, font=font(FONT_ARIAL, 9), fill="black")
        save(image, output)

    image = extracted_page(reader, 19)
    draw = ImageDraw.Draw(image)
    draw.rectangle((55, 0, 390, 32), fill=(245, 245, 245))
    centered_text(
        draw,
        (45, 0, 400, 32),
        "Histograma acumulado de microesferas",
        font(FONT_SANS_BOLD, 14),
    )
    draw.rectangle((8, 155, 48, 280), fill=(245, 245, 245))
    vertical_text(image, (8, 155, 48, 280), "Volumen (%)", font(FONT_SANS_BOLD, 12))
    draw.rectangle((210, 397, 370, image.height), fill=(245, 245, 245))
    centered_text(draw, (190, 392, 390, image.height), "Microesferas", font(FONT_SANS_BOLD, 12))
    draw.rectangle((365, 42, 555, 100), fill="white", outline="black", width=1)
    legend = [
        ((0, 0, 235), "Hígado no tumoral"),
        ((0, 220, 0), "Región peritumoral"),
        ((245, 15, 10), "Tumor"),
    ]
    for index, (color, label) in enumerate(legend):
        y = 52 + index * 17
        draw.line((372, y + 2, 405, y + 2), fill=color, width=3)
        draw.text((409, y - 5), label, font=font(FONT_ARIAL, 9), fill="black")
    save(image, "histograma_microesferas_es.png")


def corregir_altas_dosis():
    image = Image.open(BASE / "alta_d1.png").convert("RGBA")
    draw = ImageDraw.Draw(image)
    draw.rectangle((420, 0, 840, 92), fill="white")
    draw.rectangle((1040, 340, image.width, 730), fill="white")
    entries = [
        ((180, 205, 245), "Parénquima hepático"),
        ((115, 0, 220), "Conducto biliar"),
        ((0, 220, 0), "Vena porta"),
        ((0, 0, 235), "Arteria hepática"),
        ((245, 15, 10), "Microesfera"),
    ]
    for index, (color, label) in enumerate(entries):
        y = 395 + index * 58
        draw.rectangle((1065, y, 1135, y + 36), fill=color)
        draw.text((1155, y + 1), label, font=font(FONT_ARIAL, 24), fill="black")
    save(image, "alta_d1_es.png")

    image = Image.open(BASE / "alta_d2.JPG").convert("RGBA")
    draw = ImageDraw.Draw(image)
    draw.rectangle((93, 142, 127, 285), fill="white")
    vertical_text(image, (93, 142, 127, 285), "Dosis [Gy]", font(FONT_SERIF, 12))
    draw.rectangle((168, 70, 335, 128), fill="white", outline="black", width=1)
    inset_font = font(FONT_SERIF, 9)
    draw.text((173, 76), "D arteria hepática = 0.8362 Gy", font=inset_font, fill="black")
    draw.text((173, 91), "D vena porta = 0.3527 Gy", font=inset_font, fill="black")
    draw.text((173, 106), "D conducto biliar = 0.2533 Gy", font=inset_font, fill="black")
    draw.rectangle((373, 48, 507, 112), fill="white", outline="black", width=1)
    legend = [
        ((80, 145, 170), "Arteria hepática"),
        ((220, 150, 85), "Vena porta"),
        ((210, 175, 100), "Conducto biliar"),
    ]
    for index, (color, label) in enumerate(legend):
        y = 58 + index * 17
        draw.line((378, y + 2, 407, y + 2), fill=color, width=2)
        draw.text((410, y - 5), label, font=font(FONT_ARIAL, 9), fill="black")
    save(image, "alta_d2_es.png")

    image = Image.open(BASE / "uS-ditribucion.png").convert("RGBA")
    draw = ImageDraw.Draw(image)
    draw.rectangle((170, 0, 690, 58), fill="white")
    centered_text(draw, (170, 0, 690, 58), "μS·ah⁻¹; corte n.º 63", font(FONT_SERIF, 29))
    draw.rectangle((744, 80, image.width, 690), fill="white")
    labels = [(105, "> 0.7"), (235, "≤ 0.7"), (365, "≤ 0.4"), (495, "≤ 0.2"), (630, "0")]
    for y, label in labels:
        draw.text((755, y), label, font=font(FONT_ARIAL, 28), fill=(55, 55, 55))
    save(image, "uS-distribucion_es.png")


def main():
    reader = PdfReader(PDF)
    corregir_espectro_90y()
    corregir_regiones_medicion()
    corregir_tasa_regiones()

    save(corregir_leyenda_anatomica(extracted_page(reader, 23), 23), "geometria_triada_es.png")
    save(corregir_leyenda_anatomica(extracted_page(reader, 34), 34), "geometria_lobulillo_es.png")
    corregir_mapas_tasa(reader)
    corregir_espectros(reader)
    corregir_validacion(reader)
    corregir_salidas_3dosim(reader)
    corregir_altas_dosis()


if __name__ == "__main__":
    main()