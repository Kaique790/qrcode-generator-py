import qrcode
from PIL import Image, ImageDraw
import io
import base64


def aplicar_fundo_logo(logo_img, tamanho, cor_fundo, forma, padding_percent):
    if forma == "none":
        logo_img.thumbnail((tamanho, tamanho))
        return logo_img

    logo_img.thumbnail((tamanho, tamanho))

    padding = int(tamanho * (padding_percent / 100))
    canvas_size = tamanho + padding * 2

    fundo = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(fundo)

    if forma == "circle":
        draw.ellipse((0, 0, canvas_size, canvas_size), fill=cor_fundo)

    elif forma == "square":
        draw.rounded_rectangle(
            (0, 0, canvas_size, canvas_size), radius=30, fill=cor_fundo)

    pos = (
        (canvas_size - logo_img.width) // 2,
        (canvas_size - logo_img.height) // 2
    )

    fundo.paste(logo_img, pos, mask=logo_img if logo_img.mode ==
                "RGBA" else None)

    return fundo


def gerar_qrcode_com_logo(url, logo_img, color, bg, logo_percent, shape, shape_color, shape_padding):
    qr = qrcode.QRCode(
        version=4,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)

    qr_img = qr.make_image(
        fill_color=f"#{color}", back_color=f"#{bg}").convert("RGB")

    if logo_img is None:
        return qr_img

    qr_w, qr_h = qr_img.size
    tamanho_logo = int(qr_w * (logo_percent / 100))

    logo_final = aplicar_fundo_logo(
        logo_img=logo_img,
        tamanho=tamanho_logo,
        cor_fundo=f"#{shape_color}",
        forma=shape,
        padding_percent=shape_padding
    )

    x = (qr_w - logo_final.width) // 2
    y = (qr_h - logo_final.height) // 2

    qr_img.paste(logo_final, (x, y), mask=logo_final)

    return qr_img


def gerar_qrcode_sem_logo(url, color, bg):
    qr = qrcode.QRCode(
        version=4,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)

    return qr.make_image(fill_color=f"#{color}", back_color=f"#{bg}").convert("RGB")


def base64_para_imagem(b64_string):
    bytes_decoded = base64.b64decode(b64_string)
    return Image.open(io.BytesIO(bytes_decoded)).convert("RGBA")


def imagem_para_base64(img: Image.Image, format: str = "PNG") -> str:
    buffer = io.BytesIO()
    img.save(buffer, format=format)
    buffer.seek(0)

    img_bytes = buffer.read()
    img_base64 = base64.b64encode(img_bytes).decode("utf-8")

    return img_base64
