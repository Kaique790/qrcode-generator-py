from flask import Blueprint, request, jsonify, send_file
import io
from src.utils import gerar_qrcode_sem_logo

qr = Blueprint("qr", __name__)


@qr.route("/qrcode", methods=["POST"])
def qrcode():
    data = request.json

    if "url" not in data:
        return jsonify({"erro": "Campo 'url' é obrigatório"}), 400

    url = data["url"]
    color = data.get("color", "000000")
    bg = data.get("bg", "ffffff")

    img = gerar_qrcode_sem_logo(url, color, bg)

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return send_file(buffer, mimetype="image/png")
