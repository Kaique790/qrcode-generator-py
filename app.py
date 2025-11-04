from flask import Flask
from qr_logo import qr_logo
from qr import qr

app = Flask(__name__)

# Registrar rotas
app.register_blueprint(qr_logo)
app.register_blueprint(qr)

if __name__ == "__main__":
    app.run(debug=True)
