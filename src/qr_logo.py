from flask import Blueprint, request, jsonify, send_file
import io
from utils import (
    gerar_qrcode_com_logo,
    base64_para_imagem,
    imagem_para_base64
)

qr_logo = Blueprint("qr_logo", __name__)


@qr_logo.route("/qrcode_logo", methods=["POST"])
def qrcode_logo():
    data = request.json

    # ✅ url obrigatória
    if "url" not in data:
        return jsonify({"erro": "Campo 'url' é obrigatório"}), 400

    url = data["url"]

    # ✅ LOGO OBRIGATÓRIA
    logo_b64 = data.get("logo_base64")
    if not logo_b64:
        return jsonify({"erro": "Campo 'logo_base64' é obrigatório"}), 400

    # Converte base64 para imagem
    try:
        logo_img = base64_para_imagem(logo_b64)
    except Exception:
        return jsonify({"erro": "logo_base64 inválido"}), 400

    # Configurações opcionais
    color = data.get("color", "000000")              # cor do QR
    bg = data.get("bg", "ffffff")                   # fundo do QR
    logo_size = int(data.get("logo_size", 40))      # % tamanho da logo
    shape = data.get("shape", "none")               # none | circle | square
    # cor do fundo da logo/círculo/quadrado
    shape_color = data.get("shape_color", "ffffff")
    shape_padding = int(data.get("shape_padding", 25))  # padding do contorno

    # Gera o QR com logo obrigatória
    img = gerar_qrcode_com_logo(
        url,
        logo_img,
        color,
        bg,
        logo_size,
        shape,
        shape_color,
        shape_padding
    )

    # Retorna imagem em memória
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    img_base64 = imagem_para_base64(img)

    return jsonify({
        "image_base64": img_base64
    })
